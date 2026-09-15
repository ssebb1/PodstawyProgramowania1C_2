def niewiem(n):

    p = 1
    q = n

    while p < q:
        s = (p + q) // 2
        if s * s * s < n:
            p = s + 1
        else:
            p = s

    return p

for n in range(1, 1000000):
    if niewiem(n) == 10:
        print(n)5