import datetime

# 1. Preguntamos algo al usuario
texto = input("Escribe una nota para guardar en tu diario: ")

# 2. Obtenemos la fecha actual
fecha = datetime.datetime.now()

# 3. MANIPULACIÓN DE ARCHIVOS (Lo nuevo)
# "a" significa Append (agregar al final sin borrar lo anterior)
with open("diario.txt", "a") as archivo:
    archivo.write(f"[{fecha}] {texto}\n")

print("¡Nota guardada con éxito en diario.txt!")