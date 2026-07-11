# PYTHON 
print("=== Excel Inspector ===")
nombre = input("Ingrese su nombre: ")
cantidad_archivos = int(
    input("¿Cuantos archivos desea analizar?")
)
tiempo_total = cantidad_archivos * 5
horas_estimadas = tiempo_total / 60
if cantidad_archivos > 50:
    print("\n Atencion: carga de trabajo muy alta")
elif cantidad_archivos > 100:
    print("\n Atencion: carga de trabajo critica")
else :
    print("\n Atencion: carga de trabajo normal")
print("\nResumen:")
print("usuario:", nombre)
print("Archivos a analizar:", cantidad_archivos)
print("Tiempo estimado (minutos):", tiempo_total)
print("Tiempo estimado (horas):", horas_estimadas)