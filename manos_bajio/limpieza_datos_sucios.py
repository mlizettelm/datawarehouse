import pandas as pd

# ======================================
# 1. CARGA DE ARCHIVOS
# ======================================
def cargar_datos():
    usuarios = pd.read_csv("usuarios_realistas.csv")
    productos = pd.read_csv("productos_realistas.csv")
    paqueterias = pd.read_csv("paqueterias_realistas.csv")
    
    return usuarios, productos, paqueterias


# ======================================
# 2. EXPLORACIÓN DE DATOS
# ======================================
def explorar_dataframe(df, nombre="DataFrame"):
    print(f"\n===== EXPLORACIÓN: {nombre} =====")
    
    print("\n--- Primeros registros ---")
    print(df.head())
    
    print("\n--- Información general ---")
    print(df.info())
    
    print("\n--- Estadísticas ---")
    print(df.describe(include="all"))
    
    print("\n--- Valores nulos ---")
    print(df.isnull().sum())
    
    print("\n--- Duplicados ---")
    print(df.duplicated().sum())


# ======================================
# 3. FUNCIÓN PARA MODIFICAR REGISTROS
# ======================================
def modificar_registros(df, condicion, cambios):
    """
    df: DataFrame
    condicion: filtro lógico (ej. df["id_usuario"] == 10)
    cambios: diccionario con columnas a modificar
    
    Ejemplo:
    modificar_registros(df, df["id_usuario"] == 10, {"nombre": "Ana"})
    """
    
    filas_afectadas = df.loc[condicion].shape[0]
    
    if filas_afectadas == 0:
        print("⚠️ No se encontraron registros con esa condición")
        return df
    
    for columna, valor in cambios.items():
        if columna in df.columns:
            df.loc[condicion, columna] = valor
        else:
            print(f"⚠️ Columna {columna} no existe")
    
    print(f"✅ Registros modificados: {filas_afectadas}")
    
    return df


# ======================================
# 4. EJEMPLO DE USO
# ======================================
if __name__ == "__main__":
    
    usuarios, productos, paqueterias = cargar_datos()
    
    # -------- EXPLORAR --------
    explorar_dataframe(usuarios, "Usuarios")
    explorar_dataframe(productos, "Productos")
    explorar_dataframe(paqueterias, "Paqueterias")
    
    # -------- MODIFICACIONES EJEMPLO --------
    
    # 1. Cambiar nombre de un usuario específico
    usuarios = modificar_registros(
        usuarios,
        usuarios["id_usuario"] == 1,
        {"nombre": "Carlos", "apellido": "Ramírez"}
    )
    
    # 2. Cambiar múltiples productos con precio alto
    productos = modificar_registros(
        productos,
        productos["precio"] > 800,
        {"descripcion": "Producto premium artesanal"}
    )
    
    # 3. Cambiar nombre de una paquetería
    paqueterias = modificar_registros(
        paqueterias,
        paqueterias["id_paqueteria"] == 1,
        {"nombre": "DHL Express México"}
    )
    
    # -------- GUARDAR CAMBIOS --------
    usuarios.to_csv("usuarios_modificados.csv", index=False)
    productos.to_csv("productos_modificados.csv", index=False)
    paqueterias.to_csv("paqueterias_modificadas.csv", index=False)
    
    print("\n📁 Archivos modificados guardados correctamente")