import sys

sys.stdout.reconfigure(encoding='utf-8')

p = r"C:\Users\Ahmed Shamkh\OneDrive\Desktop\رسالة دكتوراه\النسخة العاملة المعتمدة - مرحلة الإقفال\MASTER_RESEARCH_PROJECT\03_G1_DIAGNOSIS\03_G1_002_RECONCILIATION\G1_002R_01_REFERENCE_VERSION_VERIFICATION.xlsx"

with open(p, 'rb') as f:
    raw = f.read(500)
    print("First 500 bytes:")
    print(raw[:200])
    try:
        print("Decoded as text:")
        print(raw.decode('utf-8', errors='ignore'))
    except Exception as e:
        print(f"Decode error: {e}")
