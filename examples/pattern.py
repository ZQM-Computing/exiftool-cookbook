#!/usr/bin/env python3
"""Convert ExifTool GPS and date fields into an ISO-style record.

Offline pattern from the ZQM Computing cookbook series. Uses bundled sample
data only: no credentials, network calls, or upstream tool binaries.
"""
from __future__ import annotations

import json
import math
import re
from typing import Any

SAMPLE: Any = {"FileName":"photo.jpg","GPSLatitude":"28.5","GPSLongitude":"-81.3","CreateDate":"2026:01:02 03:04:05"}


def pattern(data: Any) -> dict:
    """Return a flat, JSON-serializable record from the sample input."""
    created = data.get("CreateDate", "").replace(":", "-", 2).replace(" ", "T")
    return {"file": data.get("FileName", ""), "lat": float(data["GPSLatitude"]), "lon": float(data["GPSLongitude"]), "created": created}


if __name__ == "__main__":
    print(json.dumps(pattern(SAMPLE), indent=2, sort_keys=True))
