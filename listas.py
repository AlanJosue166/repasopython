array1=["futbol", "Pc", 12, 4.1, [14, 11, 22], True, False]
print(array1)
print(array1[4])
print(array1[-1])
print(array1[6])

#caqntidad de datos que hay en el array
print(len(array1))

#agg un valor dentro de la lista
array1.append(67)
print(array1)

#agg datos en una posicion especifica
array1.insert(1, 69)
print(array1)

#agg mas de un dato AL FINAL 
array1.extend([100,101])
print(array1)

#funciones
def sumar (a, b):
    return a + b
resultado = sumar(3,5)
print(f"la suma es: {resultado}")