turistas = {
    '001': ['John Doe', 'Estados Unidos', '12-01-2024'],
    '002': ['Emily Smith', 'Estados Unidos', '23-03-2024'],
    '012': ['Julian Martinez', 'Argentina', '19-09-2023'],
    '014': ['Agustin Morales', 'Argentina', '28-03-2024'],
    '005': ['Carlos Garcia', 'Mexico', '10-05-2024'],
    '006': ['Maria Lopez', 'Mexico', '08-12-2023'],
    '007': ['Joao Silva', 'Brasil', '20-06-2024'],
    '003': ['Michael Brown', 'Estados Unidos', '05-07-2023'],
    '004': ['Jessica Davis', 'Estados Unidos', '15-11-2024'],
    '008': ['Ana Santos', 'Brasil', '03-10-2023'],
    '010': ['Martin Fernandez', 'Argentina', '13-02-2023'],
    '011': ['Sofia Gomez', 'Argentina', '07-04-2024']
}
compras = {
    '001': [20000,4],
    '002': [59990,1],
    '003': [0,0]
}

def mostrar_menu():
    print("MENU")
    print("1. Agregar turista")
    print("2. Modificar país turista")
    print("3. Eliminar turista")
    print("4. Turistas por pais")
    print("5. ")
    print("6. Salir")
def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese opción(1-6): "))
            if 1<=opcion<=6:
                return opcion
            print("Error: opción debe estar entre 1 y 6.")
        except:
            print("Error: debe ingresar un número entero.")

def validar_codigo(valor):
    if len(valor.strip())==0:
        return False
    return True
def validar_nombre(valor):
    if len(valor.strip())==0:
        return False
    return True
def validar_pais(valor):
    if len(valor.strip())==0:
        return False
    return True
def validar_fecha(valor):
    if len(valor.strip())==0:
        return False
    return True
def validar_total(valor):
    try:
        total = float(valor)
        if total>=0:
            return True
        return False
    except:
        return False
def validar_cantidad(valor):
    try:
        cantidad = int(valor)
        if cantidad>=0:
            return True
        return False
    except:
        return False

def agregar_turista(codigo,nombre,pais,fecha,total,cantidad,turistas,compras):
    if codigo in turistas:
        print("Turista ya existe.")
        return
    turistas[codigo] = [nombre,pais,fecha]
    compras[codigo] = [total,cantidad]
    print("Turista agregado exitosamente.")

def buscar_turista(codigo,diccionario):
    for k in diccionario:
        if k==codigo:
            return True
    return False

def eliminar_turista(codigo,turistas,compras):
    if buscar_turista(codigo,turistas):
        turistas.pop(codigo)
        compras.pop(codigo)
        return True
    return False

def modificar_turista(codigo,pais,turistas):
    if buscar_turista(codigo,turistas):
        for k,v in turistas.items():
            if k==codigo:
                v[1] = pais
                return True
    return False

def mostrar_turistas_pais(pais,turistas):
    contador = 0
    for v in turistas.values():
        if v[1]==pais:
            contador += 1
    if contador==0:
        print("No hay turistas de esa nacionalidad.")
    else:
        print(f"Cantidad de turistas de {pais} son {contador}")

while True:
    mostrar_menu()
    opcion = leer_opcion()
    if opcion==1:
        while True:
            codigo = input("Ingrese código: ")
            if validar_codigo(codigo):
                break
            print("Código incorrecto.")
        while True:
            nombre = input("Ingrese nombre: ")
            if validar_nombre(nombre):
                break
            print("Nombre incorrecto.")
        while True:
            pais = input("Ingrese país: ")
            if validar_pais(pais):
                break
            print("País incorrecto.")
        while True:
            fecha_ingreso = input("Ingrese fecha ingreso: ")
            if validar_fecha(fecha_ingreso):
                break
            print("Fecha ingreso incorrecta.")
        while True:
            total = input("Ingrese total: ")
            if validar_total(total):
                break
            print("Total incorrecto.")
        while True:
            cantidad = input("Ingrese cantidad: ")
            if validar_cantidad(cantidad):
                break
            print("Cantidad incorrecta.")
        agregar_turista(codigo,nombre,pais,fecha_ingreso,total,cantidad,turistas,compras)
    elif opcion==2:
        codigo = input("Ingrese código a buscar: ")
        nuevo_pais = input("Ingrese nuvo país: ")
        if modificar_turista(codigo,nuevo_pais,turistas):
            print("País del turista modificado.")
        else:
            print("Turista no existe.")
    elif opcion==3:
        codigo_eliminar = input("Ingrese código a eliminar: ")
        if eliminar_turista(codigo_eliminar,turistas,compras):
            print("Turista eliminado.")
        else:
            print("Turista no existe.")
    elif opcion==4:
        pais_buscar = input("Ingrese pais a buscar: ")
        mostrar_turistas_pais(pais_buscar,turistas)
    elif opcion==5:
        pass
    else:
        print("adios")
        break
