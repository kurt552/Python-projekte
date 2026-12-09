import os  # Laai die os-module sodat 'cls' in Windows CMD gebruik kan word om die skerm skoon te maak

# Funksies vir die POS-stelsel

def maak_skerm_skoon(): os.system("cls")  # Maak die CMD-skerm skoon met die 'cls'-opdrag

def voeg_item_by(lys, naam, prys): lys.append((naam, prys))  # Voeg 'n produknaam en sy prys as 'n item by die lys

def bereken_totaal(lys): return sum(prys for _, prys in lys)  # Tel al die produkpryse in die lys bymekaar en gee die totaal terug

def vertoon_uitset(lys):  # Definieer die funksie om al die gestoor produkte en die totaal te vertoon
    print()  # Druk 'n leë reël vir netjiese spasiëring op CMD
    for naam, prys in lys: print(f"{naam}   R{prys:.2f}")  # Loop deur elke item in die lys en druk naam en prys in Rand
    print("---------------")  # Druk 'n skeidingstreep onder die lys van produkte
    print(f"Totaal R{bereken_totaal(lys):.2f}")  # Roep bereken_totaal aan en druk die finale totaal uit

items = []  # Skep 'n leë lys waarin elke produk en prys gestoor sal word
sentinel = "klaar"  # Sentinel-veranderlike: tik 'klaar' om uit die for-lus te gaan

for _ in range(3):  # Sentinel-beheerde for-lus: herhaal tot maks 3 items of tot sentinel bereik word
    keuse = input("Voer produk in, 'c' (maak skerm skoon), of 'klaar' (stop): ").strip()  # Lees die gebruiker se invoer en verwyder ekstra spasies

    if keuse.lower() == sentinel:  # Kontroleer of die gebruiker die sentinel-waarde ('klaar') ingetik het
        break  # Verlaat die for-lus onmiddellik sodat die program klaarloop

    if keuse.lower() == "c":  # Kontroleer of die gebruiker 'c' gekies het om die uitset te verwyder
        maak_skerm_skoon()  # Roep die funksie aan om die CMD-skerm skoon te maak
        continue  # Gaan terug na die begin van die for-lus vir die volgende invoer

    if keuse == "":  # Kontroleer of die produknaam leeg gelos is
        print("Produknaam mag nie leeg wees nie.")  # Waarsku die gebruiker as niks ingetik is nie
        continue  # Gaan terug na die begin van die for-lus

    prys = float(input(f"Prys vir {keuse}: "))  # Lees die prys van die produk in en skakel dit om na 'n desimale getal (float)
    voeg_item_by(items, keuse, prys)  # Roep die funksie aan om die produk en prys in die items-lys te stoor

vertoon_uitset(items)  # Roep die funksie aan om al die produkte en die totaal op CMD te vertoon