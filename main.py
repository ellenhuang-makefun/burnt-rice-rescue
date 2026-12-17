import os
parts = []
parts.append("1. Off heat; stand pot on a cold wet towel 2 min. ")
parts.append("Never stir: smoke stays below.\n")
parts.append("2. Spoon pale rice in shallow layers to a clean bowl, ")
parts.append("stop 2 cm above crust, drop dark grains.\n")
parts.append("3. Spread 2 min to vent, fork-fluff, ")
parts.append("cover with damp towel 5 min to lift smell.")
entry = "".join(parts)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(entry)
print(entry)
