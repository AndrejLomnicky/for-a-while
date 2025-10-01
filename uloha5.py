# z intervalu zisti parne cisla a spocitaj ich
zaciatok=int(input("zadaj mi zaciatok: "))
koniec=int(input("zadaj mi koniec: "))
pocet=0
suma=0
for cislo in range(zaciatok,koniec+1):
    if cislo%2==0:
        pocet+=1
        suma+=cislo
print(pocet,suma)


