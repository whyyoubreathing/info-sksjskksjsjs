f = {3001: 1, 3002: 1}
for n in range(3000, 33, -1):
    if n % 2 == 0:
        f[n] = f[n + 1] - n + 1
    else:
        f[n] = f[n + 2] - 2 * n + 2

print(2 * f[39] - 2 * f[34])
