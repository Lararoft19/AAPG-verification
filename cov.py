import os
import re
from collections import Counter

LOG_DIR = "work/log"
OUT_DIR = "coverage"

os.makedirs(OUT_DIR, exist_ok=True)

# Regex to capture instruction mnemonic
pattern = re.compile(r'\(0x[0-9a-fA-F]+\)\s+([a-zA-Z0-9._]+)')

for logfile in os.listdir(LOG_DIR):

    if not logfile.endswith(".log"):
        continue

    counter = Counter()

    path = os.path.join(LOG_DIR, logfile)

    with open(path, "r", errors="ignore") as f:

        for line in f:

            m = pattern.search(line)

            if m:
                instr = m.group(1)
                counter[instr] += 1

    total = sum(counter.values())
    unique = len(counter)

    report = []

    report.append("="*60)
    report.append(f"Coverage Report : {logfile}")
    report.append("="*60)
    report.append("")
    report.append(f"Total Instructions : {total}")
    report.append(f"Unique Instructions: {unique}")
    report.append("")
    report.append("Instruction Frequency")
    report.append("-"*60)

    for inst, count in sorted(counter.items()):
        report.append(f"{inst:<20}{count}")

    outfile = os.path.join(
        OUT_DIR,
        logfile.replace(".log", ".txt")
    )

    with open(outfile, "w") as f:
        f.write("\n".join(report))

    print(f"Generated {outfile}")
