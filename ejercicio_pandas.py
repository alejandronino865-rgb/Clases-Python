import pandas as pd
from datetime import datetime

# 1. Load the game map from Excel without headers and assign custom column names
df = pd.read_excel("escenas.xlsx", engine="openpyxl", header=None)

df.columns = [
    "id_escena",      # Column A
    "descripcion",    # Column B
    "opcion_a",       # Column C
    "destino_a",      # Column D
    "opcion_b",       # Column E
    "destino_b",      # Column F
    "es_final",       # Column G
    "tipo_final",     # Column H
    "mensaje_final",  # Column I
    "otorga_objeto",  # Column J
    "requiere_objeto" # Column K
]

# 2. Set up initial player state
escena_actual = "inicio"
inventario = []
juego_activo = True

print("Bienvenido a Aventura en la Isla Perdida")

# 3. Main game loop
# 3. Main game loop
while juego_activo:
    # Fetch the current row from the DataFrame based on scene ID
    resultado = df[df["id_escena"] == escena_actual]
    
    if resultado.empty:
        print(f"\nError: La escena '{escena_actual}' no existe en el archivo Excel.")
        break
        
    fila = resultado.squeeze()
    
    # Display story description
    print("\n" + "="*50)
    print(fila["descripcion"])
    print("="*50)
    
    # Check if this scene grants an item
    if pd.notna(fila["otorga_objeto"]):
        nuevo_objeto = fila["otorga_objeto"]
        if nuevo_objeto not in inventario:
            inventario.append(nuevo_objeto)
            print(f"\nHas conseguido un objeto: {nuevo_objeto}")
            print(f"Inventario actual: {inventario}")
    
    # Check if the scene is a final ending
    if fila["es_final"] == True:
        print(f"\n{fila['mensaje_final']}")
        
        # Save final game state to Excel using pandas
        estado = {
            "escena_final": escena_actual,
            "inventario": ", ".join(inventario) if inventario else "sin objetos",
            "tipo_final": fila["tipo_final"],
            "fecha": datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        }
        pd.DataFrame([estado]).to_excel("estado_partida.xlsx", index=False)
        print("\nPartida guardada exitosamente en 'estado_partida.xlsx'")
        
        juego_activo = False
        break

    # Display Option A
    print(f"\nA) {fila['opcion_a']}")
    
    # Check if Option B exists and handle item requirements
    tiene_opcion_b = pd.notna(fila["opcion_b"]) and str(fila["opcion_b"]).strip() != ""
    if tiene_opcion_b:
        requiere = fila.get("requiere_objeto") if "requiere_objeto" in df.columns else None
        if pd.notna(requiere) and str(requiere).strip() != "":
            if requiere not in inventario:
                print(f"B) [BLOQUEADO] {fila['opcion_b']} (Requiere: {requiere})")
            else:
                print(f"B) {fila['opcion_b']}")
        else:
            print(f"B) {fila['opcion_b']}")
    
    # Get player input
    eleccion = input("\nQue decides hacer? (Escribe a o b): ").strip().lower()
    
    # Handle navigation
    if eleccion == "a":
        escena_actual = fila["destino_a"]
    elif eleccion == "b":
        if tiene_opcion_b:
            requiere = fila.get("requiere_objeto") if "requiere_objeto" in df.columns else None
            if pd.notna(requiere) and str(requiere).strip() != "" and requiere not in inventario:
                print(f"\nNo tienes el objeto necesario ({requiere}) para tomar esta opcion.")
            else:
                escena_actual = fila["destino_b"]
        else:
            print("\nOpcion no disponible.")
    else:
        print("\nOpcion invalida. Escribe 'a' o 'b'.")