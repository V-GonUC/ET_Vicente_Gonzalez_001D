print("hola")

inventario = {
    'G001': [9990, 7],
    'G002': [19990, 0],
    'G003': [42990, 3],
    'G004': [14990, 5],
    'G005': [17990, 9],
    'G006': [39990, 2],
    }
    
for x in (inventario):
    print(x)(inventario)

def validar_titulo(nombre_titulo):
    if nombre_titulo.strip != "":
        return True
    else:
        return False
    
def validar_plataforma(nombre_plataforma):
    if nombre_plataforma.strip != "":
        return True
    else:
        return False

def validar_genero (nombre_genero):
    if nombre_genero.strip != "":
        return True
    else:
        return False

def validar_clasificacion (nombre_clasificacion):
    if nombre_clasificacion == "E" or "T" or "M":
        return True
    else:
        return False
    
def validar_multiplayer (multiplayer):
    if multiplayer.lower == "s" or "n":
        return True
    else:
        return False

def validar_editor (nombre_editor):
    if nombre_editor.strip != "":
        return True
    else:
        return False
    
def validar_precio (precio):
    if precio > 0:
        return True
    else: 
        return  False

def validar_stock(stock):
    if stock > 0:
        return True
    else: 
        return False
    


def leer_opcion(opcion):
    while True:
        try:
            opcion = int(input("Ingrese una opcion: "))
        except ValueError:
            print("Error: Ingrese solo números enteros.")
        if opcion >=1 or opcion >=6:
            return opcion
        else: 
            print("Debe seleccionar una opción válida")

def menu():
    print("""========== MENÚ PRINCIPAL ==========
1. Stock por plataforma
2. Búsqueda de juegos por rango de precio
3. Actualizar precio de juego
4. Agregar juego
5. Eliminar juego
6. Salir
=====================================""")

def stock_por_plataforma(juegos, inventario,nombre_plataforma):
    nombre_plataforma = input("Ingrese el nombre de una plataforma: ").lower
    for plataforma in range (len(juegos)):
        if plataforma (juegos)[1].lower == nombre_plataforma.lower:
            print(inventario)


def main():
    inventario = {
    'G001': [9990, 7],
    'G002': [19990, 0],
    'G003': [42990, 3],
    'G004': [14990, 5],
    'G005': [17990, 9],
    'G006': [39990, 2],
    }
    
    for x in range (len(inventario)):
        return x in (inventario)[1]


    juegos ={
    'G001': ['Eclipse Runner', 'PC', 'accion', 'T', True, 'NovaStudio'],
    'G002': ['Puzzle Atlas', 'Switch', 'puzzle', 'E', False, 'BrightWorks'],
    'G003': ['Sky Legends', 'PS5', 'aventura', 'T', True, 'OrionGames'],
    'G004': ['Racing Pulse', 'PC', 'carreras', 'E', True, 'VelocityLab'],
    'G005': ['Mystic Farm', 'Switch', 'simulacion', 'E', False, 'GreenSeed'],
    'G006': ['Shadow Tactics', 'Xbox', 'estrategia', 'M', False, 'IronGate'],
    }

    


main()
 
