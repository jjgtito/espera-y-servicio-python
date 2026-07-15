# ==============================================================================
# Archivo: simulacion_base.py
# Descripción: Simulación básica de un sistema de Espera y Servicio (1 servidor).
# Objetivo: Demostrar cómo el reloj de simulación avanza con cada evento.
# ==============================================================================

def simular_sistema_espera_servicio():
    # --- VARIABLES DE ESTADO DEL SISTEMA ---
    reloj_simulacion = 0.0      # Variable de TIEMPO. Avanza solo con los eventos.
    servidor_libre_en = 0.0     # Indica en qué tiempo el Recurso quedará libre.
    
    # Datos de entrada (Tiempos de llegada y duración de servicio predefinidos)
    llegadas_clientes = [2.0, 5.0, 6.0]     
    duracion_servicios = [3.0, 4.0, 2.0]    
    
    print("=" * 60)
    print("INICIO DE LA SIMULACIÓN")
    print(f"Reloj de simulación inicial: {reloj_simulacion}")
    print("=" * 60)
    
    # Iteramos sobre cada cliente (Entidad)
    for i in range(len(llegadas_clientes)):
        entidad_id = i + 1
        tiempo_llegada = llegadas_clientes[i]
        
        # 1. EVENTO: LLEGADA DE LA ENTIDAD
        # El reloj de simulación AVANZA hasta el momento de la llegada.
        reloj_simulacion = tiempo_llegada
        print(f"\n[Tiempo {reloj_simulacion}] -> EVENTO: Llega la Entidad {entidad_id}")
        
        # 2. LÓGICA DE ESPERA Y SERVICIO
        # El servicio inicia cuando llega el cliente O cuando se libera el servidor (el mayor de los dos).
        tiempo_inicio_servicio = max(tiempo_llegada, servidor_libre_en)
        
        if tiempo_inicio_servicio > tiempo_llegada:
            # Hubo espera
            tiempo_espera = tiempo_inicio_servicio - tiempo_llegada
            print(f"   [Espera] El Recurso está ocupado. Entidad {entidad_id} espera {tiempo_espera} unidades.")
            # El reloj AVANZA hasta que inicia el servicio.
            reloj_simulacion = tiempo_inicio_servicio
        else:
            # No hubo espera
            tiempo_espera = 0.0
            print(f"   [Sin Espera] El Recurso está libre. Pasa directo al servicio.")
            
        # 3. EVENTO: INICIO DEL SERVICIO
        print(f"[Tiempo {reloj_simulacion}] -> EVENTO: Inicia servicio para Entidad {entidad_id}")
        
        # 4. EVENTO: FIN DEL SERVICIO
        duracion = duracion_servicios[i]
        tiempo_fin_servicio = reloj_simulacion + duracion
        
        # El reloj AVANZA hasta que termina el servicio.
        reloj_simulacion = tiempo_fin_servicio
        print(f"[Tiempo {reloj_simulacion}] -> EVENTO: Termina servicio para Entidad {entidad_id}")
        
        # Actualizamos el estado del RECURSO (ahora estará ocupado hasta este nuevo tiempo)
        servidor_libre_en = reloj_simulacion
        
        # CÁLCULO FINAL PARA LA ENTIDAD
        tiempo_total_en_sistema = tiempo_espera + duracion
        print(f"   => RESULTADO: La Entidad {entidad_id} pasó un TOTAL de {tiempo_total_en_sistema} unidades de tiempo en el sistema.")

    print("\n" + "=" * 60)
    print("FIN DE LA SIMULACIÓN")
    print(f"Reloj de simulación final: {reloj_simulacion}")
    print("=" * 60)

if __name__ == "__main__":
    simular_sistema_espera_servicio()
