import os

base = r'C:\Users\Ahmed Shamkh\OneDrive\Desktop\رسالة دكتوراه\MASTER_RESEARCH_PROJECT'
qc_dir = os.path.join(base, '06_G4_FIELD_VERIFICATION', '06_G4_FINAL_QUALITY_CONTROL')

print("=== QC directory status ===")
print("Exists:", os.path.exists(qc_dir))
if os.path.exists(qc_dir):
    files = os.listdir(qc_dir)
    print(f"Files ({len(files)}):")
    for f in sorted(files):
        full_path = os.path.join(qc_dir, f)
        size = os.path.getsize(full_path)
        print(f"  {f} ({size:,} bytes)")
else:
    print("QC directory NOT found!")
    # Show what's in 06_G4_FIELD_VERIFICATION
    parent_dir = os.path.join(base, '06_G4_FIELD_VERIFICATION')
    print("Parent dir:", os.path.exists(parent_dir))
    if os.path.exists(parent_dir):
        print("Contents:", os.listdir(parent_dir))
