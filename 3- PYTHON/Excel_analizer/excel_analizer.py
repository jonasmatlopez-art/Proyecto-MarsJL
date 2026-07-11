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
print(df[["Funcionarios"]].head(10))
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
        print("🏢 Sucursal:", funcionario)

    else:
        print("👤 Funcionario:", funcionario)
