amount = float(input())
rate = float(input())
years = int(input())
print("Year\tAmount")
for i in range(1, years + 1):
    amount = amount + (amount * (rate / 100))
    print(f"{i}\t{amount:.2f}")
