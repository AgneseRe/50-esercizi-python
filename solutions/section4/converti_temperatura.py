# ESERCIZIO 30

def converti_temperatura(celsius: float, unit: str) -> float:

    if celsius < -273.15:
        raise ValueError("Inferiore allo zero assoluto.")
    
    if unit == "F":
        return (celsius * 9/5) + 32
    elif unit == "K":
        return celsius + 273.15
    else:
        raise ValueError("Unità non valida. Inserire 'F' o 'K'")
    

temperatura = float(input("Temperatura in °C: ").strip())
unita = input("Fahrenheit (F) o Kelvin (K)? ").strip().upper()

risultato = converti_temperatura(temperatura, unita)
print(f"{temperatura} °C -> {risultato:.2f} {unita}")