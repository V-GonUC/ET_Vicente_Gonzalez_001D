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
    








def menu():
    print("""========== MENÚ PRINCIPAL ==========
1. Stock por plataforma
2. Búsqueda de juegos por rango de precio
3. Actualizar precio de juego
4. Agregar juego
5. Eliminar juego
6. Salir
=====================================""")
























def main():

    juegos ={
    'G001': ['Eclipse Runner', 'PC', 'accion', 'T', True, 'NovaStudio'],
    'G002': ['Puzzle Atlas', 'Switch', 'puzzle', 'E', False, 'BrightWorks'],
    'G003': ['Sky Legends', 'PS5', 'aventura', 'T', True, 'OrionGames'],
    'G004': ['Racing Pulse', 'PC', 'carreras', 'E', True, 'VelocityLab'],
    'G005': ['Mystic Farm', 'Switch', 'simulacion', 'E', False, 'GreenSeed'],
    'G006': ['Shadow Tactics', 'Xbox', 'estrategia', 'M', False, 'IronGate'],
    }

    inventario = {
    'G001': [9990, 7],
    'G002': [19990, 0],
    'G003': [42990, 3],
    'G004': [14990, 5],
    'G005': [17990, 9],
    'G006': [39990, 2],
    }



