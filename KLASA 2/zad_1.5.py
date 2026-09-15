#Zadanie 1.5 pseudokod
A = [0, 1, 2, 3]
n = len(A) - 1
s = 5
B = [False] * (s + 1)

def Tura(k):
    for i in range(s, A[k] - 1, -1):
        if B[i - A[k]] == True and B[i] == False:
            B[i] = True

B[0] = True 
for k in range(1, n + 1):
    Tura(k)

print(B[s])
print(B)