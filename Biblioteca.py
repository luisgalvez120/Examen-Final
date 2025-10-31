# Odenacion ascendente (por defecto)
mi_lista= [3, 1, 4, 1, 5, 9, 2, 6]
nueva_lista = sorted(mi_lista)
print(nueva_lista)
print(mi_lista)
nueva_lista = sorted(mi_lista, reverse=True)
print(nueva_lista)
mi_lista = ["manazana", "banana", "kiwi", "cereza"]
mi_lista = sorted(mi_lista, key=len)
print(nueva_lista)
