#zadaj cislo a spocitaj jeho cifry
number=int(input("zadaj mi cislo: "))
scitovac_cifier = 0
while number!=0: #!= znamená nerovná sa
    cifra = number%10
    scitovac_cifier+=cifra
    number = number//10
print(scitovac_cifier)
