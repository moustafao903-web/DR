import os
import json

base = r'C:\Users\Ahmed Shamkh\OneDrive\Desktop\رسالة دكتوراه'
for item in os.listdir(base):
    full = os.path.join(base, item)
    if os.path.isdir(full) and 'MASTER' in item:
        print('Found:', item)
        for root, dirs, files in os.walk(full):
            if '06_G4' in root or '07_G5' in root:
                print('  ', root)
                for f in files:
                    print('    ', f)
