import os

ENTRY = """Velvet Cafe Simmer (room scent only)
You need: 500 ml water; 2 tbsp whole coffee beans, lightly cracked; 1 vanilla pod, split and scraped; 1 tsp cocoa powder; 1 cinnamon stick; 2 strips orange peel, no white pith; 1 tsp brown sugar; 2 cardamom pods, crushed; a pinch of sea salt.
1. Toast the cracked beans and cardamom dry in a small saucepan for 30 seconds, add the rest, and bring just to a gentle simmer.
2. Lowest heat, 45 minutes, never boiling; top up with hot water if it drops below half.
3. Strain into a heatproof bowl for the room, or leave the pan uncovered on the off hob. Re-simmer once next day with 250 ml fresh water.
Scent: warm espresso softened by real vanilla, cocoa depth, a whisper of orange and spice - a quiet luxury cafe, never overpowering. Not for skin."""

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
os.chmod(path, 0o644)
