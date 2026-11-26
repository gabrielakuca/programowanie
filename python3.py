# #zad1A
# n = int(input("podaj liczbe"))
# for i in range(n):
#     print(i+1)

# #zad1B
# m = int(input("podaj liczbe"))
# liczba = 1
# while liczba <=m:
#     print(liczba)
#     liczba += 1

#zad2
# n = int(input("podaj liczbe"))
# while n >= 0:
#     print(n)
#     if n==0:
#             print("start")
#     n = n - 1

#zad3
# n=int(input("podaj liczbe"))
# for i in range(1,n+1):
#     if i%2==0:
#         print(i)

#zad4
n=int(input("podaj liczbe"))
# for i in range(1,n+1):
#     print(i*"#")
#zad4_pętle
# for i in range(1,n+1):
#     for j in range(i):
#         print("#",end="")
#     print()

#zad5
# n=int(input("podaj liczbe"))
# wynik = 0
# for i in range(n+1):
#     wynik = wynik +i
# print(wynik)

#zad6
# n=int(input("podaj liczbe"))
# suma = 0
# liczba_wartosci = 0
# if n == 0:
#     print("suma:0")
#     print("liczba wartosci:0")
# while n!=0:
#     suma = suma + n
#     liczba_wartosci +=1
#     n = int(input("podaj liczbe"))
# print("suma to "+str(suma))
# print("liczba wartosci to "+str(liczba_wartosci))

#zad7
# liczba_studentow = int(input("podaj ile studentow"))
# suma = 0
# for i in range(liczba_studentow):
#     wynik = int(input("podaj wynik"))
#     while wynik<0 or wynik>100:
#         print("niepoprawny wynik")
#         wynik = int(input("podaj wynik"))
#     suma = suma + wynik
# print(suma)

#zad8
# n=int(input("podaj liczbe"))
# poprawne = 0
# for i in range(1,n+1):
#     kwadrat=int(input("podaj kwadrat " + str(i)))
#     liczba_prob = 0
#     while liczba_prob!=3:
#         print(liczba_prob)
#         if kwadrat == i*i:
#             print("poprawna odpowiedz")
#             poprawne+=1
#             break
#         else:
#             print("niepoprawna odpowiedz")
#             kwadrat=int(input("podaj kwadrat " + str(i)))
#             liczba_prob += 1
# print(f"Poprawne odp: {poprawne}")
            
    
