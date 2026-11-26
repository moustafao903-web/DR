import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

val_dir = r"C:\Users\Ahmed Shamkh\OneDrive\Desktop\رسالة دكتوراه\النسخة العاملة المعتمدة - مرحلة الإقفال\MASTER_RESEARCH_PROJECT\00_CONTROL\PROJECT_FINAL_VALIDATION"

print(f"Listing: {val_dir}")
for f in os.listdir(val_dir):
    fp = os.path.join(val_dir, f)
    print(f"  {f} ({os.path.getsize(fp)} bytes)")
