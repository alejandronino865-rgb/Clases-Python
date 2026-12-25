# Informacion del metro
#guia de estilos pep 8
import random as r

Metro_de_Caracas = {
     "Linea 1": { 
        "Propatria" : {"tiempo" : r.randint(1, 5) , "Conexiones": {"Perez Bonalde"}, "Es_transferencia" : False} ,
        "Perez Bonalde" :{"tiempo" : r.randint(1, 5) , "Conexiones": {"Propatria", "Plaza Sucre"}, "Es_transferencia" : False} ,
        "Plaza Sucre" :{"tiempo" : r.randint(1, 5) , "Conexiones": {"Perez Bonalde", "Gato Negro"}, "Es_transferencia" : False} ,
        "Gato Negro" : {"tiempo" : r.randint(1, 8) ,"Conexiones": {"Plaza Sucre", "Agua Salud"}, "Es_transferencia" : False} ,
        "Agua Salud": {"tiempo" : r.randint(1, 5) , "Conexiones": {"Gato Negro", "Caño Amarillo"}, "Es_transferencia" : False} ,
        "Caño Amarillo" : {"tiempo" : r.randint(1, 5) , "Conexiones": {"Agua Salud", "Capitolio"}, "Es_transferencia" : False} ,
        "Capitolio" : {"tiempo" : r.randint(1, 5), "Conexiones": {"Caño Amarillo", "La Hoyada", "Capitolio" }, "Es_transferencia" : True, "Lineas": ["Linea 2", "Linea 4"] } , 
        "La Hoyada" : {"tiempo" : r.randint(1, 8) , "Conexiones": {"Capitolio", "Parque Carabobo"}, "Es_transferencia" : False} ,
        "Parque Carabobo" : {"tiempo" : r.randint(1, 6) , "Conexiones": {"La Hoyada", "Bellas Artes"}, "Es_transferencia" : False} ,
        "Bellas Artes": {"tiempo" : r.randint(1, 6) , "Conexiones": {"Parque Carabobo", "Colegio de Ingenieros"}, "Es_transferencia" : False} ,
        "Colegio de Ingenieros": {"tiempo" : r.randint(1, 5) , "Conexiones": {"Bellas Artes", "Plaza Venezuela"},"Es_transferencia" : False} ,
        "Plaza Venezuela": {"tiempo" : r.randint(1, 5) ,"Conexiones": {"Colegio de Ingenieros", "Sabana Grande", "Ciudad Universitaria", "Zona Rental"}, "Es_transferencia" : True, "Lineas": ["Linea 1", "Linea 3", "Linea 4"] },
        "Sabana Grande": {"tiempo" : r.randint(1, 5) , "Conexiones": {"Plaza Venezuela", "Chacaito"}, "Es_transferencia" : False} ,
        "Chacaito": {"tiempo" : r.randint(1, 7) , "Conexiones": {"Sabana Grande", "Chacao"}, "Es_transferencia" : False} ,
        "Chacao": {"tiempo" : r.randint(1, 5) , "Conexiones": {"Chacaito", "Altamira"}, "Es_transferencia" : False} ,
        "Altamira": {"tiempo" : r.randint(1, 9) , "Conexiones": {"Chacao", "Miranda"}, "Es_transferencia" : False} ,
        "Miranda": {"tiempo" : r.randint(1, 5) , "Conexiones": {"Altamira", "Los Dos Caminos"}, "Es_transferencia" : False} ,
        "Los Dos Caminos": {"tiempo" : r.randint(1, 5) , "Conexiones": {"Miranda", "Los Cortijos"}, "Es_transferencia" : False} ,
        "Los Cortijos": {"tiempo" : r.randint(1, 5) , "Conexiones": {"Los Dos Caminos", "La California"}, "Es_transferencia" : False} ,
        "La California": {"tiempo" : r.randint(1, 5) , "Conexiones": {"Los Cortijos", "Petare"},"Es_transferencia" : False} ,
        "Petare": {"tiempo" : r.randint(1, 5) , "Conexiones": {"La California", "Palo Verde"}, "Es_transferencia" : False} ,
        "Palo Verde": {"tiempo" : r.randint(1, 8) , "Conexiones": {"Petare"},"Es_transferencia" : False} ,
        },

    "Linea 2":{
        "El Silencio": {"tiempo" : r.randint(1, 10) , "Conexiones": {"Capuchinos", "Capitolio"},"Es_transferencia" : False} ,
        "Capuchinos": {"tiempo" : r.randint(1, 5) , "Conexiones": {"El Silencio", "Maternidad", "Teatros"}, "Es_transferencia" : True, "Lineas": ["Lineas 2", "Linea 4"] },
        "Maternidad": {"tiempo" : r.randint(1, 5) , "Conexiones": {"Capuchinos", "Artigas"},"Es_transferencia" : False} ,
        "Artigas": {"tiempo" : r.randint(1, 5) , "Conexiones": {"Maternidad", "La Paz"}, "Es_transferencia" : False} ,
        "La Paz": {"tiempo" : r.randint(1, 7) , "Conexiones": {"Artigas", "La Yaguara"},"Es_transferencia" : False} ,
        "La Yaguara": {"tiempo" : r.randint(1, 6) , "Conexiones": {"La Paz", "Carapita"}, "Es_transferencia" : False} ,
        "Carapita": {"tiempo" : r.randint(1, 8) , "Conexiones": {"La Yaguara", "Antimano"}, "Es_transferencia" : False} ,
        "Antimano": {"tiempo" : r.randint(1, 7) , "Conexiones": {"Carapita", "Mamera"},"Es_transferencia" : False} ,
        "Mamera": {"tiempo" : r.randint(1, 9) , "Conexiones": {"Antimano", "Caricuao", "Ruiz Pineda"}, "Es_bifurcacion" : True, "siguientes": ["Caricuao", "Ruiz Pineda"] },
        "Caricuao": {"tiempo" : r.randint(1, 5) , "Conexiones": {"Mamera", "Zoologico"}, "Es_transferencia" : False} ,
        "Zoologico": {"tiempo" : r.randint(1, 5) , "Conexiones": {"Caricuao"}, "Es_transferencia" : False} ,
        "Ruiz Pineda": {"tiempo" : r.randint(1, 5) , "Conexiones": {"Mamera", "Las Adjuntas"}, "Es_transferencia" : False} ,
        "Las Adjuntas": {"tiempo" : r.randint(1, 5) , "Conexiones": {"Ruiz Pineda"},"Es_transferencia" : False} ,
    },

    "Linea 3":{
        "Plaza Venezuela": {"tiempo" : r.randint(1, 5) , "Conexiones": {"Ciudad Universitaria", "Colegio de Ingenieros", "Sabana Grande", "Zona Rental"}, "Es_transferencia" : True, "Lineas": ["Linea 1", "Linea 3", "Linea 4"] },
        "Ciudad Universitaria": {"tiempo" : r.randint(1, 8) , "Conexiones": {"Plaza Venezuela", "Los Simbolos"},"Es_transferencia" : False} ,
        "Los Simbolos": {"tiempo" : r.randint(1, 5) , "Conexiones": {"Ciudad Universitaria", "La Bandera"}, "Es_transferencia" : False} ,
        "La Bandera": {"tiempo" : r.randint(1, 9) , "Conexiones": {"Los Simbolos", "El Valle"}, "Es_transferencia" : False} ,
        "El Valle": {"tiempo" : r.randint(1, 5) , "Conexiones": {"La Bandera", "Los Jardines"}, "Es_transferencia" : False} ,
        "Los Jardines": {"tiempo" : r.randint(1, 7) , "Conexiones": {"El Valle", "Coche"},"Es_transferencia" : False} ,
        "Coche": {"tiempo" : r.randint(1, 10) , "Conexiones": {"Los Jardines", "Mercado"}, "Es_transferencia" : False} ,
        "Mercado": {"tiempo" : r.randint(1, 5) , "Conexiones": {"Coche", "La Rinconada"}, "Es_transferencia" : False} ,
        "La Rinconada": {"tiempo" : r.randint(1, 9) , "Conexiones": {"Mercado"}, "Es_transferencia" : False} ,
    },

    "Linea 4":{
        "Zona Rental": {"tiempo" : r.randint(1, 10) , "Conexiones": {"Parque Central", "Plaza Venezuela"}, "Es_transferencia" : True, "Lineas": ["Linea 1", "Linea 3", "Linea 4"] },
        "Parque Central": {"tiempo" : r.randint(1, 5) , "Conexiones": {"Zona Rental", "Nuevo Circo"}, "Es_transferencia" : False} ,
        "Nuevo Circo": {"tiempo" : r.randint(1, 5) , "Conexiones": {"Parque Central", "Teatros"}, "Es_transferencia" : False} ,
        "Teatros": {"tiempo" : r.randint(1, 5) , "Conexiones": {"Nuevo Circo", "Capuchinos"},"Es_transferencia" : False} ,
        "Capuchinos": {"tiempo" : r.randint(1, 5) , "Conexiones": {"Teatros"}, "Es_transferencia" : False} ,
    }
} 


def buscar_conexiones(Metro_de_Caracas, nombre_estacion):
    for nombre_linea, datos_linea in Metro_de_Caracas.items():
        if nombre_estacion in datos_linea:
            return datos_linea[nombre_estacion]["Conexiones"]
    return "Estacion no encontrada"

def buscar_estaciones(Metro_de_Caracas, nombre_linea):
    if nombre_linea in Metro_de_Caracas:
        return list(Metro_de_Caracas[nombre_linea].keys())
    return "Linea no encontrada"

def buscar_tiempo(Metro_de_Caracas, nombre_estacion):
    for datos_linea in Metro_de_Caracas.values():
        if nombre_estacion in datos_linea:
            return datos_linea[nombre_estacion]["tiempo"]
    return "Tiempo no registrado"

def buscar_transferencia(Metro_de_Caracas, nombre_estacion):
    for datos_linea in Metro_de_Caracas.values():
            if nombre_estacion in datos_linea :
                if datos_linea[nombre_estacion]["Es_transferencia"]:
                    return datos_linea[nombre_estacion]["Lineas"]
            else:
                return None    
    return "Estacion no encontrada"
    
                    


