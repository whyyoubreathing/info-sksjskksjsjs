f = {10000: 10000, 10001: 10001}
for n in range(9999, 79, -1):
    if n % 2 == 0:
        f[n] = f[n + 2] - 3
    else:
        f[n] = f[n + 2] + 1

print(f[94] - f[80])
