from base_datos_agenda import crear_tabla
from funciones_agenda import agregar_contacto,buscar_contacto,eliminar_contacto,ver_contactos

crear_tabla()

def menu():
    while True:
        try:
         print("---MENU---")
         print("1. Agregar contacto")
         print("2. Buscar contacto")
         print("3. Eliminar contacto")
         print("4. Ver contactos")
         print("5. Salir")
         opcion = input("Ingrese una opcion del (1-5):")
         
         if opcion== "1":
             nombre = input("Nombre:")
             telefono= int(input("Telefono:"))
             agregar_contacto(nombre,telefono)
             
         elif opcion == "2":
             nombre = input("Nombre a buscar:")
             buscar_contacto(nombre)
             
         elif opcion == "3":
             id = int(input("Id a eliminar:"))
             eliminar_contacto(id)
             
         elif opcion == "4":
             ver_contactos()
         
         elif opcion == "5":
             print("Saliendo del sistema")
             break
         
         else:
             print("Opcion invalida")
             continue
        except ValueError:
            print("Entrada no valida")
            
            
menu()