# Name: Abhay Kumar Sahu | ERP No: RU-25-10035 | Unit: 1 | Question: 1.2

import re

txt = input("Enter paragraph: ")
pwd = input("Enter password: ")

words = txt.split()
sents = [s for s in re.split(r'[.!?]+', txt) if s.strip()]
up = sum(c.isupper() for c in txt)
lo = sum(c.islower() for c in txt)
dg = sum(c.isdigit() for c in txt)
sp = sum(c.isspace() for c in txt)
sy = len(txt) - (up + lo + dg + sp)

clean = [re.sub(r'[^a-zA-Z0-9]', '', w).lower() for w in words]
pals = [w for w in clean if len(w) > 1 and w == w[::-1]]
revs = [w[::-1] for w in words]

masked = re.sub(r'(\w)\w+(@\w+\.\w+)', r'\1***\2', txt)
masked = re.sub(r'\b(\d{2})\d{6}(\d{2})\b', r'\1******\2', masked)

rules = [
    len(pwd) >= 10,
    any(c.isupper() for c in pwd) and any(c.islower() for c in pwd),
    any(c.isdigit() for c in pwd),
    any(not c.isalnum() and not c.isspace() for c in pwd),
    not any(c.isspace() for c in pwd)
]
score = sum(rules)

print("\n--- Text Report ---")
print(f"Words: {len(words)} | Sentences: {len(sents)}")
print(f"Upper: {up} | Lower: {lo} | Digits: {dg} | Spaces: {sp} | Symbols: {sy}")
print("Palindromes:", pals)
print("Reversed words:", " ".join(revs))
print("Masked preview:", masked)
print(f"\nPassword Score: {score}/5")