def f(x, y):
    return (x < a) and (y < a) and (x * y > 1200)


for a in range(100, -1, -1):
    if all(f(x, y) == 0 for x in range(1, 101) for y in range(1, 101)):
        print(a)
        break
