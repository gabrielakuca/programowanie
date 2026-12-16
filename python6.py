import math
import numpy as np


#zad_1
# x = int(input("podaj x: "))
# y = int(input("podaj y: "))
# dx = int(input("podaj dx: "))
# dy = int(input("podaj dy: "))
# wektor_pozycji = np.array([x, y], dtype=float)
# wektor_przesuniecia = np.array([dx, dy], dtype=float)
# print(wektor_pozycji)
# print(wektor_przesuniecia)

# def przesun(pozycja, przesuniecie):
#     nowa_pozycja = pozycja+przesuniecie
#     return nowa_pozycja.tolist()
# print(f"pozycja: {przesun(wektor_pozycji, wektor_przesuniecia)}")

#zad_2
# x = float(input("podaj x: "))
# y = float(input("podaj y: "))
# cel_x = float(input("podaj cel_x: "))
# cel_y = float(input("podaj cel_y: "))
# wektor_pozycji = np.array([x, y])
# wektor_celu = np.array([cel_x, cel_y])

# def odleglosc_math(pozycja, cel):
#     roznica_x= cel[0]*cel[0]-pozycja[0]*pozycja[0]
#     roznica_y = cel[1]*cel[1]-pozycja[1]*pozycja[1]
#     wynik = math.sqrt(roznica_x + roznica_y)
#     return wynik
# print(odleglosc_math(wektor_pozycji, wektor_celu))

# def odleglosc_numpy(pozycja, cel):
#     return np.linalg.norm(cel-pozycja)
# print(odleglosc_numpy(wektor_pozycji, wektor_celu))
# print(math.isclose(odleglosc_math(wektor_pozycji, wektor_celu), odleglosc_numpy(wektor_pozycji, wektor_celu), rel_tol=1e-9, abs_tol=1e-9))

#zad_3
# x = float(input("podaj x: "))
# y = float(input("podaj y: "))
# cel_x = float(input("podaj cel_x: "))
# cel_y = float(input("podaj cel_y: "))
# wektor_pozycji = np.array([x, y])
# wektor_celu = np.array([cel_x, cel_y])
# def wektor_do_celu(pozycja, cel):
#     wynik_x = cel[0] - pozycja[0]
#     wynik_y = cel[1] - pozycja[1]
#     return np.array([wynik_x, wynik_y], dtype=float)
# print(f"wektor: {wektor_do_celu(wektor_pozycji, wektor_celu)}")
# print(f"odleglosc: {odleglosc_numpy(wektor_pozycji, wektor_celu):.3f}")

#zad_4
n = int(input("podaj liczbe pomiarow: "))
pomiary = []
for i in range(n):
    m = float(input("podaj pomiar: "))
    pomiary.append(m)
print(pomiary)

# def filtruj_pomiary(lista_pomiarow):
#     poprawne = []
#     liczba_poprawnych = 0
#     for i in range(len(lista_pomiarow)):
#         if lista_pomiarow[i]>=0.1 and lista_pomiarow[i]<=10:
#             poprawne.append(lista_pomiarow[i])
#             liczba_poprawnych+=1
#     return poprawne, liczba_poprawnych
# print(f"lista:{filtruj_pomiary(pomiary)}")

pomiary_np = np.array(pomiary)
def filtruj_pomiary_np(lista_pomiarow):
    maska = (lista_pomiarow>=0.1) & (lista_pomiarow<=10)
    for i in range(len(lista_pomiarow)):
        poprawne = lista_pomiarow[maska]
    return poprawne.tolist(), len(poprawne)
print(f"maska: {filtruj_pomiary_np(pomiary_np)}")

#zad_5
def indeks_najblizszego(lista_poprawnych):
    pop = filtruj_pomiary_np()
