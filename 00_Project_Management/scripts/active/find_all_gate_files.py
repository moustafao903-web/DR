import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

search_roots = [
    r"C:\Users\Ahmed Shamkh\OneDrive\Desktop",
    r"C:\Users\Ahmed Shamkh\OneDrive",
    r"C:\Users\Ahmed Shamkh\Desktop"
]

seen_roots = []
for sr in search_roots:
    if os.path.exists(sr) and sr not in seen_roots:
        seen_roots.append(sr)

print("Searching roots:", seen_roots)

matches = []

for sr in seen_roots:
    print(f"\nScanning: {sr} ...")
    for root, dirs, files in os.walk(sr):
        # Skip some heavy dirs like .git, node_modules, .venv
        dirs[:] = [d for d in dirs if d not in ['.git', 'node_modules', '.venv', '__pycache__', 'AppData', '$Recycle.Bin']]
        for f in files:
            fl = f.lower()
            if any(k in fl for k in ['g1_', 'g2_', 'g3_', 'g0_', 'critical_analysis', 'comparative', 'gap_and_contribution', 'methodology_design', 'chapter_completeness', 'thesis_general_diagnosis']):
                fp = os.path.join(root, f)
                matches.append(fp)

print(f"\nFound {len(matches)} matching files:")
for m in matches:
    try:
        sz = os.path.getsize(m)
        print(f"  {m} ({sz} bytes)")
    except Exception as e:
        print(f"  {m} ({e})")
