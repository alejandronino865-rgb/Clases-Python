from functools import wraps
import time 
def agente_D(funcion):
    @wraps(funcion)
    def wrapper(*args, **kwargs):
        print(f"[INFORME]: Agente D ejecutando la funcion {funcion.__name__}")
        print(f"[INTELIGENCIA]: Equipamiento tactico detectado {args} ")
        print(f"[INTELIGENCIA]: Dcoumentos secretos detectados {kwargs} ")
        return funcion(*args, **kwargs)
    return wrapper

@agente_D
def bomba(*args, **kwargs):
    print("Bomba activada")
    time.sleep(5)
    print("Bomba desactivada")

bomba("codigo-azul", tiempo_restante=30 )
print("[EXTRACCION]: Mision cumplida ")