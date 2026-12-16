f = [0, 1, 1]
for n in range(3, 2049):
    if n % 2 == 1:
        f.append(f[n - 1] + n)
    else:
        f.append(f[n - 3] + 2 * n)

print(f[2048] - f[2041])
