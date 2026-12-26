import sys
import traceback
from pathlib import Path

CST_DIR = Path(
    r"C:\Program Files (x86)\CST Studio Suite 2024"
)

API_DIR = (
    CST_DIR
    / "AMD64"
    / "python_cst_libraries"
)

print("=" * 55)
print("UNIVERSAL ANTENNA DESIGNER")
print("CST PYTHON API DIAGNOSTICS")
print("=" * 55)

print("\n[1] CST installation:")
print(CST_DIR.exists())

print("\n[2] API directory:")
print(API_DIR)

print("Exists:", API_DIR.exists())

if not API_DIR.exists():

    raise SystemExit(
        "CST Python API directory not found."
    )

sys.path.insert(
    0,
    str(API_DIR)
)

print("\n[3] Import CST package:")

try:

    import cst

    print("SUCCESS:", cst.__file__)

except Exception:

    traceback.print_exc()

    raise SystemExit(
        "Cannot import CST package."
    )

print("\n[4] Import CST interface:")

try:

    import cst.interface

    print("SUCCESS")

except Exception:

    traceback.print_exc()

    raise SystemExit(
        "Cannot import cst.interface"
    )

print("\n[5] DesignEnvironment class:")

try:

    print(
        cst.interface.DesignEnvironment
    )

except Exception:

    traceback.print_exc()

    raise SystemExit(
        "DesignEnvironment unavailable"
    )

print("\n[6] Initialize CST environment:")

try:

    environment = (
        cst.interface.DesignEnvironment()
    )

    print("SUCCESS")
    print("Environment:", environment)

except Exception:

    traceback.print_exc()

    raise SystemExit(
        "CST environment initialization failed."
    )

print("\n" + "=" * 55)
print("CST API TEST COMPLETED")
print("=" * 55)
