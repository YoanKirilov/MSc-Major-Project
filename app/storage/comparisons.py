"""Rebuild missing legacy comparisons for display without rewriting saved evidence."""

import asyncio

from app.profiling.history import compare_history
from app.schemas.common import observation_time
from app.schemas.scan import DeviceComparison

HISTORY_LIMIT = 50


async def saved_comparison_view(store, document):
    missing = {device.device_id for device in document.devices if device.comparison is None}
    if document.source != "live" or document.phase != "finished" or not missing:
        return {}
    if observation_time(document.created_at) is None:
        reason = "The saved report has no reliable timestamp to select an earlier check."
        return {
            device_id: DeviceComparison(current_created_at=document.created_at, reason=reason)
            for device_id in missing
        }
    try:
        async with asyncio.timeout(5):
            # Select history relative to this report, so newer reports cannot crowd it out.
            page = await store.list_scans(
                source="live", offset=0, limit=HISTORY_LIMIT, before=document.created_at
            )
            previous = []
            for entry in page["items"]:
                if entry.get("storage_status") != "ok":
                    continue
                try:
                    previous.append(await store.load_scan(entry["scan_id"]))
                except (OSError, ValueError):
                    continue
            projection = document.model_copy(deep=True)
            compare_history(projection, previous)
            # Keep recorded names, observations, guidance and existing comparisons intact.
            return {
                device.device_id: device.comparison
                for device in projection.devices
                if device.device_id in missing
            }
    except (OSError, ValueError, TimeoutError):
        reason = (
            "Earlier saved checks could not be read in time. Reload this report to try again; "
            "the saved scan evidence is unchanged."
        )
        return {
            device_id: DeviceComparison(current_created_at=document.created_at, reason=reason)
            for device_id in missing
        }
