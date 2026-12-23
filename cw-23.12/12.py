def treug(a, b, c):
    return a + b > c and a + c > b and b + c > a


def f(x):
    return treug(a, 7, x) <= ((max(x + 5, 14) <= 27) == (not treug(36, 21, x)))


for a in range(100, 0, -1):
    if all(f(x) == 1 for x in range(1, 108)):
        print(a)
        break
