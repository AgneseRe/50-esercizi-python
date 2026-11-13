# ESERCIZIO 24

cliente1 = {"Barcellona", "Parigi", "Madrid", "Berlino"}
cliente2 = {"Amsterdam", "Madrid", "Barcellona", "Praga"}

citta_entrambi = cliente1 & cliente2    
# citta_entrambi = cliente1.intersection(cliente2)

citta_solo_1 = cliente1 - cliente2      
# citta_solo_1 = cliente1.difference(cliente2)

citta_solo_2 = cliente2 - cliente1      
# citta_solo_2 = cliente2.difference(cliente1)

print(f"Città visitate da entrambi i clienti:\n{citta_entrambi}")
print(f"\nCittà visitate dal solo cliente1:\n{citta_solo_1}")
print(f"\nCittà visitate dal solo cliente2:\n{citta_solo_2}")