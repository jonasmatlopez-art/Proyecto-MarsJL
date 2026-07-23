import pandas as pd
# LEER ARCHIVO EXCEL
print("=== Excel analizer ===")

archivo = "datos/prueba_metas y logrados del mes al 2906_python.xlsx"

df = pd.read_excel(archivo, skiprows=4)
# PREPARAR ENCABEZADOS
df.columns = df.iloc[0]
df = df[1:]
df = df.reset_index(drop=True)
# LIMPIEZA DE DATOS
df = df.dropna(subset=["Funcionarios"])

df = df[~df["Funcionarios"].str.startswith("Total", na=False)]
df = df.reset_index(drop=True)
df["Sucursal"] = ""

# MOSTRAR RESULTADOS SIEMPRE QUE HAYA PRINT SIGNIFICA QUE ESTAN MOSTRANDO RESULTADOS ASI QUE ATTENTIMÑÑ
print("\nVista previa de datos:")
print("\nColumnas reales:")
print(df.columns)

print(df.head())
print(df.iloc[:10])

print("\nExcel cargado correctamente")
print("Filas:", df.shape[0])
print("Columnas:", df.shape[1])

print("\nColumnas del archivo:")
print(df.columns)

print("\nPrimeras 10 filas:")
print(df[["Sucursal", "Funcionarios"]].head(10))
print("\n=== RECORRIDO DE FUNCIONARIOS ===")

for funcionario in df["Funcionarios"].head(10):
    print(funcionario)

print("\n=== DETECTANDO SUCURSALES ===")

for funcionario in df["Funcionarios"]:

    if (
    funcionario == "CASA MATRIZ"
    or funcionario.startswith("SUCURSAL")
    or funcionario.startswith("CENTRO")
    ):
        sucursal_actual = funcionario
        print("🏢 Nueva sucursal:", sucursal_actual)

    else:
        print("👤 Funcionario:", funcionario)
print("\n=== PRUEBA ITERROWS ===")

for indice, fila in df.head(5).iterrows():

    print("Fila:", indice)
    print("Funcionario:", fila["Funcionarios"])
    print("----------------")

print("\n=== ESCRIBIENDO SUCURSAL ===")

sucursal_actual = ""

for indice, fila in df.iterrows():

    funcionario = fila["Funcionarios"]

    if (
        funcionario == "CASA MATRIZ"
        or funcionario.startswith("SUCURSAL")
        or funcionario.startswith("CENTRO")
    ):
        sucursal_actual = funcionario

    else:
        df.at[indice, "Sucursal"] = sucursal_actual

# Eliminar filas de sucursales

df = df[
    ~df["Funcionarios"].str.startswith(
        ("CASA MATRIZ", "SUCURSAL", "CENTRO"),
        na=False
    )
]

df = df.reset_index(drop=True)

#ELIMINAR FILA DE "FUNCIONARIOS"

df = df[df["Funcionarios"] != "Funcionarios"]

df = df.reset_index(drop=True)

print("\n=== RESULTADO FINAL ===")
print(df[["Sucursal", "Funcionarios"]].head(15))

print("\n=== FILAS DE SUCURSALES ===")

for indice, fila in df.iterrows():

    funcionario = fila["Funcionarios"]

    if (
        funcionario == "CASA MATRIZ"
        or funcionario.startswith("SUCURSAL")
        or funcionario.startswith("CENTRO")
    ):
        print(indice, "-", funcionario)

df.to_excel("reporte_limpio metas y logrados.xlsx", index=False)

print("\nArchivo generado correctamente.")