import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import norm

# Configuración de la línea de producción
config = {
    "3/16": {"nominal": 0.1875, "tolerancia": 0.005},
    "5/16": {"nominal": 0.3125, "tolerancia": 0.007}
}

def analizar_calidad(tipo, n_muestras=1000):   #numerp de la muestra
    if tipo not in config:
        print(f"Error: El tipo '{tipo}' no está en la configuración.")
        return

    nom = config[tipo]["nominal"]
    tol = config[tipo]["tolerancia"]
    
    # 1. Simulación de datos
    datos = np.random.normal(loc=nom, scale=tol/3, size=n_muestras)
    
    # 2. Cálculo de métricas
    media_real = np.mean(datos)
    desviacion_std = np.std(datos)
    fuera_limites = np.sum((datos < nom - tol) | (datos > nom + tol))
    porcentaje_error = (fuera_limites / n_muestras) * 100
    
    # 3. Visualización
    plt.figure(figsize=(10, 5))
    plt.hist(datos, bins=30, density=True, alpha=0.5, color='skyblue', label='Muestras')
    x = np.linspace(nom - 4*tol, nom + 4*tol, 100)
    plt.plot(x, norm.pdf(x, media_real, desviacion_std), 'r-', lw=2, label='Campana de Gauss')
    plt.axvline(nom - tol, color='red', linestyle='--', label='LSL (Límite Inferior)')
    plt.axvline(nom + tol, color='red', linestyle='--', label='USL (Límite Superior)')
    plt.axvline(nom, color='green', linestyle='-', label='Nominal')
    plt.title(f"Control de Calidad: Remaches {tipo}")
    plt.legend()
    plt.show()

    # 4. REPORTE DE CONCLUSIONES POR CONSOLA
    print("="*50)
    print(f"REPORTE DE CONTROL DE CALIDAD - TIPO: {tipo}")
    print("="*50)
    print(f"Estadísticos base:")
    print(f"  > Valor Nominal:   {nom:.4f}''")
    print(f"  > Media Obtenida:  {media_real:.4f}''")
    print(f"  > Desviación Std:  {desviacion_std:.5f}''")
    print(f"  > Piezas Defectuosas: {fuera_limites} ({porcentaje_error:.2f}%)")
    print("-"*50)
    
    print("CONCLUSIONES DEL ANÁLISIS:")
    
    # Lógica de diagnóstico
    conclusiones = []
    
    # A. Evaluación del centrado
    sesgo = media_real - nom
    if abs(sesgo) > (tol * 0.1): # Si se desvía más del 10% de la tolerancia
        direccion = "superior" if sesgo > 0 else "inferior"
        conclusiones.append(f"[*] ALERTA DE DESCENTRADO: La media está desplazada hacia el límite {direccion}.")
    else:
        conclusiones.append("[+] PROCESO CENTRADO: La media real está muy cerca del objetivo nominal.")

    # B. Evaluación de la capacidad (dispersión)
    if porcentaje_error > 1.0:
        conclusiones.append("[!] ALTA VARIABILIDAD: El proceso está generando demasiados residuos. Revisar calibración.")
    elif porcentaje_error > 0:
        conclusiones.append("[?] PRECAUCIÓN: Existen defectos marginales. El proceso está al límite de su capacidad.")
    else:
        conclusiones.append("[+] EXCELENTE PRECISIÓN: Todas las piezas están dentro de los límites de ingeniería.")

    # Imprimir conclusiones
    for idx, conc in enumerate(conclusiones, 1):
        print(f"{idx}. {conc}")
    
    print("="*50)

# Ejecutar
analizar_calidad("3/16")