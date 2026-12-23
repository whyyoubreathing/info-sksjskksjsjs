def f(x):
    return ((x % 10 == 0) and (x % 26 == 0) and (x >= 300)) <= (a <= x)


for a in range(1000, 0, -1):
    if all(f(x) == 1 for x in range(1, 1001)):
        print(a)
        break
