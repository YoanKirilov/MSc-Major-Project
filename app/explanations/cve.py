"""Outcome-specific reviewed actions. Models cannot create advice, matches or URLs."""

import asyncio

import httpx

from app.schemas.cve import CveGuidance

PROMPT_VERSION = "cve-context-2"


def guidance_choices(lookup):
    references = bool(lookup.results or lookup.related_results)
    only_other_versions = references and all(
        item.version_assessment and item.version_assessment.status == "different_versions"
        for item in [*lookup.results, *lookup.related_results]
    )
    if only_other_versions:
        meaning = (
            "The saved references describe affected versions outside the version recorded "
            "by this scan. This does not verify the installed software or show that "
            "the device is safe."
        )
    elif lookup.results:
        meaning = (
            "Some published problems may concern the recorded software version. "
            "This does not confirm that your device is affected."
        )
    elif lookup.related_results:
        meaning = (
            "We found reports about the same software, but they have not been confirmed "
            "to affect your device. Some may concern different versions."
        )
    elif lookup.status == "unavailable" or lookup.related_status in {
        "coverage_unknown",
        "unavailable",
    }:
        meaning = (
            "This lookup could not compare the available information reliably. "
            "We cannot tell whether a published problem may apply."
        )
    elif lookup.status in {"identity_unresolved", "insufficient_evidence"}:
        meaning = (
            "There was not enough reliable software information to compare this device "
            "with published problems."
        )
    else:
        meaning = (
            "This lookup returned no matching published problems. "
            "It does not establish that the device is safe or up to date."
        )
    help_text = (
        "If you need help, ask the person who set up the device or its manufacturer. "
        + ("You can share the reference numbers below with them. " if references else "")
        + "Leave settings unchanged if you are unsure."
    )
    return {
        "title": ["Understanding these CVE references"],
        "meaning": [meaning],
        "why_it_matters": [meaning],
        "limitations": [
            [
                "The scan's software identification may be wrong. Device updates can include "
                "fixes without changing the displayed software version.",
                "The software name and version reported by the scan may be inaccurate. "
                "A device update may also include fixes without changing that version number.",
            ]
        ],
        "recommended_steps": [
            [
                "Identify the device first. Check its model in its usual app, on its label "
                "or in its manual; do not guess from a network address.",
                "First identify the device and its model. Use its label, manual or usual app; "
                "a network address alone does not identify it.",
            ],
            [
                "For a device you own, check for updates through its usual app or the "
                "manufacturer's instructions for that model. Use device updates rather than "
                "trying to replace the internal software named here.",
                "For your own device, use its normal update feature or the maker's instructions "
                "for that model. Update the device through those instructions; do not try "
                "installing the internal software listed here yourself.",
            ],
        ],
        "how_to_check": [[help_text]],
    }


async def explain_cves(lookup, provider, *, busy=False):
    lookup.ai_source = "fixed"
    lookup.ai_model = None
    lookup.ai_fallback_reason = None
    lookup.ai_prompt_version = PROMPT_VERSION
    choices = guidance_choices(lookup)

    def save(output):
        lookup.guidance = CveGuidance(
            meaning=output["meaning"],
            limitation=output["limitations"][0],
            next_steps=output["recommended_steps"],
            help=output["how_to_check"][0],
        )
        lookup.explanation = [
            lookup.guidance.meaning,
            lookup.guidance.limitation,
            *lookup.guidance.next_steps,
            lookup.guidance.help,
        ]

    save(
        {
            key: [row[-1] for row in options] if isinstance(options[0], list) else options[-1]
            for key, options in choices.items()
        }
    )
    has_references = lookup.status in {"candidates", "no_matches"} or lookup.related_status in {
        "candidates",
        "no_matches",
    }
    if not has_references or provider is None or busy:
        lookup.ai_fallback_reason = "scan_busy" if busy else "provider_or_reference_unavailable"
        return lookup
    lookup.ai_model = provider.model
    try:
        async with asyncio.timeout(40):
            batch = await provider.generate(
                [{"finding_id": "cve-context", "reviewed_choices": choices}]
            )
        if len(batch.explanations) != 1:
            raise ValueError("invalid count")
        output = batch.explanations[0].model_dump()
        if output.pop("finding_id") != "cve-context":
            raise ValueError("wrong identity")
        for field, alternatives in choices.items():
            value = output[field]
            if field in {"limitations", "recommended_steps", "how_to_check"}:
                if not isinstance(value, list) or len(value) != len(alternatives):
                    raise ValueError("invalid list")
                if any(
                    item not in allowed for item, allowed in zip(value, alternatives, strict=True)
                ):
                    raise ValueError("invented wording")
            elif value not in alternatives:
                raise ValueError("invented wording")
        save(output)
        lookup.ai_source = "ollama"
    except TimeoutError:
        lookup.ai_fallback_reason = "provider_timeout"
    except (ValueError, TypeError, AttributeError, httpx.HTTPError):
        lookup.ai_fallback_reason = "simplification_unavailable_or_invalid"
    return lookup
