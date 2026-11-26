import os, sys, datetime
sys.stdout.reconfigure(encoding='utf-8')
src = r"F:\DR\99_Old_Archive_TEMP"
dst = r"F:\DR\90_Archive\99_Old_Archive_TEMP"
print("BEFORE:")
print(f"  src exists: {os.path.exists(src)}")
print(f"  dst exists: {os.path.exists(dst)}")
if not os.path.exists(src):
    print("ERROR: source not found")
    sys.exit(1)
if os.path.exists(dst):
    print("ERROR: destination already exists")
    sys.exit(1)
try:
    os.rename(src, dst)
    print("MOVE: OK")
except Exception as e:
    print(f"MOVE: FAILED - {e}")
    sys.exit(1)
print("AFTER:")
print(f"  src exists: {os.path.exists(src)}")
print(f"  dst exists: {os.path.exists(dst)}")