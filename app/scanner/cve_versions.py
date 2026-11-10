"""Conservative comparisons of saved application versions and NVD range evidence.

Only simple numeric versions and positive OR conditions are interpreted. Complex
conditions, release suffixes, missing data and traversal limits remain unknown.
No prose interpretation, version guessing, traffic or installed-build verification.
"""

import re

from app.schemas.cve import CveVersionAssessment, CveVersionEvidence

from .cpe import application_cpe, product_cpe

BOUNDS = {
    "versionStartIncluding": "version_start_including",
    "versionStartExcluding": "version_start_excluding",
    "versionEndIncluding": "version_end_including",
    "versionEndExcluding": "version_end_excluding",
}


def _number(value):
    # Normalise supported dotted numeric versions to equal-length tuples, so trailing zeros
    # compare consistently without guessing suffix meanings.
    if not isinstance(value, str) or not re.fullmatch(
        r"(?:0|[1-9][0-9]{0,8})(?:\.(?:0|[1-9][0-9]{0,8})){1,5}", value
    ):
        return None
    parts = tuple(int(part) for part in value.split("."))
    return parts + (0,) * (6 - len(parts))


def _within(match, observed):
    fields = match.criteria[8:].split(":")
    # Configuration/update/platform qualifiers cannot be inferred from a banner.
    if any(part != "*" for part in fields[4:]):
        return None
    bounds = [getattr(match, field) for field in BOUNDS.values()]
    if (bounds[0] and bounds[1]) or (bounds[2] and bounds[3]):
        return None
    lower = _number(bounds[0] or bounds[1])
    upper = _number(bounds[2] or bounds[3])
    if any(value is not None and _number(value) is None for value in bounds):
        return None
    if lower and upper and (lower > upper or (lower == upper and (bounds[1] or bounds[3]))):
        return None
    exact = None if fields[3] == "*" else _number(fields[3])
    if fields[3] != "*" and exact is None:
        return None
    if exact is None and not any(bounds):
        return None
    if exact is not None and (
        (lower and (exact < lower or (bounds[1] and exact == lower)))
        or (upper and (exact > upper or (bounds[3] and exact == upper)))
    ):
        return None
    if exact is not None and exact != observed:
        return False
    if lower and (observed < lower or (bounds[1] and observed == lower)):
        return False
    if upper and (observed > upper or (bounds[3] and observed == upper)):
        return False
    return True


def assess_versions(cve, query):
    # Leave unsupported or complex applicability conditions uncertain. A possible version match
    # is research context, not confirmation of a vulnerability on this device.
    canonical = application_cpe(query)
    version = canonical.split(":")[5] if canonical else None
    result = CveVersionAssessment(recorded_version=version)
    observed = _number(version)
    if observed is None:
        result.reason = "version_unknown"
        return result
    product = product_cpe(canonical)
    configurations = cve.get("configurations")
    if not isinstance(configurations, list) or not configurations:
        return result
    pending = list(configurations[:201])
    uncertain = len(configurations) > 200
    evidence = []
    visited = 0
    while pending and visited < 200:
        node = pending.pop()
        visited += 1
        if not isinstance(node, dict):
            uncertain = True
            continue
        if node.get("negate") is True:
            continue
        if node.get("negate", False) is not False or node.get("operator", "OR") != "OR":
            uncertain = True
        for key in ("nodes", "children"):
            children = node.get(key, [])
            if not isinstance(children, list):
                uncertain = True
            else:
                uncertain |= len(children) > 200
                pending.extend(children[:201])
        matches = node.get("cpeMatch", [])
        if not isinstance(matches, list):
            uncertain = True
            continue
        if not matches and not node.get("nodes") and not node.get("children"):
            uncertain = True
        uncertain |= len(matches) > 200
        for match in matches[:200]:
            if not isinstance(match, dict) or type(match.get("vulnerable")) is not bool:
                uncertain = True
                continue
            if not match["vulnerable"]:
                continue
            identity = product_cpe(match.get("criteria"))
            if identity is None:
                uncertain = True
                continue
            if identity != product:
                continue
            if any(key in match and not isinstance(match[key], str) for key in BOUNDS):
                uncertain = True
                continue
            try:
                criteria = match["criteria"]
                if criteria.startswith("cpe:/"):
                    parts = [part or "*" for part in criteria[5:].split(":")]
                    criteria = "cpe:2.3:" + ":".join(parts + ["*"] * (11 - len(parts)))
                entry = CveVersionEvidence(
                    criteria=criteria,
                    **{field: match[key] for key, field in BOUNDS.items() if key in match},
                )
            except (ValueError, TypeError):
                uncertain = True
                continue
            if entry not in evidence:
                if len(evidence) < 8:
                    evidence.append(entry)
                else:
                    uncertain = True
    result.evidence = evidence
    if pending or uncertain:
        result.reason = "conditions_unclear"
        return result
    comparisons = [_within(entry, observed) for entry in evidence]
    if True in comparisons:
        result.status, result.reason = "possible_match", "within_published_range"
    elif comparisons and all(value is False for value in comparisons):
        result.status, result.reason = "different_versions", "outside_published_ranges"
    return result
