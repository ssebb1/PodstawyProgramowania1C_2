'''glosy = []
glos = 'xd'
while glos != '':
    glos = input('Vote: ')
    if glos != '':
        glosy.append(glos)

for g in set(glosy):
    print(f'{g}: {glosy.count(g):}')'''


'''#sposob 2
slownik = {}
glos = 'xd'
while glos != '':
    glos = input('Vote: ')
    if glos != '':
        if glos in slownik:
            slownik[glos] += 1
        else:
            slownik[glos] = 1
print(slownik)

for g in slownik:
    print(f'{g}: {slownik[g]:}')'''

'''lista2d = [[14, 6, 3], [20, 4, 7], [11, 9, 5]]
wyniki = []

for i in range(len(lista2d[0])):
    a = 0
    for j in range(len(lista2d)):
        a += lista2d[j][i]
    wyniki.append(a)
print(wyniki)'''


#Zadanie 5
def report(points, maximum):
    print(points // maximum * 100)

