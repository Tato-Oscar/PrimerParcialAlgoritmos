
from super_heroes_data import superheroes

def buscar_heroe_recursivo(lista, busqueda, indice=0):
    
    if indice >= len(lista):
        return None
    
    heroe_actual = lista[indice]
    busqueda_limpia = busqueda.lower()
    
    
    if (heroe_actual['name'].lower() == busqueda_limpia or 
        heroe_actual['alias'].lower() == busqueda_limpia or
        heroe_actual['real_name'].lower() == busqueda_limpia):
        return heroe_actual
    return buscar_heroe_recursivo(lista, busqueda, indice + 1)

def listar_superheroes_recursivo(lista, indice=0):
    if indice >= len(lista):
        return
    personaje = lista[indice]
    
    
    if not personaje['is_villain']:
        print(f"- {personaje['name']} (Real: {personaje['real_name']})")
    listar_superheroes_recursivo(lista, indice + 1)

print("Ejercicio 1 - Punto 1")
personaje_buscado = "Captain America" 

resultado = buscar_heroe_recursivo(superheroes, personaje_buscado)

if resultado:
    print(f"encontrado: {resultado['name']}")
    print(f"alias: {resultado['alias']}") 
    print(f"nombre real: {resultado['real_name']}")
    print(f"fecha de aparición: {resultado['first_appearance']}")
else:
    print(f"personaje '{personaje_buscado}' no encontrado.\n")


