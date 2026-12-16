f = [0, 1, 2]
for n in range(3, 39):
    if n % 2 == 1:
        f.append(f[n - 1] + f[n - 2] + 1)
    else:
        f.append(sum(f))

print(f[38])
