n = int(input())
s = str(n)
l = len(s)
total = sum(int(i) ** l for i in s)
if total == n:
    print("Armstrong")
else:
    print("Not Armstrong")
