# Name: Abhay Kumar Sahu | ERP No: RU-25-10035 | Unit: 4 | Question: 4.1

from collections import Counter
from datetime import datetime
import re

sample = [
    f"2026-12-19 10:{i:02d}:00 {['INFO','WARNING','ERROR'][i%3]} Service task {i} status check completed"
    for i in range(22)
]

with open("server.log", "w") as f:
    f.write("\n".join(sample))

with open("server.log", "r") as f:
    txt = f.read()

lines = txt.splitlines()
words = re.findall(r'[a-zA-Z]+', txt.lower())
lvls = {"INFO": 0, "WARNING": 0, "ERROR": 0}
for ln in lines:
    for k in lvls:
        if k in ln:
            lvls[k] += 1

top5 = Counter(words).most_common(5)
rep = (
    f"Lines: {len(lines)}\n"
    f"Words: {len(txt.split())}\n"
    f"Chars: {len(txt)}\n"
    f"Levels: {lvls}\n"
    f"Top 5 Words: {top5}\n"
)

with open("report.txt", "w") as f:
    f.write(rep)

with open("audit.txt", "a") as f:
    f.write(f"Executed at {datetime.now()}\n")

print(rep)