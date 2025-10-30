# Lista global para almacenar los diccionarios de empleados
EMPLEADOS = []

# Ponderaciones de las competencias
PESOS = [0.30, 0.30, 0.20, 0.20] # Calidad, Productividad, Comunicación, Puntualidad

# --- Funciones Esenciales ---

def validar_puntaje(msg):
    """Solicita y valida puntajes entre 0 y 100."""
    while True:
        try:
            p = int(input(msg))
            if 0 <= p <= 100:
                return p
            else:
                print("⚠️ Error: El puntaje debe ser de 0 a 100.")
        except ValueError:
            print("⚠️ Error: Ingrese un número entero.")

def calcular_ponderado(puntajes):
    """Calcula el puntaje final con la ponderación definida."""
    # Puntajes (tupla): (Calidad, Productividad, Comunicación, Puntualidad)
    final = sum(p * w for p, w in zip(puntajes, PESOS))
    return round(final, 2)

def clasificar(puntaje):
    """Determina la clasificación del desempeño."""
    if puntaje >= 90:
        return "Sobresaliente"
    elif 70 <= puntaje <= 89:
        return "Cumple Expectativas"
    else:
        return "Necesita Mejora"

# --- Proceso Principal ---

def iniciar_evaluacion():
    """Ejecuta el registro de datos, cálculos y generación de reportes."""
    while True:
        try:
            total = int(input("Ingrese la cantidad total de empleados a evaluar: "))
            if total > 0:
                break
            else:
                print("La cantidad debe ser positiva.")
        except ValueError:
            print("Ingrese un número entero válido.")
    
    print("\n--- REGISTRO DE DATOS ---")
    
    for i in range(total):
        print(f"\n[Empleado {i+1}]")
        
        # 1. Registro de datos básicos
        codigo = input("Código (único): ")
        nombre = input("Nombre completo: ")
        departamento = input("Departamento: ")
        
        # 2. Ingreso y validación de 4 puntajes (guardados en tupla)
        p_calidad = validar_puntaje("  > Calidad (30%): ")
        p_productividad = validar_puntaje("  > Productividad (30%): ")
        p_comunicacion = validar_puntaje("  > Comunicación (20%): ")
        p_puntualidad = validar_puntaje("  > Puntualidad (20%): ")
        
        puntajes_comp = (p_calidad, p_productividad, p_comunicacion, p_puntualidad) # Tupla
        
        # 3. Cálculo y clasificación
        puntaje_final = calcular_ponderado(puntajes_comp)
        clasificacion = clasificar(puntaje_final)
        
        # 4. Almacenamiento (lista de diccionarios)
        EMPLEADOS.append({
            "codigo": codigo,
            "nombre": nombre,
            "departamento": departamento,
            "puntaje_final": puntaje_final,
            "clasificacion": clasificacion
        })
    
    generar_reporte()

def generar_reporte():
    """Muestra el reporte tabulado y las estadísticas."""
    if not EMPLEADOS:
        print("\nNo hay empleados registrados.")
        return

    # --- REPORTE TABULADO ---
    print("\n" + "="*55)
    print("      📊 REPORTE DE EVALUACIÓN DE DESEMPEÑO")
    print("="*55)
    print(f"{'CÓDIGO':<10} {'NOMBRE COMPLETO':<25} {'PUNTAJE':<8} {'CLASIFICACIÓN':<12}")
    print("-" * 55)
    
    for emp in EMPLEADOS:
        # Se asegura que la clasificación se recorte si es muy larga para mantener el formato
        clase_corta = emp['clasificacion'][:11] 
        print(f"{emp['codigo']:<10} {emp['nombre']:<25} {emp['puntaje_final']:<8.2f} {clase_corta:<12}")
    
    print("="*55)

    # --- ESTADÍSTICAS ---
    
    conteo_categorias = {"Sobresaliente": 0, "Cumple Expectativas": 0, "Necesita Mejora": 0}
    
    for emp in EMPLEADOS:
        conteo_categorias[emp['clasificacion']] += 1

    # Ordenar para obtener el máximo y mínimo
    empleados_ordenados = sorted(EMPLEADOS, key=lambda e: e['puntaje_final'])
    
    print("\n--- 📈 ESTADÍSTICAS CLAVE ---")
    
    print("**Total por Categoría:**")
    for cat, count in conteo_categorias.items():
        print(f"- {cat:<20}: {count} empleados")

    print("\n**Puntuaciones Extremas:**")
    print(f"🥇 Más Alto: {empleados_ordenados[-1]['nombre']} ({empleados_ordenados[-1]['puntaje_final']:.2f})")
    print(f"📉 Más Bajo: {empleados_ordenados[0]['nombre']} ({empleados_ordenados[0]['puntaje_final']:.2f})")
    print("-" * 30)

# Iniciar el programa
if __name__ == "__main__":
    iniciar_evaluacion()
