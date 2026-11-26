import os
d = r"F:\DR"
l = os.listdir(d)
with open(r"F:\DR\files_list.txt", "w", encoding="utf-8") as f:
    f.write(str(l))
print("Done. Files count:", len(l))