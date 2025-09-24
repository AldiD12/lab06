cmimi_njesi = float(input("Vendos çmimin për njësi: "))
sasia = int(input("Vendos sasinë (numër i plotë >= 0): "))
karte_studenti_input = input("Keni kartë studenti? (po/jo): ")

karte_studenti = karte_studenti_input.lower().strip() == 'po'

nenshum = cmimi_njesi * sasia
zbritje = 0

if karte_studenti:
    zbritje = 0.10 * nenshum

totali = nenshum - zbritje

print("\n--- Fatura ---")
print(f"Nën-totali: {round(nenshum, 2)} ALL")
print(f"Zbritja (10%): {round(zbritje, 2)} ALL")
print(f"Totali: {round(totali, 2)} ALL")
print("--------------")