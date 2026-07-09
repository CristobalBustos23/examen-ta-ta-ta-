"""
PLANTILLA DE ESTUDIO - Sistema de gestión de empleados
Basado en Forma D del examen FPY1101

ESTRUCTURA GENERAL (memoriza este esqueleto, se repite en las 3 formas):
1. mostrar_menu()      -> imprime opciones, no recibe ni retorna nada
2. leer_opcion()        -> lee y valida la opción del menú, retorna int
3. validar_X(dato)      -> una función por campo, SOLO retorna True/False
4. agregar_X(lista)     -> pide datos, valida, muestra errores, agrega dict a la lista
5. buscar_X(lista, dato)-> recorre y retorna posición o -1
6. eliminar_X(lista)    -> usa buscar_X, decide con el valor retornado
7. actualizar_estado(lista) -> recorre TODA la lista y aplica la regla booleana
8. mostrar_X(lista)     -> llama a actualizar_estado, luego imprime con formato
9. main()               -> while True con el menú, corta con opción 6
"""


# ---------- MENÚ ----------

def mostrar_menu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Agregar empleado")
    print("2. Buscar empleado")
    print("3. Eliminar empleado")
    print("4. Actualizar estado")
    print("5. Mostrar empleados")
    print("6. Salir")
    print("=====================================")


def leer_opcion():
    while True:
        try:
            opcion = int(input("Seleccione una opción: "))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Opción fuera de rango. Ingrese un número entre 1 y 6.")
        except ValueError:
            print("Entrada inválida. Debe ingresar un número entero.")


# ---------- VALIDACIONES (responsabilidad única, solo True/False) ----------

def validar_nombre(nombre):
    return nombre.strip() != ""


def validar_edad(edad):
    return edad > 0


def validar_salario(salario):
    return salario > 0


# ---------- AGREGAR ----------

def agregar_empleado(lista):
    nombre = input("Ingrese nombre: ")
    if not validar_nombre(nombre):
        print("Error: el nombre no puede estar vacío ni contener solo espacios.")
        return

    try:
        edad = int(input("Ingrese edad: "))
    except ValueError:
        print("Error: la edad debe ser un número entero.")
        return
    if not validar_edad(edad):
        print("Error: la edad debe ser mayor que cero.")
        return

    try:
        salario = float(input("Ingrese salario: "))
    except ValueError:
        print("Error: el salario debe ser un número decimal.")
        return
    if not validar_salario(salario):
        print("Error: el salario debe ser mayor que cero.")
        return

    empleado = {"nombre": nombre, "edad": edad, "salario": salario, "activo": False}
    lista.append(empleado)
    print("Empleado agregado correctamente.")


# ---------- BUSCAR ----------

def buscar_empleado(lista, nombre):
    for i in range(len(lista)):
        if lista[i]["nombre"] == nombre:
            return i
    return -1


def mostrar_datos_empleado(empleado):
    print(f"Nombre: {empleado['nombre']}")
    print(f"Edad: {empleado['edad']}")
    print(f"Salario: {empleado['salario']}")
    print(f"Estado: {'ACTIVO' if empleado['activo'] else 'INACTIVO'}")


def opcion_buscar(lista):
    nombre = input("Ingrese nombre a buscar: ")
    posicion = buscar_empleado(lista, nombre)
    if posicion != -1:
        print(f"Empleado encontrado en la posición {posicion}.")
        mostrar_datos_empleado(lista[posicion])
    else:
        print(f"El empleado '{nombre}' no se encuentra registrado.")


# ---------- ELIMINAR (reutiliza buscar_empleado) ----------

def eliminar_empleado(lista):
    nombre = input("Ingrese nombre a eliminar: ")
    posicion = buscar_empleado(lista, nombre)
    if posicion != -1:
        lista.pop(posicion)
        print("Empleado eliminado correctamente.")
    else:
        print(f"El empleado '{nombre}' no se encuentra registrado.")


# ---------- ACTUALIZAR ESTADO (recorre toda la lista) ----------

def actualizar_estado(lista):
    for empleado in lista:
        if empleado["edad"] >= 18:
            empleado["activo"] = True
        else:
            empleado["activo"] = False


# ---------- MOSTRAR ----------

def mostrar_empleados(lista):
    actualizar_estado(lista)  # primero actualiza, según enunciado
    print("=== LISTA DE EMPLEADOS ===")
    for empleado in lista:
        mostrar_datos_empleado(empleado)
        print("*" * 44)


# ---------- PROGRAMA PRINCIPAL ----------

def main():
    empleados = []  # la lista vive aquí, se pasa como parámetro a todo

    while True:
        mostrar_menu()
        opcion = leer_opcion()

        if opcion == 1:
            agregar_empleado(empleados)
        elif opcion == 2:
            opcion_buscar(empleados)
        elif opcion == 3:
            eliminar_empleado(empleados)
        elif opcion == 4:
            actualizar_estado(empleados)
            print("Estado actualizado correctamente.")
        elif opcion == 5:
            mostrar_empleados(empleados)
        elif opcion == 6:
            print("Gracias por usar el sistema. Vuelva Pronto")
            break


if __name__ == "__main__":
    main()