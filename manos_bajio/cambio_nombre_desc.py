import pandas as pd
import random

# ======================================
# 1. CARGA DE ARCHIVOS
# ======================================
def cargar_datos():
    usuarios = pd.read_csv("usuarios_realistas.csv")
    productos = pd.read_csv("productos_realistas.csv")
    paqueterias = pd.read_csv("paqueterias_realistas.csv")
    
    return usuarios, productos, paqueterias


# ======================================
# 2. CATÁLOGOS (EDITABLES)
# ======================================

# ---- Usuarios ----
nombres = ["Ana", "María", "Luisa", "Carmen", "Sofía", "Fernanda", "Valeria"]
apellidos = ["López", "García", "Martínez", "Hernández", "Ramírez"]

# ---- Productos ----
nombres_producto = [
    "Bolsa artesanal bordada",
    "Jarrón de cerámica",
    "Vela aromática",
    "Muñeco tejido",
    "Decoración para hogar"
]

descripciones_producto = [
    "Elaborado a mano por artesanas del Bajío",
    "Producto único con materiales naturales",
    "Diseño tradicional mexicano",
    "Alta calidad y durabilidad",
    "Ideal para regalo o decoración"
]

# ---- Paqueterías ----
nombres_paqueteria = [
    "DHL Express",
    "FedEx México",
    "Estafeta",
    "Paquetexpress",
    "Redpack"
]


# ======================================
# 3. MODIFICACIÓN INTELIGENTE POR COLUMNAS
# ======================================
def modificar_texto(df, columnas_objetivo, catalogo):
    """
    Reemplaza valores en columnas específicas usando un catálogo
    
    columnas_objetivo: lista de columnas a modificar
    catalogo: lista de valores posibles
    """
    
    for col in columnas_objetivo:
        if col in df.columns:
            df[col] = df[col].apply(lambda x: random.choice(catalogo))
        else:
            print(f"⚠️ Columna {col} no encontrada")
    
    return df


# ======================================
# 4. MODIFICACIÓN CON CONDICIÓN
# ======================================
def modificar_texto_condicional(df, condicion, cambios):
    """
    Permite modificar SOLO campos de texto bajo condición
    
    cambios = {
        "nombre": lista_valores,
        "descripcion": lista_valores
    }
    """
    
    for col, valores in cambios.items():
        if col in df.columns:
            df.loc[condicion, col] = df.loc[condicion, col].apply(
                lambda x: random.choice(valores)
            )
        else:
            print(f"⚠️ Columna {col} no existe")
    
    return df


# ======================================
# 5. EJECUCIÓN
# ======================================
if __name__ == "__main__":
    
    usuarios, productos, paqueterias = cargar_datos()
    
    # ==========================
    # MODIFICACIÓN MASIVA
    # ==========================
    
    usuarios = modificar_texto(usuarios, ["nombre"], nombres)
    usuarios = modificar_texto(usuarios, ["apellido"], apellidos)
    
    productos = modificar_texto(productos, ["nombre"], nombres_producto)
    productos = modificar_texto(productos, ["descripcion"], descripciones_producto)
    
    paqueterias = modificar_texto(paqueterias, ["nombre"], nombres_paqueteria)
    
    
    # ==========================
    # MODIFICACIÓN CONDICIONAL
    # ==========================
    
    # Ejemplo 1: Productos caros → descripción premium
    productos = modificar_texto_condicional(
        productos,
        productos["precio"] > 800,
        {
            "descripcion": [
                "Producto premium de edición limitada",
                "Artesanía exclusiva de alta gama",
                "Diseño único con acabados de lujo"
            ]
        }
    )
    
    # Ejemplo 2: Usuarios específicos → nombres personalizados
    usuarios = modificar_texto_condicional(
        usuarios,
        usuarios["id_usuario"] <= 10,
        {
            "nombre": ["Carlos", "Luis", "Andrea"],
            "apellido": ["Gómez", "Pérez"]
        }
    )
    
    
    # ==========================
    # GUARDAR RESULTADOS
    # ==========================
    
    usuarios.to_csv("usuarios_texto_modificado.csv", index=False)
    productos.to_csv("productos_texto_modificado.csv", index=False)
    paqueterias.to_csv("paqueterias_texto_modificado.csv", index=False)
    
    print("✅ Archivos con texto modificado generados")