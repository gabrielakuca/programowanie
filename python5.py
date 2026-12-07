# #zad_1
# imie1=input("podaj imie: ")
# wynik1=int(input("podaj wynik"))
# imie2=input("podaj imie: ")
# wynik2=int(input("podaj wynik"))
# imie3=input("podaj imie: ")
# wynik3=int(input("podaj wynik"))
# #pierwszy
# if wynik1 >0 and wynik1<100:
#     if wynik1<=49:
#         print(imie1)
#         print("ocena: 2")
#     elif wynik1<=69:
#         print(imie1)
#         print("ocena: 3")
#     elif wynik1<=89:
#             print(imie1)
#             print("ocena: 4")
#     else:
#          print(imie1)
#          print("ocena: 5")
# #drugi
# if wynik2 >0 and wynik2<100:
#     if wynik2<=49:
#         print(imie2)
#         print("ocena: 2")
#     elif wynik2<=69:
#         print(imie2)
#         print("ocena: 3")
#     elif wynik2<=89:
#             print(imie2)
#             print("ocena: 4")
#     else:
#          print(imie2)
#          print("ocena: 5")
# #trzeci
# if wynik3 >0 and wynik3<100:
#     if wynik3<=49:
#         print(imie3)
#         print("ocena: 2")
#     elif wynik3<=69:
#         print(imie3)
#         print("ocena: 3")
#     elif wynik3<=89:
#             print(imie3)
#             print("ocena: 4")
#     else:
#          print(imie3)
#          print("ocena: 5")

#zad_2
# def ocena(punkty):
#     if punkty<50:
#         return 2
#     elif punkty <70:
#         return 3
#     elif punkty<90:
#         return 4
#     else:
#         return 5
# for i in range(3):
#     imie=input("podaj imie: ")
#     wynik=int(input("podaj wynik"))
#     zwrot = ocena(wynik)
#     print(f"{imie}, {zwrot}")

# #zad_3
# def przywitaj(imie):
#     return f'Czesc, {imie}'
# print(przywitaj("Ada"))
# print(przywitaj("Jan"))

#zad_4
# def kwadrat(liczba):
#      return liczba*liczba
# n = int(input("podaj liczbe"))
# print(kwadrat(n))

#zad_5
# def czy_parzysta(liczba):
#      if liczba%2==0:
#           return True
#      else:
#           return False
# n = int(input("Podaj liczba: "))
# print(czy_parzysta(n))

#zad_6
# def suma_liczb(lista):
#      suma = 0
#      if len(lista)==0:
#           return 0
#      else:
#           for i in range(len(lista)):
#                suma += lista[i]
#           return suma
# n = int(input("podaj liczbe: "))
# liczby = []
# for i in range(n):
#      m = int(input("podaj liczbe do listy: "))
#      liczby.append(m)
# print(suma_liczb(liczby))

#zad_7
# def dodatnie_liczby(lista):
#     dodatnie = []
#     if len(lista)==0:
#         return 0
#     for i in range(len(lista)):
#         if lista[i]>0:
#             dodatnie.append(lista[i])
#     return dodatnie

# lista1 = [-2,4,0,4,7]
# print(dodatnie_liczby(lista1))
# lista2=[]
# print(dodatnie_liczby(lista2))

#zad_8
# def wczytaj_wynik(wynik):
#     wynik = int(input("podaj wynik: "))
#     while wynik<0 or wynik>100:
#         print("niepoprawny wynik")
#         wynik = int(input("podaj wynik: "))
#     return wynik


# m = int(input("podaj liczbe"))
# wyniki =[]
# for i in range(m):
#     wyniki.append(wczytaj_wynik(i))
# print(wyniki)

#zad_9
# def wczytaj_wynik(wynik):
#     wynik = int(input("podaj wynik: "))
#     while wynik<0 or wynik>100:
#         print("niepoprawny wynik")
#         wynik = int(input("podaj wynik: "))
#     return wynik

# def suma_liczb(lista):
#      suma = 0
#      if len(lista)==0:
#           return 0
#      else:
#           for i in range(len(lista)):
#                suma += lista[i]
#           return suma

# def srednia(wyniki):
#      if len(wyniki)>0:
#           return suma_liczb(wyniki)/len(wyniki)
#      else: 
#           return 0

# def liczba_zaliczeń(wyniki):
#     result = 0
#     for i in range(len(wyniki)):
#         if wyniki[i]>=50:
#             result += 1
#     return result
    
     
# m = int(input("podaj liczbe"))
# wyniki1 =[]
# for i in range(m):
#     wyniki1.append(wczytaj_wynik(i))
# print(f"wyniki: {wyniki1}")
# print(f"średnia: {srednia(wyniki1)}")
# print(f"zaliczone: {liczba_zaliczeń(wyniki1)}")
