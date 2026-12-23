def f(x):
    p = (x & 13 != 0) or (x & a != 0)
    q = (x & a != 0) and (x & 39 == 0)
    return (p <= (x & 13 != 0)) or q


for a in range(255, 0, -1):
    if all(f(x) for x in range(1, 10001)):
        print(a)
        break
