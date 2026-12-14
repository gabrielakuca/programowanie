# # #zad1
pierwsza_liczba = float(input("podaj 1. liczbe: " ))
druga_liczba = float(input("podaj 2. liczbe: " ))
if druga_liczba!=0:
    iloraz = pierwsza_liczba/druga_liczba
    print(iloraz)
else:
    print("Nie można dzielić przez 0")

#zad_2
n = int(input("podaj liczbe: "))
suma_niepa = 0
for i in range(n+1):
    if i%2==1:
        suma_niepa+=i
print(suma_niepa)

#zad_3
m =  int(input("podaj liczbe"))
suma = 0
liczba_wartosci=0
while m!=-1:
    suma +=m
    liczba_wartosci+=1
    m=int(input("podaj liczbe"))
print(f"suma {suma}")
print(f"liczba wartosci {liczba_wartosci}")

#zad_4
n = int(input("podaj liczbe: "))
lista = []
for i in range(n):
    m = int(input("podaj liczbe do listy: "))
    lista.append(m)

nr_indeksu = 0
najm_wartosc = 10000000
for i in range(len(lista)):
    if lista[i]<najm_wartosc:
        najm_wartosc=lista[i]
        nr_indeksu=i
print(f"najmniejsza: {najm_wartosc}")
print(f"indeks: {nr_indeksu}")

#zad_5
n = int(input("podaj liczbe studentow: "))
results = []
for i in range(n):
    wynik = int(input("podaj wynik: "))
    while wynik <0 or wynik>100:
        print("niepoprawny wynik")
        wynik = int(input("podaj wynik: "))
    results.append(wynik)

p = int(input("podaj prog"))
niezal = 0
suma_niezal=0
for i in range(len(results)):
    if results[i]<p:
        niezal+=1
        suma_niezal+=results[i]

print(f"wyniki: {results}")
print(f"ponizej progu: {niezal}")
print(f"suma ponizej progu: {suma_niezal}")