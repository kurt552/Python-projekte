#CMDS Sakrekenaar : Doen + , - , * < , /  maak die skerm skoon (c) , en stop die program (q) (sentinel) .

import os  # # Laai die os-module sodat stelselopdragte soos 'cls' in Windows CMD uitgevoer kan word
# Funkies vir die Sakrekenaar

def plus (a , b ): return a + b                                                # Definieer die 'plus'-funksie met twee getalle (a en b) en gee hul som terug
def minus (a , b ): return a - b                                               # Definieer die 'minus'-funksie met twee getalle (a en b) en gee die verskil (a minus b) terug
def maal (a , b ): return a * b                                                # Definieer die 'maal'-funksie met twee getalle (a en b) en gee hul produk terug
def deel (a , b): return "kan nie deel deur nul nie" if b == 0 else a / b      # Definieer die 'deel'-funksie met twee getalle (a en b) en gee hul verhouding terug

sentinel = ""  # Skep die sentinel-veranderlike wat bepaal wanneer die lus moet stop ('q' beëindig die program)
while sentinel != "q":  # # Sentinel-beheerde while-lus: bly herhaal solank sentinel nie gelyk is aan 'q' nie
    keuse = input ("Kies (+ , - , * , / ), c : (maak skerm skoon), q : (stop program):"). strip().lower() # Lees die gebruiker se keuse in, verwyder ekstra spasies (.strip()) en maak kleinletters (.lower())
    if keuse == "q":        # Kontroleer of die gebruiker 'q' ingetik het om die program te stop
        sentinel = "q"      # Stel sentinel op 'q' sodat die stopvoorwaarde van die lus geaktiveer word
        break               # Verlaat die lus onmiddellik sodat die program stop

    if keuse == "c":        # Kontroleer of die gebruiker 'c' ingetik het om die CMD-skerm skoon te maak
        os.system("cls")    # Stuur die 'cls'-opdrag na Windows CMD om bestaande uitset op die skerm te verwyder
        continue            # Slaan die res van hierdie lus-iterasie oor en gaan terug na die begin vir 'n nuwe keuse

    if keuse in ("+" , "-" , "*" , "/"):          # Kontroleer of die gebruiker een van die vier geldige rekenkundige operateurs gekies het
        a = float (input("Eerste getal:  "))      # Lees die eerste getal van die gebruiker en skakel dit om na 'n desimale getal (float)
        b = float (input("Tweede getal:  "))      # Lees die tweede getal van die gebruiker en skakel dit om na 'n desimale getal (float)

#Roep die toepaslike funksie aan gebaseer op die gebruiker se keuse en druk die resultaat uit 

        if keuse == "+":                              # Kontroleer of optelling ('+') gekies is
            print ("Antwoord:" , plus (a, b))         # Roep die 'plus'-funksie met a en b aan en druk die berekende som uit
        elif keuse == "-":                            # Kontroleer of aftrekking ('-') gekies is
            print ("Antwoord:" , minus (a, b))        # Roep die 'minus'-funksie met a en b aan en druk die berekende verskil uit
        elif keuse == "*":                            # Kontroleer of vermenigvuldiging ('*') gekies is
            print ("Antwoord:" , maal (a, b))         # Roep die 'maal'-funksie met a en b aan en druk die berekende produk uit
        elif keuse == "/":                            # Kontroleer of deling ('/') gekies is
            print ("Antwoord:" , deel (a, b))         # Roep die 'deel'-funksie met a en b aan en druk die resultaat (of nul-delingboodskap) uit