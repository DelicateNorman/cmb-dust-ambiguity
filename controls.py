"""A contact can fall between grid nodes. Check that overclaims fail."""

from copy import deepcopy
import json
from pathlib import Path
import runpy

check = runpy.run_path("verify.py")["verify"]
d = json.loads(Path("certificate.json").read_text())
for key, value in [("A", "9.518902e-6"), ("leak", "2.086239e-6"), ("dust", "0.12499")]:
    bad = deepcopy(d)
    if key == "dust":
        bad[key][0][0] = value
    else:
        bad[key] = value
    try:
        check(bad)
    except (ValueError, AssertionError) as exc:
        print("rejected", key, value, type(exc).__name__, str(exc))
    else:
        raise AssertionError(key)
