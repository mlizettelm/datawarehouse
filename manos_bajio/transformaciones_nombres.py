import pandas as pd
import random

# ==============================
# 1. CARGAR ARCHIVOS
# ==============================
usuarios = pd.read_csv("usuarios.csv")
productos = pd.read_csv("productos.csv")
paqueterias = pd.read_csv("paqueterias.csv")

# ==============================
# 2. ARREGLOS PERSONALIZABLES
# ==============================

# ---- Usuarios ----
nombres = ["Ana", "María", "Luisa", "Carmen", "Sofía", "Fernanda", "Valeria", "Lucía",
           "Isabella", "Camila", "Valentina", "Renata", "Ximena", "Victoria",
           "Gabriela", "Daniela", "Mariana", "Paola", "Andrea", "Carolina",
           "Samantha", "Natalia", "Diana", "Jessica", "Mónica", "Claudia",
           "Verónica", "Lorena", "Adriana", "Fabiola", "Vanessa", "Yolanda", "Alicia", "Rosa", "Gloria",
           "Marta", "Elena", "Sonia", "Beatriz", "Cecilia", "Inés", "Susana", "Rocío", "Maribel",
           "Luz", "Graciela", "Mercedes", "Nuria", "Pilar", "Silvia", "Teresa", "Amalia", "Celia",
           "Margarita", "Ruth", "Clara", "Juana", "Ángela", "Estela", "Lidia", "Noemí", "Olga",
           "Ariadna", "Miriam", "Carla", "Sonia", "Yessica", "Fátima", "Lourdes", "Marina",
           "Cecilia", "Mónica", "Claudia", "Verónica", "Lorena", "Adriana", "Fabiola", "Vanessa",
           "Yolanda", "Alicia", "Rosa", "Gloria", "Marta", "Elena", "Sonia", "Beatriz", "Cecilia",
           "Inés", "Susana", "Rocío", "Maribel", "Luz", "Graciela", "Mercedes", "Nuria", "Pilar",
           "Silvia", "Teresa", "Amalia", "Celia", "Margarita", "Ruth", "Clara", "Juana", "Ángela",
           "Estela", "Lidia", "Noemí", "Olga", "Ariadna", "Miriam", "Carla", "Sonia", "Yessica",
           "Fátima", "Lourdes", "Marina", "Cecilia", "Mónica", "Claudia", "Verónica", "Lorena",
           "Fernando", "Jorge", "Ricardo", "Sergio", "Eduardo", "Andrés", "Pablo", "Diego", "Manuel",
           "Alberto", "Enrique", "Óscar", "Raúl", "Héctor", "Víctor", "Gustavo", "Mario", "Santiago",
           "Ángel", "Felipe", "Antonio", "Luis", "Roberto", "David", "Miguel", "Carlos", "Javier",
           "Álvaro", "Santiago", "Adrián", "Óscar", "Enrique", "Héctor", "Víctor", "Gustavo",
           "Mario", "Santiago", "Ángel", "Felipe", "Antonio", "Luis", "Roberto", "David", "Miguel",
           "Carlos", "Javier", "Álvaro", "Santiago", "Adrián", "Óscar", "Enrique", "Héctor",
           "Víctor", "Gustavo", "Mario", "Santiago", "Ángel", "Felipe", "Antonio", "Luis",
           "Roberto", "David", "Miguel", "Carlos", "Javier", "Álvaro", "Santiago", "Adrián",
           "Óscar", "Enrique", "Héctor", "Víctor", "Gustavo", "Mario", "Santiago", "Ángel",
           "Felipe", "Antonio", "Luis", "Roberto", "David", "Miguel", "Carlos", "Javier",
           "Álvaro", "Santiago", "Adrián", "Óscar", "Enrique", "Héctor", "Víctor", "Gustavo", "Mario",
           "Santiago", "Ángel", "Felipe", "Antonio", "Luis", "Roberto", "David", "Miguel"
           ]
apellidos = ["López", "García", "Martínez", "Hernández", "Ramírez", "Torres"]

# ---- Productos ----
productos_nombres = [
    "Bolsa artesanal bordada",
    "Jarrón de cerámica pintado a mano",
    "Vela aromática de lavanda",
    "Muñeco amigurumi",
    "Arreglo floral natural",
    "Kit de jabones artesanales",
    "Cuadro decorativo",
    "Globos para fiesta infantil"
]

descripciones = [
    "Hecho a mano con técnicas tradicionales",
    "Producto artesanal de alta calidad",
    "Ideal para decoración del hogar",
    "Elaborado por artesanas locales",
    "Materiales naturales y sostenibles"
]

# ---- Paqueterías ----
paqueterias_nombres = [
    "DHL MATRIZ",
    "FedEx MATRIZ",
    "Estafeta MATRIZ",
    "Redpack MATRIZ",
    "Paquetexpress MATRIZ",
    "99 Minutos MATRIZ",
    "UPS MATRIZ",
    "Correos de México MATRIZ",
     "DHL CAMPESTRE",
    "FedEx ALTACIA",
    "Estafeta MORAL",
    "Redpack INSURGENTES",
    "Paquetexpress CENTRO",
    "99 Minutos SUR",
    "UPS AEROPUERTO",
    "Correos de México ARBIDE",
    "RAPIENTREGA MATRIZ",
    "DON DELIVERY MATRIZ",
    "AGUILA EXPRESS MATRIZ",
    "ENTREGA FACIL MATRIZ",
    "ENTREGAMOS MATRIZ",
    "ENVIAMOS MATRIZ",
    "PAQUETE EXPRESS MATRIZ",
    "PAQUETERIA DEL BAJIO MATRIZ",
    "PAQUERIA FIN DEL MUNDO"
]

# ==============================
# 3. FUNCIONES DE REEMPLAZO
# ==============================

# Usuarios
def reemplazar_usuarios(df):
    df["nombre"] = df["nombre"].apply(lambda x: random.choice(nombres))
    df["apellido"] = df["apellido"].apply(lambda x: random.choice(apellidos))
    return df

# Productos
def reemplazar_productos(df):
    df["nombre"] = df["nombre"].apply(lambda x: random.choice(productos_nombres))
    df["descripcion"] = df["descripcion"].apply(lambda x: random.choice(descripciones))
    return df

# Paqueterías
def reemplazar_paqueterias(df):
    df["nombre"] = df["nombre"].apply(lambda x: random.choice(paqueterias_nombres))
    return df

# ==============================
# 4. APLICAR CAMBIOS
# ==============================

usuarios = reemplazar_usuarios(usuarios)
productos = reemplazar_productos(productos)
paqueterias = reemplazar_paqueterias(paqueterias)

# ==============================
# 5. GUARDAR RESULTADOS
# ==============================

usuarios.to_csv("usuarios_realistas.csv", index=False)
productos.to_csv("productos_realistas.csv", index=False)
paqueterias.to_csv("paqueterias_realistas.csv", index=False)

print("Archivos generados correctamente")