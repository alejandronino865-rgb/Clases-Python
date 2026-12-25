# Funciones

import metro

def planificar_ruta(origen, destino):
    if not metro.buscar_conexiones(metro.Metro_de_Caracas, origen):
        return "Estación de origen no encontrada"
    if not metro.buscar_conexiones(metro.Metro_de_Caracas, destino):
        return "Estación de destino no encontrada"
    caminos_pendientes = [[origen]]
    visitadas = [origen]
    while caminos_pendientes:
        camino_actual = caminos_pendientes.pop(0)
        estacion_actual = camino_actual[-1]
        if estacion_actual == destino:
            tiempo_total = 0
            for estacion in camino_actual:
                minutos_sumados = metro.buscar_tiempo(metro.Metro_de_Caracas, estacion)
                tiempo_total += minutos_sumados
            return " -> ".join(camino_actual), len(camino_actual), tiempo_total
        vecinas = metro.buscar_conexiones(metro.Metro_de_Caracas, estacion_actual)
        for vecina in vecinas:
            if vecina not in visitadas:
                visitadas.append(vecina)
                nuevo_camino = camino_actual + [vecina]
                caminos_pendientes.append(nuevo_camino)
    return "Imposible de llegar"

