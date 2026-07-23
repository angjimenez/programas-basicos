print("1. Artista")
print("2. Pelicula")
print("3. Serie")
print("4. Juego")
print("5. Libro")

opcion = int(input("Seleccione: "))

match opcion:
    case 1:
        print(" Artista: michael jackson - rey del pop.")
    case 2:
        print(" Pelicula: Rush - drama, boigrafia, deportes")
    case 3:
        print(" serie: Reacher - accion, thriller, crimen")
    case 4:
        print(" Videojuego - Forza motosport - simulador de carreras")
    case 5:
        print(" libro: el principito - atonie de saint-Expuréy.")
    case _:
        print("Opción no valída. ")