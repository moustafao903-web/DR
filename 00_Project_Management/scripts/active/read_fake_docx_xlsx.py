import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

def show_text_file(fp):
    print("=" * 70)
    print(f"FILE: {os.path.basename(fp)} ({os.path.getsize(fp)} bytes)")
    print(f"PATH: {fp}")
    with open(fp, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
        print("LENGTH:", len(content))
        print("CONTENT:\n", content[:2500])
        if len(content) > 2500:
            print("\n... [TRUNCATED] ...\n", content[-500:])

g2_dir = r"C:\Users\Ahmed Shamkh\OneDrive\Desktop\رسالة دكتورahs\MASTER_RESEARCH_PROJECT\04_G2_COMPARATIVE_STUDIES\03_G2_002_DIRECT_STUDIES_ANALYSIS"
for f in os.listdir(g2_dir):
    show_text_file(os.path.join(g2_dir, f))

g3_dir = r"C:\Users\Ahmed Shamkh\OneDrive\Desktop\رسالة دكتورahs\MASTER_RESEARCH_PROJECT\05_G3_METHODOLOGY_DESIGN\01_G3_001_EXECUTION"
for f in os.listdir(g3_dir):
    show_text_file(os.path.join(g3_dir, f))
