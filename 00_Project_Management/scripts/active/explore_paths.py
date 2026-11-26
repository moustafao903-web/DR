import os

base = r'C:\Users\Ahmed Shamkh\OneDrive\Desktop\رسالة دكتوراه'

# List all items in base dir
print("=== Contents of base directory ===")
for item in os.listdir(base):
    full = os.path.join(base, item)
    if os.path.isdir(full):
        print(f"[DIR] {item}")
    else:
        print(f"[FILE] {item}")
