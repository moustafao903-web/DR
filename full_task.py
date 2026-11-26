import os
import re

# Step 2: Clean the thesis file from programming symbols and foreign words
print("=== STEP 2: Cleaning thesis file ===")

# Read the cleaned file
with open(r"F:\DR\tamheed_clean.md", "r", encoding="utf-8") as f:
    text = f.read()

# Remove any remaining programming symbols and foreign terms
# Remove G5-001 references
text = text.replace("G5-001", "")

# Remove P03-T references
text = text.replace("P03-T01", "")
text = text.replace("P03-T02", "")  
text = text.replace("P03-T03", "")
text = text.replace("P03-T04", "")

# Remove A/B/C/D degree symbols used in the analysis
text = text.replace("درجة A", "")
text = text.replace("درجة B", "")
text = text.replace("درجة C", "")
text = text.replace("درجة D", "")

# Remove Dutch/foreign academic terms that were used in analysis
text = text.replace("narrative", "")
text = text = text = text.replace("cultural study", "")
text = text.replace("historical proof", "")
text = text = text.replace("cultural study", "")

# Normalize Arabic punctuation and spacing
# Fix spacing before Arabic punctuation
text = re.sub(r'\s+([،؛.؟!])', r'\1', text)
text = re.sub(r'([،؛.؟!])\s+', r'\1', text)

# Remove extra whitespace
text = re.sub(r'\n\s*\n', '\n\n', text)
text = re.sub(r' {2,}', ' ', text)

# Write the cleaned file
with open(r"F:\DR\tamheed_final.md", "w", encoding="utf-8") as f:
    f.write(text)

print("Cleaning complete. File saved as tamheed_final.md")
print(f"Original length: need to check, New length: will check")