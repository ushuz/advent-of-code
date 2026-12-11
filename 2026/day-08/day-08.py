# Seed: grbnkwpq
# Password start: 1349
# Password length: 16

seed = "grbnkwpq"
password_start = 1349
password_length = 16

def algo(seed, length):
    s = seed
    n = 1
    while len(s) < length:
        s += "".join(reversed(s[n-1:n-1+n]))
        n += 1
    return s

print(algo("abcde", 60 + 8)[60-1:60-1+8])
print(algo(seed, password_start + password_length)[password_start-1:password_start-1+password_length])
