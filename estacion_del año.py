mes = int(input("Ingrese el numero del mes (1-12): "))

match mes:
    case 12 | 1 | 2:
        estacion = "Invierno"
    case 3| 4 | 5:
        estacion = "Pirmavera"
    case 6| 7 | 8: 
        estacion = "verano"
    case 9 | 10 | 11:
        estacion = "Otoño"
    case _:
        estacion = "Mes invalido"
       
print("La estacion es:", estacion)         
                   