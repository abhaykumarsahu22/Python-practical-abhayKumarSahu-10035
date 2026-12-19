# Name: Abhay Kumar Sahu | ERP No: RU-25-10035 | Unit: 2 | Question: 2.2

ops = 0

def fib(n):
    return n if n <= 1 else fib(n - 1) + fib(n - 2)

def fact(n):
    return 1 if n <= 1 else n * fact(n - 1)

def rsum(lst):
    return 0 if not lst else lst[0] + rsum(lst[1:])

def bsearch(lst, t, l=0, r=None):
    if r is None:
        r = len(lst) - 1
    if l > r:
        return -1
    m = (l + r) // 2
    if lst[m] == t:
        return m
    return bsearch(lst, t, l, m - 1) if lst[m] > t else bsearch(lst, t, m + 1, r)

def calc_discount(price, disc=0.1):
    global ops
    ops += 1
    return round(price * (1 - disc), 2)

while True:
    print("\n1.Fibonacci 2.Factorial 3.Rec Sum 4.Binary Search 5.Pipeline 6.Ops Count 7.Exit")
    ch = input("Choice: ")
    if ch == "1":
        ops += 1
        n = int(input("Terms: "))
        print([fib(i) for i in range(n)])
    elif ch == "2":
        ops += 1
        print(fact(int(input("n: "))))
    elif ch == "3":
        ops += 1
        lst = list(map(int, input("Numbers: ").split()))
        print("Sum:", rsum(lst))
    elif ch == "4":
        ops += 1
        lst = sorted(map(int, input("Numbers: ").split()))
        t = int(input("Target: "))
        print("Sorted:", lst, "| Index:", bsearch(lst, t))
    elif ch == "5":
        ops += 1
        lst = list(map(int, input("Numbers: ").split()))
        pos = list(filter(lambda x: x >= 0, lst))
        ev = list(filter(lambda x: x % 2 == 0, pos))
        sq = list(map(lambda x: x ** 2, ev))
        dc = list(map(lambda x: calc_discount(price=x, disc=0.15), pos))
        print("Cleaned:", pos, "| Evens:", ev, "| Squared:", sq, "| 15% Off:", dc)
    elif ch == "6":
        print("Total operations:", ops)
    elif ch == "7":
        break