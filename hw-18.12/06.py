k = {20024: 1, 20022: -2, 20020: -3, 20014: 18}
answer = 0

for n in range(20024, 1000, -2):
    if k.get(n, 0) != 0:
        answer += k[n] * n
        k[n - 2] = k.get(n - 2, 0) + 2 * k[n]
        k[n - 6] = k.get(n - 6, 0) + 6 * k[n]

print(answer)
