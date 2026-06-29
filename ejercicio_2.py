from super_heroes_data import superheroes
from estructura import Cola
from lista import List

class SuperHeroe:
    def __init__(self, data):
        self.name = data.get('name', '')
        self.alias = data.get('alias', '')
        self.real_name = data.get('real_name', '') if data.get('real_name') else 'Desconocido'
        self.bio = data.get('short_bio', '')
        self.first_appearance = data.get('first_appearance', 0)
        self.is_villain = data.get('is_villain', False)

    def __str__(self):
        tipo = "Villano" if self.is_villain else "Héroe"
        return f"- {self.name} (Real: {self.real_name}) | Año: {self.first_appearance} [{tipo}]"

def by_name(item):
    return item.name

def by_real_name(item):
    return item.real_name

def by_appearance(item):
    return item.first_appearance

lista_personajes = List()
lista_personajes.add_criterion('name', by_name)
lista_personajes.add_criterion('real_name', by_real_name)


lista_heroes = List()
lista_heroes.add_criterion('name', by_name)
lista_heroes.add_criterion('first_appearance', by_appearance)

lista_villanos = List()

for data in superheroes:
    obj = SuperHeroe(data)
    lista_personajes.append(obj)
    if obj.is_villain:
        lista_villanos.append(obj)
    else:
        lista_heroes.append(obj)

print("Ejercicio 2")

# 1 Listado ordenado de manera ascendente por nombre de los personajes.
print("\n 1 Listado ordenado de manera ascendente por nombre de los personajes. ")
lista_personajes.sort_by_criterion('name')
lista_personajes.show()

# 2 Determinar en que posicion esta The Thing y Rocket Raccoon.
print("\n 2 Determinar en que posicion esta The Thing y Rocket Raccoon. ")

pos_thing = lista_personajes.search("The Thing", "name")
pos_rocket = lista_personajes.search("Rocket Raccoon", "name")
print(f"The Thing está en el índice: {pos_thing}")
print(f"Rocket Raccoon está en el índice: {pos_rocket}")

# 3 Listar todos los villanos de la lista.
print("\n 3 Listado de todos los villanos de la lista. ")
lista_villanos.show()

# 4 Poner todos los villanos en una cola para determinar luego cuales aparecieron antes de 1980.
print("\n 4  villanos anteriores a 1980 en cola")
cola_villanos = Cola()
for villano in lista_villanos:
    cola_villanos.arrive(villano)

while not cola_villanos.is_empty():
    v = cola_villanos.atencion()
    if v.first_appearance < 1980:
        print(v)

# 5 Listar los superheores que comienzan con  Bl, G, My, y W.
print("\n 5 Listar los superheores que comienzan con  Bl, G, My, y W. ")
lista_heroes.filter_start_with(('Bl', 'G', 'My', 'W'))

# 6 Listado de personajes ordenado por nombre real de manera ascendente de los personajes.
print("\n 6 Listado de personajes ordenado por nombre real de manera ascendente de los personajes. ")
lista_personajes.sort_by_criterion('real_name')
lista_personajes.show()

# 7 Listado de superheroes ordenados por fecha de aparación.
print("\n 7 Listado de superheroes ordenados por fecha de aparación. ")
lista_heroes.sort_by_criterion('first_appearance')
lista_heroes.show()

# 8 Modificar el nombre real de Ant Man a Scott Lang.
print("\n 8 Modificar el nombre real de Ant Man a Scott Lang ")
idx_antman = lista_personajes.search("Ant-Man", "name")
if idx_antman is None:
    idx_antman = lista_personajes.search("Ant Man", "name")

if idx_antman is not None:
    anterior = lista_personajes[idx_antman].real_name
    lista_personajes[idx_antman].real_name = "Scott Lang"
    print(f"Modificado el personaje {lista_personajes[idx_antman].name} a {lista_personajes[idx_antman].real_name}")
else:
    print("No se encontró a Ant-Man para modificar.")


# 9 Mostrar los personajes que en su biografia incluyan la palabra time-traveling o suit.
print("\n 9 personajes que incluyan la palabra time-traveling o suit. ")
lista_personajes.filter_contain_on_bio(['time-traveling', 'suit'])


# 10 Eliminar a Electro y Baron Zemo de la lista y mostrar su información si estaba en la lista.
print("\n 10 Eliminar a Electro y Baron Zemo de la lista")
print("\n y mostrar su información si estaba en la lista. ")
electro = lista_personajes.delete_value("Electro", "name")
zemo = lista_personajes.delete_value("Baron Zemo", "name")

if electro:
    print(f"ELIMINADO: {electro.name} | Bio: {electro.bio}")
if zemo:
    print(f"ELIMINADO: {zemo.name} | Bio: {zemo.bio}")