import os

LINE = ("Bitcoin over AI stocks this year: earnings have to justify AI's multiple "
        "every quarter, while Bitcoin only has to outlast fiat printers "
        "financing the same race - scarcity beats a P/E ratio.")

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w") as f:
    f.write(LINE + "\n")
print(LINE)
