# Name: Abhay Kumar Sahu | ERP No: RU-25-10035  | Unit: 1 | Question: 1.1

import math

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def prime_factors(n):
    f, d = [], 2
    while d * d <= n:
        while n % d == 0:
            f.append(d)
            n //= d
        d += 1
    if n > 1:
        f.append(n)
    return f

while True:
    print("\n1.Prime & Factors 2.Armstrong & Palindrome 3.GCD/LCM 4.Pyramid 5.Future 6.Exit")
    try:
        ch = int(input("Choice: "))
    except ValueError:
        print("Invalid input.")
        continue

    if ch == 1:
        n = int(input("Number: "))
        print("Prime:", is_prime(n), "| Factors:", prime_factors(n))
    elif ch == 2:
        n = int(input("Number: "))
        s = str(abs(n))
        arm = sum(int(d) ** len(s) for d in s) == abs(n)
        pal = s == s[::-1]
        print("Armstrong:", arm, "| Palindrome:", pal)
    elif ch == 3:
        a = int(input("First number: "))
        b = int(input("Second number: "))
        g = math.gcd(a, b)
        l = abs(a * b) // g if g else 0
        print(f"GCD: {g} | LCM: {l}")
    elif ch == 4:
        r = int(input("Rows: "))
        for i in range(1, r + 1):
            print(" " * (r - i) + " ".join(str(j) for j in range(1, i + 1)))
    elif ch == 5:
        pass
        print("Feature coming soon.")
    elif ch == 6:
        break
    else:
        print("Invalid choice.")
        continue