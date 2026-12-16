f = [0, 1, 2]
for n in range(3, 51):
    if n % 2 == 0:
        f.append((n + f[n - 2]) // 5)
    else:
        f.append((2 * n + f[n - 1] + f[n - 2]) // 4)

print(f[50])
