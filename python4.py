# #zad_1
# liczby = [4, 7, 2, 9]
# print(f"dlugosc: {len(liczby)}")
# print(f"pierwszy: {liczby[0]}")
# print(f"ostatni: {liczby[-1]}")
# liczby[1] = 10
# print(f"lista: {liczby}")

# #zad_2
# n = int(input("podaj liczbe"))
# lista=[]
# if n==0:
#     print(None)
# elif n>0:
#     for i in range(n):
#         m = int(input("podaj kolejna liczbe"))
#         lista.append(m)
# for j in range(len(lista)):
#     print(lista[j])

#zad_3
# n = int(input("podaj liczbe"))
# lista=[]
# if n>0:
#     for i in range(n):
#         m = int(input("podaj kolejna liczbe"))
#         lista.append(m)
# suma = 0
# for j in range (len(lista)):
#     suma += lista[j]
# srednia = suma/len(lista)
# print(f"suma: {suma}")
# print(f"srednia: {srednia}")

#zad_4
# n = int(input("podaj liczbe"))
# lista=[]
# if n>0:
#     for i in range(n):
#         m = int(input("podaj kolejna liczbe"))
#         lista.append(m)
# dodatnie=[]
# for j in range(len(lista)):
#     if lista[j]>0:
#         dodatnie.append(lista[j])
# print(f"dodatnie: {dodatnie}")
# print(f"liczba dodatnich: {len(dodatnie)}")

#zad_5
# n = int(input("podaj liczbe"))
# lista=[]
# if n>0:
#     for i in range(n):
#         m = int(input("podaj kolejna liczbe"))
#         lista.append(m)
# najwieksza=lista[0]
# for j in range(len(lista)):
#     if najwieksza<lista[j]:
#         najwieksza=lista[j]
# print(f"najwieksza {najwieksza}")

#zad_6
# n = int(input("podaj liczbe studentow"))
# wyniki = []
# for i in range(n):
#     result=int(input(f"podaj wynik {i+1}. studenta"))
#     while result <0 or result>100:
#         print("niepoprawny wynik")
#         result = int(input(f"podaj wynik {i+1}. studenta"))
#     if result>=0 and result<=100:
#         wyniki.append(result)
# print(wyniki)
# suma=0
# zaliczenia=0
# for j in range(len(wyniki)):
#     suma+= wyniki[j]
#     if wyniki[j]>=50:
#         zaliczenia+=1
# srednia=suma/len(wyniki)
# print(f"srednia: {srednia}")
# print(f"liczba zaliczen: {zaliczenia}")

#zad_7
n = int(input("podaj liczbe"))
lista=[]
if n>=0:
    for i in range(n):
        m = int(input("podaj kolejna liczbe"))
        lista.append(m)
    szukana = int(input("podaj szukana wartosc"))
for j in range(len(lista)):
    if lista[j]==szukana:
        print(f"indeks: {j}")
if szukana not in lista:
    print("nie znaleziono")


    

