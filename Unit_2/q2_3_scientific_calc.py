# Name: Abhay Kumar Sahu | ERP No: RU-25-10035 | Unit: 2 | Question: 2.3

import math

class NegativeSqrtError(Exception):
    pass

hist = []

while True:
    print("\n1.+ 2.- 3.* 4./ 5.pow 6.sqrt 7.log 8.sin(deg) 9.History 0.Exit")
    ch = input("Choice: ")
    if ch == "0":
        break
    if ch == "9":
        for h in hist:
            print(h)
        continue

    status = "FAILED"
    try:
        if ch in "12345":
            a = float(input("a: "))
            b = float(input("b: "))
            if ch == "1": r = a + b
            elif ch == "2": r = a - b
            elif ch == "3": r = a * b
            elif ch == "4": r = a / b
            elif ch == "5": r = math.pow(a, b)
            entry = f"op{ch}({a}, {b}) = {r}"
        elif ch == "6":
            a = float(input("a: "))
            if a < 0:
                raise NegativeSqrtError("Cannot take sqrt of negative number.")
            r = math.sqrt(a)
            entry = f"sqrt({a}) = {r}"
        elif ch == "7":
            a = float(input("a: "))
            r = math.log(a)
            entry = f"log({a}) = {r}"
        elif ch == "8":
            a = float(input("Degrees: "))
            r = math.sin(math.radians(a))
            entry = f"sin({a}) = {r}"
        else:
            raise ValueError("Invalid menu option.")
    except (ValueError, ZeroDivisionError, OverflowError, NegativeSqrtError) as e:
        print("Error:", e)
    else:
        print("Result:", r)
        hist.append(entry)
        status = "SUCCESS"
    finally:
        print("Audit status:", status)