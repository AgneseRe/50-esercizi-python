# ESERCIZIO 9

temperatura = float(input("Temperatura (in °C): "))
vento = float(input("Velocità vento (in km/h): "))

print(f"Temperatura prevista: {temperatura} °C")
print(f"Velocità del vento prevista: {vento} km/h")

if temperatura >= 18 and temperatura <= 25 and vento <= 15:
    print("\nLe condizioni sono ideali. Let's go! 🥪")
else:
    print("\nMeglio rimandare...")