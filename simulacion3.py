import random

def simular_sistema_espera_servicio(num_clientes):
    """
    Simula un sistema de 1 servidor (Recurso) con cola (Espera).
    """
    # Variables de estado del sistema
    tiempo_acumulado_llegadas = 0.0
    servidor_libre_en = 0.0  # Tiempo en el que el recurso estará disponible
    
    # Encabezado de la tabla
    print(f"{'Entidad':<12} | {'Llegada':<10} | {'Espera':<10} | {'Servicio':<10} | {'Tiempo en Sistema':<15}")
    print("-" * 75)

    for i in range(1, num_clientes + 1):
        # --- EVENTO: LLEGADA DE LA ENTIDAD ---
        # Tiempo entre llegadas (distribución exponencial, promedio 5 minutos)
        tiempo_entre_llegadas = random.expovariate(1/5) 
        tiempo_acumulado_llegadas += tiempo_entre_llegadas
        tiempo_llegada = tiempo_acumulado_llegadas

        # --- LÓGICA DE ESPERA Y SERVICIO ---
        # La entidad empieza a ser atendida cuando llega O cuando el servidor se libera (el que sea mayor)
        tiempo_inicio_servicio = max(tiempo_llegada, servidor_libre_en)
        
        # Calculamos el tiempo que la entidad pasó en la cola (ESPERA)
        tiempo_espera = tiempo_inicio_servicio - tiempo_llegada

        # --- EVENTO: DURACIÓN DEL SERVICIO ---
        # Tiempo que tarda el recurso en atender (distribución exponencial, promedio 4 minutos)
        duracion_servicio = random.expovariate(1/4) 
        
        # --- EVENTO: FIN DEL SERVICIO ---
        tiempo_fin_servicio = tiempo_inicio_servicio + duracion_servicio
        
        # Actualizamos el estado del RECURSO (ahora estará libre en este nuevo tiempo)
        servidor_libre_en = tiempo_fin_servicio

        # --- CÁLCULO FINAL ---
        # El tiempo total en el sistema es la suma de lo que esperó + lo que tardaron en atenderlo
        tiempo_en_sistema = tiempo_espera + duracion_servicio

        # Imprimir resultados para esta entidad
        print(f"Cliente {i:<5} | {tiempo_llegada:>8.2f} | {tiempo_espera:>8.2f} | {duracion_servicio:>8.2f} | {tiempo_en_sistema:>15.2f}")

# Ejecutar la simulación con 10 entidades (clientes)
if __name__ == "__main__":
    print("Simulación de Sistema de Espera y Servicio (1 Servidor)\n")
    simular_sistema_espera_servicio(10)