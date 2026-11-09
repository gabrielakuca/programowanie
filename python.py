# #zad1
# pierwsza = 8
# druga = float(2)
# suma = pierwsza + druga
# print(suma)
# print(type(suma))
# różnica = pierwsza - druga
# print(różnica)
# print(type(różnica))
# iloczyn = pierwsza*druga
# print(iloczyn)
# print(type(iloczyn))
# iloraz = pierwsza/druga
# print(iloraz)
# print(type(iloraz))

#zad2
# tekst1= "8"
# tekst2 ="2"
# print(tekst1+tekst2)
# print(tekst1*3)
# print(int(tekst1)-int(tekst2))
# print(int(tekst1)+int(tekst2))

#zad3
# całk = 7
# zmienn = 7.0
# czy_takie_same = całk==zmienn
# print(czy_takie_same)
# czy_rózne=całk!=zmienn
# print(czy_rózne)
# która_wieksza=całk>zmienn
# print(która_wieksza)

# #zad4
# liczba1 = int(input("pierwsza liczba"))
# print("start")
# if liczba1<0:
#     print("liczba ujemna, koniec")
# elif liczba1==0:
#     print("to 0")
# else:
#     print("liczba dodatnia")

#zad5
# liczba = int(input("podaj liczbe"))
# if liczba>0:
#     print("liczba dodatnia")
# elif liczba==0:
#     print("to 0")
# else:
#     print("liczba ujemna")

# if liczba%2==0:
#     print("parzyste")
# else:
#     print("nieparzyste")

#zad6
pierwsza_liczba = float(input("pierwsza"))
operator = str(input("dzialanie"))
druga_liczba = float(input("druga"))
if operator == "+":
    suma = pierwsza_liczba+druga_liczba
    print(suma)
if operator =="-":
    roznica=pierwsza_liczba-druga_liczba
    print(roznica)
if operator =="*":
    iloczyn=pierwsza_liczba*druga_liczba
    print(iloczyn)
if operator =="/":
    if druga_liczba != 0:
        iloraz = pierwsza_liczba/druga_liczba
        print(iloraz)
    else:
        print("pamietaj cholero nie dziel przez 0!")