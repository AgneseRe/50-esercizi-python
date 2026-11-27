# ESERCIZIO 20

frutti = []

scelta = input("Inserisci il nome di un frutto ('fine' per terminare): ").strip().lower()

while scelta != "fine":
    frutti.append(scelta)   # NON è fine (si presuppone un frutto)
    scelta = input("Inserisci un altro frutto ('fine' per terminare): ").strip().lower()

frutti.sort()   # reverse=True per ordine decrescente

print(f"Lista dei frutti in ordine alfabetico:\n{frutti}")