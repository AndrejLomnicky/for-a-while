# zisti ci je cislo prvocislo pomocou cyklu
number = int(input("zadaj mi cislo: "))
cn = 0
for delitel in range(2,int(number**0.5)+1):
    if number % delitel == 0:
        cn += 1
if cn == 0:
    print("je to prvocislo")
else:print("nie je to prvocislo")