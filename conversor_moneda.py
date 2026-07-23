pesos = float(input("Ingrese la cantidad de pesos mexicanos: "))

print("1. Dolares")
print("2. Euros")

opcion = int(input( "Seleccione una opcion: "))

match opcion:
    case 1:
        resultado = pesos / 18 
        print("Cantidad convertida:", resultado, "USD")
        
    case 2:
        resultado = pesos / 20 
        print("Cantidad convertida:", resultado, "EUR")
        
    case _:
        print("Opcion no valida.")        