temperatura = float(input("Ingrese la Temepratura:" ))

print("1. Celsius a Fahrenheit")
print("2. Celcius a Kelvin")

opcion = int(input("Seleccione una opcion "))

match opcion: 
    case 1:
        resultado = (temperatura * 9 / 5) + 32
        print("temperatura convertida:", resultado, "°F")
    case 2:
        resultado = temperatura + 273.15
        print("temperatura convertida", resultado, "K")
    case _: 
        print("Opcion no valida.")        