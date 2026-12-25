# interfaz
import metro
import planificador

while True:
    print("--- BIENVENIDO AL METRO DE CARACAS ---")
    print("1. Estaciones")
    print("2. Salir")
    respuesta_usuario = input("Elige que quieres hacer: ")
    if respuesta_usuario == "1":
        origen = input("Coloca tu estacion inicial: ")
        destino = input("Coloca tu estacion final: ")
        resultado = planificador.planificar_ruta(origen, destino)
        if isinstance(resultado, str):
            print(resultado)
        else:
            ruta_original, paradas, tiempo = resultado 
            estaciones = ruta_original.split(" -> ")
            
            camino_con_avisos = []
            linea_anterior = None
            
            for estacion in estaciones:
                linea_actual = None
                for nombre_linea, datos_estaciones in metro.Metro_de_Caracas.items():
                    if estacion in datos_estaciones:
                        linea_actual = nombre_linea
                        break
                
                if linea_anterior is not None and linea_actual != linea_anterior:
                    camino_con_avisos.append("TRANSFERENCIA")
                
                camino_con_avisos.append(estacion)
                
                if linea_actual:
                    linea_anterior = linea_actual

            ruta_final = " -> ".join(camino_con_avisos)
            
            print(f"\n--- RUTA: {ruta_final} ---")
            print(f"Total de paradas: {paradas}")
            print(f"Minutos totales: {tiempo}\n")
    elif respuesta_usuario == "2":
        print("Muchas gracias por usar el Metro de Caracas. Hasta pronto!")
        break
    else:
        print("Coloca una de las dos opciones disponibles porfavor...")