from base_datos_agenda import conectar

def agregar_contacto(nombre,telefono):
    conexion =conectar()
    cursor = conexion.cursor()
    
    cursor.execute(
        "INSERT INTO agenda (nombre,telefono) VALUES (?,?)",
        (nombre,telefono)
    )
    print("Usuario agregado con exito")
    conexion.commit()
    conexion.close()
    
def ver_contactos():
    conexion = conectar()
    cursor = conexion.cursor()
    
    cursor.execute("SELECT * FROM agenda")
    datos = cursor.fetchall()
    if not datos :
        print("No hay usuarios")
        return
    for u in datos :
        print(f"Id:{u[0]} | Nombre: {u[1]} | Telefono: {u[2]}")
            
    conexion.close()
    
def buscar_contacto(nombre):
    conexion = conectar()
    cursor = conexion.cursor()
    
    cursor.execute("SELECT * FROM agenda WHERE nombre LIKE ?", (f"%{nombre}%",))
    resultado = cursor.fetchone()
    conexion.close()
    
    if resultado:
        print(f"Id:{resultado[0]} | Nombre:{resultado[1]} | Teléfono:{resultado[2]}")
    else:
        print("No se encontró el usuario")

    
 


def eliminar_contacto(id):
    conexion = conectar()
    cursor = conexion.cursor()
    
    cursor.execute(
        "DELETE FROM agenda WHERE id = (?)",
        (id,)
        
    )
    if cursor.rowcount == 0:
        print("No se ha encontrado al usuario")
        
    else:
        print(f"Usuario {id} eliminado correctamente")
        
    conexion.commit()
    conexion.close()
    
     