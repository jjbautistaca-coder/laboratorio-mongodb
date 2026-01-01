import pymongo
from pymongo import MongoClient
from bson.objectid import ObjectId
import random

# --- CONFIGURACIÓN ---
# ¡OJO! PEGA AQUÍ TU CADENA DE CONEXIÓN (Reemplaza <password> por tu clave real)
URI = "mongodb+srv://jhostin:LfF4cYfLC4UOcE4E@tiendas.8r1jyh1.mongodb.net/Tienda?retryWrites=true&w=majority"

def conectar_bd():
    """Conecta a Atlas y retorna la base de datos 'Tienda'."""
    try:
        client = MongoClient(URI)
        db = client['Tienda'] # [cite: 16] Nombre de la BD según el lab
        return db
    except Exception as e:
        print(f"Error de conexión: {e}")
        return None

# --- FUNCIONES CRUD [cite: 27] ---

def crear_documento(coleccion, datos):
    """C (Create): Inserta un documento nuevo."""
    try:
        resultado = coleccion.insert_one(datos)
        print(f"Documento creado con ID: {resultado.inserted_id}")
        return resultado.inserted_id
    except Exception as e:
        print(f"Error al crear: {e}")

def leer_documentos(coleccion, filtro={}):
    """R (Read): Lee documentos que coincidan con el filtro."""
    try:
        documentos = list(coleccion.find(filtro))
        for doc in documentos:
            print(doc)
        return documentos
    except Exception as e:
        print(f"Error al leer: {e}")

def actualizar_documento(coleccion, filtro, nuevos_datos):
    """U (Update): Actualiza un documento."""
    try:
        # $set se usa para modificar solo los campos indicados
        resultado = coleccion.update_one(filtro, {"$set": nuevos_datos})
        print(f"Documentos modificados: {resultado.modified_count}")
    except Exception as e:
        print(f"Error al actualizar: {e}")

def eliminar_documento(coleccion, filtro):
    """D (Delete): Elimina un documento."""
    try:
        resultado = coleccion.delete_one(filtro)
        print(f"Documentos eliminados: {resultado.deleted_count}")
    except Exception as e:
        print(f"Error al eliminar: {e}")

# --- POBLAR LA BASE DE DATOS (Parte del Lab) ---
# El lab pide 4 colecciones con 10 documentos cada una [cite: 17, 18]

def poblar_datos_iniciales(db):
    print("--- Generando datos iniciales... ---")
    
    # 1. Colección Empleados
    col_empleados = db['empleados']
    if col_empleados.count_documents({}) == 0:
        lista_empleados = []
        for i in range(10):
            lista_empleados.append({
                "nombre": f"Empleado {i+1}",
                "puesto": "Vendedor",
                "salario": random.randint(1000, 3000)
            })
        col_empleados.insert_many(lista_empleados)
        print("10 Empleados insertados.")

    # 2. Colección Productos
    col_productos = db['productos']
    if col_productos.count_documents({}) == 0:
        lista_productos = []
        for i in range(10):
            lista_productos.append({
                "nombre": f"Vinilo Vol. {i+1}",
                "artista": f"Artista {i+1}",
                "precio": random.randint(20, 100),
                "stock": random.randint(1, 50)
            })
        col_productos.insert_many(lista_productos)
        print("10 Productos insertados.")

    # 3. Colección Clientes
    col_clientes = db['clientes']
    if col_clientes.count_documents({}) == 0:
        lista_clientes = []
        for i in range(10):
            lista_clientes.append({
                "nombre": f"Cliente {i+1}",
                "email": f"cliente{i+1}@email.com",
                "vip": random.choice([True, False])
            })
        col_clientes.insert_many(lista_clientes)
        print("10 Clientes insertados.")

    # 4. Colección Ventas
    col_ventas = db['ventas']
    if col_ventas.count_documents({}) == 0:
        lista_ventas = []
        for i in range(10):
            lista_ventas.append({
                "id_producto": i+1,
                "cantidad": random.randint(1, 3),
                "total": random.randint(50, 200)
            })
        col_ventas.insert_many(lista_ventas)
        print("10 Ventas insertadas.")

# --- BLOQUE PRINCIPAL PARA PROBAR ---
if __name__ == "__main__":
    db = conectar_bd()
    
    if db is not None:
        # 1. Llenar datos si está vacío
        poblar_datos_iniciales(db)
        
        # 2. Probar CRUD con la colección 'productos'
        col = db['productos']
        
        print("\n--- PRUEBA DE CRUD ---")
        # Crear
        print("Creando producto de prueba...")
        id_nuevo = crear_documento(col, {"nombre": "Disco Prueba", "precio": 999, "stock": 10})
        
        # Leer
        print("\nBuscando el producto creado:")
        leer_documentos(col, {"_id": id_nuevo})
        
        # Actualizar
        print("\nActualizando precio...")
        actualizar_documento(col, {"_id": id_nuevo}, {"precio": 500})
        
        # Eliminar
        print("\nEliminando producto...")
        eliminar_documento(col, {"_id": id_nuevo})
        
        print("\n¡Pruebas finalizadas con éxito!")