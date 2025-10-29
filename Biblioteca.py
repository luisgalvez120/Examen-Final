# Lista global para almacenar los diccionarios de libros
COLECCION_LIBROS = []

# --- Funciones de Utilidad y Validación ---

def validar_numero(mensaje, es_entero=True, positivo=False):
    """Solicita y valida números (enteros o flotantes) según las reglas."""
    while True:
        try:
            if es_entero:
                valor = int(input(mensaje))
            else:
                valor = float(input(mensaje))
            
            # Validación de precio (> 0) o stock (>= 0)
            if positivo and valor <= 0:
                print("⚠️ Error: El valor debe ser mayor a 0 (Precio).")
            elif not positivo and valor < 0:
                print("⚠️ Error: El stock no puede ser negativo.")
            else:
                return valor
        except ValueError:
            print("⚠️ Error: Ingrese un número válido.")

def verificar_isbn_unico(isbn):
    """Verifica si el ISBN ya existe en la colección."""
    for libro in COLECCION_LIBROS:
        if libro["isbn"] == isbn:
            return False
    return True

# --- Funciones Principales ---

def ingresar_datos_libros():
    """Registra la cantidad de títulos y luego los datos de cada libro."""
    while True:
        try:
            total_titulos = int(input("Ingrese la cantidad total de títulos a registrar: "))
            if total_titulos > 0:
                break
            else:
                print("La cantidad de títulos debe ser positiva.")
        except ValueError:
            print("Ingrese un número entero válido.")

    print("\n--- INICIO DE REGISTRO DE TÍTULOS ---")
    
    for i in range(total_titulos):
        print(f"\n[Título {i+1} de {total_titulos}]")
        
        # Validación de ISBN único
        while True:
            isbn = input("Código ISBN (único): ").strip()
            if verificar_isbn_unico(isbn):
                break
            else:
                print("⚠️ Error: Este ISBN ya está registrado. Ingrese uno diferente.")

        titulo = input("Título del libro: ").strip()
        genero = input("Género (ej. Ficción, Historia): ").strip()
        
        # Almacenar datos básicos en una tupla (cumple con la consideración técnica)
        datos_basicos = (isbn, titulo, genero) 
        
        precio = validar_numero("Precio de reposición (S/ > 0): S/", es_entero=False, positivo=True)
        stock = validar_numero("Stock disponible (>= 0): ", es_entero=True, positivo=False)
        
        # Almacenamiento como diccionario en la lista global
        COLECCION_LIBROS.append({
            "isbn": datos_basicos[0],
            "titulo": datos_basicos[1],
            "genero": datos_basicos[2],
            "precio": precio,
            "stock": stock
        })
    
    print("\n--- REGISTRO DE TÍTULOS COMPLETADO ---")

def generar_reporte_y_estadisticas():
    """Genera el reporte detallado, calcula el valor total y las estadísticas."""
    if not COLECCION_LIBROS:
        print("\nNo hay libros registrados para generar el reporte.")
        return

    valor_total_coleccion = 0.0
    valor_por_genero = {}
    
    # Variables para estadísticas
    libro_max_valor = None
    libro_min_valor = None

    # --- REPORTE DETALLADO ---
    print("\n" + "="*95)
    print("                              📚 REPORTE DE INVENTARIO DE LA COLECCIÓN")
    print("="*95)
    print(f"{'ISBN':<15} {'TÍTULO':<25} {'GÉNERO':<15} {'PRECIO (S/)':<10} {'STOCK':<5} {'VALOR TOTAL (S/)':<15}")
    print("-" * 95)
    
    for libro in COLECCION_LIBROS:
        # Cálculo del valor total del título
        valor_titulo = libro["precio"] * libro["stock"]
        
        # 1. Reporte tabulado
        print(f"{libro['isbn']:<15} {libro['titulo']:<25.25} {libro['genero']:<15.15} {libro['precio']:<10.2f} {libro['stock']:<5} {valor_titulo:<15.2f}")
        
        # 2. Acumulación para estadísticas
        valor_total_coleccion += valor_titulo
        
        # Acumular valor por género
        genero = libro["genero"]
        valor_por_genero[genero] = valor_por_genero.get(genero, 0) + valor_titulo
        
        # Determinar libro con mayor y menor valor individual
        if libro_max_valor is None or valor_titulo > libro_max_valor['valor']:
            libro_max_valor = {"titulo": libro['titulo'], "valor": valor_titulo}
        
        if libro_min_valor is None or valor_titulo < libro_min_valor['valor']:
            libro_min_valor = {"titulo": libro['titulo'], "valor": valor_titulo}

    print("="*95)

    # --- ESTADÍSTICAS FINALES ---
    print("\n--- 📊 ESTADÍSTICAS DEL INVENTARIO ---")
    
    # a) Valor total de la colección
    print(f"💰 Valor Total de la Colección: S/{valor_total_coleccion:,.2f}")
    
    # b) Género con mayor valor en inventario
    if valor_por_genero:
        genero_max_valor = max(valor_por_genero, key=valor_por_genero.get)
        print(f"⭐ Género con Mayor Valor: {genero_max_valor} (S/{valor_por_genero[genero_max_valor]:,.2f})")
    
    # c) Título con mayor y menor valor individual
    if libro_max_valor:
        print(f"\n**Valor Individual por Título**")
        print(f"🥇 Mayor Valor: {libro_max_valor['titulo']} (S/{libro_max_valor['valor']:,.2f})")
        print(f"📉 Menor Valor: {libro_min_valor['titulo']} (S/{libro_min_valor['valor']:,.2f})")
    
    print("-" * 40)

# --- Ejecución del Programa Principal ---

if __name__ == "__main__":
    print("Sistema Básico de Inventario - Biblioteca Municipal")
    ingresar_datos_libros()
    generar_reporte_y_estadisticas()