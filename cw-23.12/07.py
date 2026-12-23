def f(x):
    return (x & 30 != 4) or ((x & 35 == 1) <= (x & a == 0))


for a in range(63, 0, -1):
    if all(f(x) == 1 for x in range(1, 65)):
        print(a)
        break
