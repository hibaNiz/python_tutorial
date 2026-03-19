s = input()
l = len(s)
if l % 2 == 0 and s[: l // 2] == s[l // 2 :]:
    print("Symmetrical")
else:
    print("Not Symmetrical")

if s == s[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")
