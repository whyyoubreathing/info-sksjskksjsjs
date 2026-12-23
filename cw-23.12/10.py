def f(x, y):
    return (x * y > a) or (x > y) or (11 > x)


for a in range(200, -1, -1):
    if all(f(x, y) == 1 for x in range(201) for y in range(201)):
        print(a)
        break
