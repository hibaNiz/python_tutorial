n = float(input())
approx = 0.5 * n
for _ in range(100):
    approx = 0.5 * (approx + n / approx)
print(approx)
