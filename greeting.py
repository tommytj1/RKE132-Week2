""" Kirjuta programm, mis küsib kasutajalt tema perekonnanime ja sugu (vali „m“ või „n“).
Programm tervitab kasutajat vastavalt soole:

Kui kasutaja valib „m“, väljasta: „Tere, härra [Perekonnanimi]!“

Kui kasutaja valib „n“, väljasta: „Tere, proua [Perekonnanimi]!“

Kui kasutaja sisestab midagi muud, väljasta: „Tere tulemast, [Perekonnanimi]! (sugu ei olegi tähtis).“
"""
#Tervitus

#Küsi kasutajalt perekonnanime
perekonnanimi = input("Sisesta oma perekonnanimi: ")
#Küsi kasutajalt sugu
sugu = input('Sisesta oma sugu ("m" või "n"): ')
#kui sugu on m, siis ütle: „Tere, härra [perekonnanimi]!“
if sugu == "m":
    print(f"Tere, härra {perekonnanimi}!")
#muidu kui sugu on n, siis ütle: „Tere, proua [perekonnanimi]!“
elif sugu == "n":
    print(f"Tere, proua {perekonnanimi}!")
#kui kasutaja sisestab midagi muud kui "m" või "n" ütle: „Tere tulemast, [perekonnanimi]! (sugu ei olegi tähtis).“
else:
    print(f"Tere tulemast, {perekonnanimi}! (sugu ei olegi tähtis).")