""" Arstid soovitavad juua päevas 2 liitrit vett.
Kirjuta programm, mis küsib kasutajalt, kui palju klaase vett ta juba joonud on. Oletame, et üks klaas = 250 ml.

Programm arvutab, mitu protsenti päevanormist on täidetud, ja annab tagasisidet:

Kui protsent < 50: väljasta: „Joo rohkem vett, keha vajab seda!“

Kui protsent < 100: väljasta: „Tubli, jätka samas vaimus!“

Kui protsent ≥ 100: väljasta: „Suurepärane, oled oma päevase eesmärgi täitnud!“
"""

#Veejoomise kalkulaator

# Küsi kasutajalt mitu klaasi vett ta on täna joonud
klaasid = int(input("Mitu klaasi vett oled täna joonud? "))
# Arvuta mitu milliliitrit vett see on (1 klaas = 250 ml)
ml = klaasid * 250
# Määra päevane soovitus (2000 ml)
paevane_norm = 2000
# Arvuta mitu protsenti päevanormist on täidetud
protsent = (ml / paevane_norm) * 100
# Näita kasutajale mitu protsenti päevanormist on täidetud
print("Oled joonud", round(protsent, 1), "% päevanormist.")
# Kui protsent < 50 → ütle et kasutaja peaks rohkem vett jooma
if protsent < 50:
    print("Joo rohkem vett, keha vajab seda!")
# Kui protsent < 100 → kiida kasutajat
elif protsent < 100:
    print("Tubli, jätka samas vaimus!")
# Kui protsent ≥ 100 → ütle et eesmärk on täidetud
else:
    print("Suurepärane, oled oma päevase eesmärgi täitnud!")