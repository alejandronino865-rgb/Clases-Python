base_de_datos_dinosaurios = [
    ("Tyrannosaurus Rex", "Rex", "Carnívoro", "Cretácico"),
    ("Velociraptor", "Raptor", "Carnívoro", "Cretácico"),
    ("Triceratops", "Prorsus", "Herbívoro", "Cretácico"),
    ("Brachiosaurus", "Brachiosaurus", "Herbívoro", "Jurásico"),
    ("Stegosaurus", "Armatus", "Herbívoro", "Jurásico"),
    ("Gallimimus", "Bullatus", "Omnívoro", "Cretácico"),
]


def _normalizar(texto: str) -> str:
    """Normaliza tildes y mayúsculas para comparar búsquedas de forma robusta."""
    reemplazos = {
        "á": "a",
        "é": "e",
        "í": "i",
        "ó": "o",
        "ú": "u",
    }
    limpio = texto.strip().casefold()
    for origen, destino in reemplazos.items():
        limpio = limpio.replace(origen, destino)
    return limpio


def _formatear_dinosaurio(dinosaurio: tuple[str, str, str, str]) -> str:
    nombre, especie, dieta, periodo = dinosaurio
    return (
        f"Nombre: {nombre}, Especie: {especie}, "
        f"Dieta: {dieta}, Período: {periodo}"
    )


def informacion_dinosaurio(
    base_de_datos: list[tuple[str, str, str, str]],
    nombre_dinosaurio: str,
) -> None:
    objetivo = _normalizar(nombre_dinosaurio)
    for dinosaurio in base_de_datos:
        if _normalizar(dinosaurio[0]) == objetivo:
            print(_formatear_dinosaurio(dinosaurio))
            return
    print("Dinosaurio no encontrado.")


def dinosaurios_por_dieta(
    base_de_datos: list[tuple[str, str, str, str]],
    dieta: str,
) -> None:
    objetivo = _normalizar(dieta)
    coincidencias = [
        dinosaurio
        for dinosaurio in base_de_datos
        if _normalizar(dinosaurio[2]) == objetivo
    ]
    if not coincidencias:
        print(f"No se encontraron dinosaurios con la dieta '{dieta}'.")
        return
    for dinosaurio in coincidencias:
        print(_formatear_dinosaurio(dinosaurio))


def dinosaurios_por_periodo(
    base_de_datos: list[tuple[str, str, str, str]],
    periodo: str,
) -> None:
    objetivo = _normalizar(periodo)
    coincidencias = [
        dinosaurio
        for dinosaurio in base_de_datos
        if _normalizar(dinosaurio[3]) == objetivo
    ]
    if not coincidencias:
        print(f"No se encontraron dinosaurios del período '{periodo}'.")
        return
    for dinosaurio in coincidencias:
        print(_formatear_dinosaurio(dinosaurio))


def menu_interactivo(base_de_datos: list[tuple[str, str, str, str]]) -> None:
    while True:
        print("\n--- Base de Datos de Jurassic Park ---")
        print("1. Buscar por nombre")
        print("2. Buscar por dieta (Carnívoro, Herbívoro, Omnívoro)")
        print("3. Buscar por período (Cretácico, Jurásico, Triásico)")
        print("4. Salir")

        opcion = input("Elige una opción (1-4): ").strip()

        if opcion == "1":
            nombre = input("Nombre del dinosaurio: ")
            informacion_dinosaurio(base_de_datos, nombre)
        elif opcion == "2":
            dieta = input("Dieta: ")
            dinosaurios_por_dieta(base_de_datos, dieta)
        elif opcion == "3":
            periodo = input("Período: ")
            dinosaurios_por_periodo(base_de_datos, periodo)
        elif opcion == "4":
            print("Saliendo del sistema...")
            break
        else:
            print("Opción no válida. Intenta de nuevo.")


if __name__ == "__main__":
    # Ejemplo directo pedido en el enunciado:
    informacion_dinosaurio(base_de_datos_dinosaurios, "Velociraptor")

    # Menú interactivo:
    menu_interactivo(base_de_datos_dinosaurios)