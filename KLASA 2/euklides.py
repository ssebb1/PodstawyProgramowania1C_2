def NWD1(a, b):
    while a != 0 and b != 0:
        if a > b:
            a = a - b
        else:
            b = b - a
    if a > 0:
        return a
    else:
        return b

print(NWD1(1, 5))

def NWD2(a, b):
    while a != 0 and b != 0:
        if a > b:
            a = a % b
        else:
            b = b % a
    if a > 0:
        return a
    else:
        return b

print(NWD2(72, 120))

def NWW(a, b):
    return a * b // NWD2(a, b)

print(NWW(12, 18))