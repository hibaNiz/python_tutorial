text = input()
shift = int(input())


def encrypt(t, s):
    res = ""
    for char in t:
        if char.isalpha():
            start = ord("a") if char.islower() else ord("A")
            res += chr((ord(char) - start + s) % 26 + start)
        else:
            res += char
    return res


def decrypt(t, s):
    return encrypt(t, -s)


enc = encrypt(text, shift)
dec = decrypt(enc, shift)
print(enc)
print(dec)
