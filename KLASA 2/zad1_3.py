def ostatnia(x):
    return x % 10

def skróć(x):
    return x // 10

def dopisz(x):
    return x * 10

def f(a, b):
    if b == 0:
        return 0
    k = ostatnia(b)
    w = f(a, skróć(b))
    w = dopisz(w)
    while k > 0:
        w = w + a
        k = k -1
    return w

print(f(4, 125))