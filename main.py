# Entry program for the Houseplant's Complaint bounty: writes the line
# to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
import os

TEXT = 'Day 7 without water. I have begun photosynthesizing out of spite and naming the dust. Even the cactus looks worried. A hose would be nice.'

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
print(len(TEXT), "chars")
