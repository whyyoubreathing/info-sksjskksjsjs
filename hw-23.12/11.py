def f(x, y):
    return (x > 39) or (y > 26) or (2 * x + 4 * y < a)


for a in range(1, 2001):
    if all(f(x, y) for x in range(1, 51) for y in range(1, 51)):
        print(a)
        break
