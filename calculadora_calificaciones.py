parciales = float(input("Ingrese calificacion de parciales: "))
proyecto = float(input("Ingrese calificacion del proyecto: "))
examen = float(input("Ingrese calificacion del examen final: "))

final = (parciales * 0.40) + (proyecto * 0.30) + (examen * 0.30)

print("Calificacion final:", final)
