# Crear una tupla
coordenadas = (10, 20, 30)
colores = ("rojo", "verde", "azul")

# Acceder a elementos
print("Coordenada X:", coordenadas[0])
print("Coordenada Y:", coordenadas[1])
print("Color primario:", colores[0])

# Las tuplas no se pueden modificar
# coordenadas[0] = 15  # Esto daría error

# Desempaquetar tupla
x, y, z = coordenadas
print(f"X: {x}, Y: {y}, Z: {z}")

# Tuplas como claves en diccionarios
ubicaciones = {
    (40.7128, -74.0060): "Nueva York",
    (51.5074, -0.1278): "Londres"
}

print("Coordenadas NY:", (40.7128, -74.0060))
print("Ciudad:", ubicaciones[(40.7128, -74.0060)])


# Crear un diccionario
estudiante = {
    "nombre": "Ana",
    "edad": 20,
    "carrera": "Ingeniería",
    "notas": [85, 90, 78]
}

# Acceder a valores
print("Nombre:", estudiante["nombre"])
print("Edad:", estudiante.get("edad"))
print("Notas:", estudiante["notas"])

# Modificar valores
estudiante["edad"] = 21
estudiante["ciudad"] = "Madrid"  # Agregar nueva clave

print("\nDiccionario completo:")
for clave, valor in estudiante.items():
    print(f"{clave}: {valor}")

# Diccionario anidado
universidad = {
    "estudiantes": {
        "001": {"nombre": "Carlos", "edad": 22},
        "002": {"nombre": "Laura", "edad": 21}
    },
    "profesores": ["Dr. Pérez", "Dra. Gómez"]
}

print("\nEstudiante 001:", universidad["estudiantes"]["001"])
print("Primer profesor:", universidad["profesores"][0])

# Métodos útiles
claves = estudiante.keys()
valores = estudiante.values()
print("Claves:", list(claves))
print("Valores:", list(valores))


# Crear una lista
frutas = ["manzana", "banana", "naranja", "uva"]

# Acceder a elementos
print("Primera fruta:", frutas[0])
print("Última fruta:", frutas[-1])

# Añadir elementos
frutas.append("mango")
frutas.insert(1, "fresa")

# Eliminar elementos
frutas.remove("banana")
eliminado = frutas.pop()

print("Lista completa:", frutas)
print("Número de frutas:", len(frutas))