T = '-defragmentacja'
n = len(T) - 1
S = [''] * (n + 1)
k = 3

a = n // k
c = n - a
for i in range(1, n + 1):
    if i % k == 0:
        b = n // k
        S[n - a + b] = T[i]
    else:
        S[c] = T[i]
        c = c - 1

print(''.join(S))

