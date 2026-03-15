import random
import time
import copy

# ==========================================
# PARTE 1: MODELADO Y GENERACIÓN DE DATOS
# ==========================================

class Producto:
    def __init__(self, id_prod, nombre, precio, categoria, stock, calificacionPromedio):
        self.id = id_prod
        self.nombre = nombre
        self.precio = precio
        self.categoria = categoria
        self.stock = stock
        self.calificacionPromedio = calificacionPromedio

def generar_productos():
    # Categorías adaptadas al nuevo entorno
    categorias = ["Tecnología y Código", "Repuestos Auto", "Cocina en Casa", "Deportes"]
    
    # Nombres basados en el catálogo personalizado
    nombres_base = [
        "Laptop ASUS Vivobook", "MacBook Pro", "Batería iPhone 14 Pro", 
        "Filtro Subaru Forester", "Pastillas de Freno", "Piedra para Pizza", 
        "Harina Premezclada", "Cortador de Pizza", "Uniforme Taekwondo (Dobok)", 
        "Casco TKD", "Mochila para Laptop", "Memoria RAM 32GB", "Curso de Python/Django"
    ]
    
    # Adjetivos para dar variedad
    adjetivos = ["Original", "Usado(a)", "Premium", "Básico", "Pro", "2015", "con NFC", "Avanzado"]
    
    productos = []
    for i in range(1, 51): # Genera exactamente los 50 productos con ID único
        nombre = f"{random.choice(nombres_base)} {random.choice(adjetivos)}"
        precio = round(random.uniform(5.0, 1200.0), 2)
        categoria = random.choice(categorias)
        stock = random.randint(0, 50)
        calificacion = round(random.uniform(1.0, 5.0), 1)
        
        productos.append(Producto(i, nombre, precio, categoria, stock, calificacion))
    
    random.shuffle(productos) # Desordenar para poner a prueba los algoritmos
    return productos

# ==========================================
# PARTE 2: ALGORITMOS DE ORDENAMIENTO
# ==========================================

def burbuja(arreglo, criterio):
    n = len(arreglo)
    for i in range(n-1):
        for j in range(0, n-i-1):
            if criterio == "precio": 
                if arreglo[j].precio > arreglo[j+1].precio:
                    arreglo[j], arreglo[j+1] = arreglo[j+1], arreglo[j]
            elif criterio == "calificacion": 
                if arreglo[j].calificacionPromedio < arreglo[j+1].calificacionPromedio:
                    arreglo[j], arreglo[j+1] = arreglo[j+1], arreglo[j]
            elif criterio == "id": 
                if arreglo[j].id > arreglo[j+1].id:
                    arreglo[j], arreglo[j+1] = arreglo[j+1], arreglo[j]

def seleccion(arreglo, criterio):
    n = len(arreglo)
    for i in range(n):
        indice_obj = i
        for j in range(i+1, n):
            if criterio == "precio": 
                if arreglo[j].precio < arreglo[indice_obj].precio:
                    indice_obj = j
            elif criterio == "calificacion": 
                if arreglo[j].calificacionPromedio > arreglo[indice_obj].calificacionPromedio:
                    indice_obj = j
        arreglo[i], arreglo[indice_obj] = arreglo[indice_obj], arreglo[i]

def insercion(arreglo, criterio):
    for i in range(1, len(arreglo)):
        clave = arreglo[i]
        j = i - 1
        if criterio == "precio": 
            while j >= 0 and clave.precio < arreglo[j].precio:
                arreglo[j + 1] = arreglo[j]
                j -= 1
        elif criterio == "calificacion": 
            while j >= 0 and clave.calificacionPromedio > arreglo[j].calificacionPromedio:
                arreglo[j + 1] = arreglo[j]
                j -= 1
        arreglo[j + 1] = clave

# ==========================================
# PARTE 3: ALGORITMOS DE BÚSQUEDA
# ==========================================

def busqueda_binaria_id(arreglo, id_buscar):
    inicio = 0
    fin = len(arreglo) - 1
    while inicio <= fin:
        medio = (inicio + fin) // 2
        if arreglo[medio].id == id_buscar:
            return arreglo[medio]
        elif arreglo[medio].id < id_buscar:
            inicio = medio + 1
        else:
            fin = medio - 1
    return None

def busqueda_lineal_nombre(arreglo, subcadena):
    resultados = []
    subcadena = subcadena.lower()
    for prod in arreglo:
        if subcadena in prod.nombre.lower():
            resultados.append(prod)
    return resultados

# ==========================================
# MEDICIÓN DE TIEMPOS (EJECUCIÓN)
# ==========================================
if __name__ == "__main__":
    lista_original = generar_productos()

    print("--- PARTE 2: MEDICIÓN DE ORDENAMIENTO (Catálogo Personalizado) ---")
    
    # Pruebas por Precio (Ascendente)
    l1, l2, l3 = copy.deepcopy(lista_original), copy.deepcopy(lista_original), copy.deepcopy(lista_original)
    
    t0 = time.perf_counter()
    burbuja(l1, "precio")
    t_burbuja_p = time.perf_counter() - t0

    t0 = time.perf_counter()
    seleccion(l2, "precio")
    t_seleccion_p = time.perf_counter() - t0

    t0 = time.perf_counter()
    insercion(l3, "precio")
    t_insercion_p = time.perf_counter() - t0

    # Pruebas por Calificación (Descendente)
    l4, l5, l6 = copy.deepcopy(lista_original), copy.deepcopy(lista_original), copy.deepcopy(lista_original)
    
    t0 = time.perf_counter()
    burbuja(l4, "calificacion")
    t_burbuja_c = time.perf_counter() - t0

    t0 = time.perf_counter()
    seleccion(l5, "calificacion")
    t_seleccion_c = time.perf_counter() - t0

    t0 = time.perf_counter()
    insercion(l6, "calificacion")
    t_insercion_c = time.perf_counter() - t0

    print("\nCriterio: PRECIO (Ascendente)")
    print(f"Burbuja: {t_burbuja_p:.6f} s | Selección: {t_seleccion_p:.6f} s | Inserción: {t_insercion_p:.6f} s")
    print("\nCriterio: CALIFICACIÓN (Descendente)")
    print(f"Burbuja: {t_burbuja_c:.6f} s | Selección: {t_seleccion_c:.6f} s | Inserción: {t_insercion_c:.6f} s")

    print("\n--- PARTE 3: MEDICIÓN DE BÚSQUEDA ---")
    burbuja(lista_original, "id") # Ordenar para la binaria
    
    ids_buscar = [1,2,3,4,5,6,7,8,9,10, 100,101,102,103,104,105,106,107,108,109]
    t0 = time.perf_counter()
    for idx in ids_buscar:
        busqueda_binaria_id(lista_original, idx)
    t_binaria = time.perf_counter() - t0
    
    # Subcadenas adaptadas al nuevo catálogo
    nombres_buscar = ["macbook", "subaru", "pizza", "taekwondo", "iphone", "python", "vivobook", "32gb", "nfc", "mochila", 
                      "carro", "avion", "manzana", "perro", "gato", "pelota", "zapato", "reloj", "lentes", "xyz"]
    t0 = time.perf_counter()
    for nom in nombres_buscar:
        busqueda_lineal_nombre(lista_original, nom)
    t_lineal = time.perf_counter() - t0

    print(f"Búsqueda Binaria (20 IDs): {t_binaria:.6f} s")
    print(f"Búsqueda Lineal (20 subcadenas): {t_lineal:.6f} s")