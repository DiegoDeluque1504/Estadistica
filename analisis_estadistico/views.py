from django.shortcuts import render, redirect
from .utils import (
    detectar_tipo_datos,
    procesar_datos_entrada,
    calcular_tabla_frecuencias,
    calcular_medidas_centrales,
    calcular_medidas_dispersion,
    procesar_archivo_csv,
    procesar_archivo_txt,
)
from .graficos import generar_grafico


def index(request):
    """
    Página principal con formulario para ingresar datos.
    """
    return render(request, 'analisis_estadistico/index.html')


def analizar(request):
    """
    Procesa los datos y genera el análisis estadístico.
    """
    if request.method == 'POST':
        datos_texto = request.POST.get('datos', '')
        archivo = request.FILES.get('archivo', None)
        
        # Procesar datos
        if archivo:
            # Procesar archivo
            nombre_archivo = archivo.name.lower()
            if nombre_archivo.endswith('.csv'):
                try:
                    datos = procesar_archivo_csv(archivo)
                except Exception as e:
                    return render(request, 'analisis_estadistico/index.html', {
                        'error': str(e)
                    })
            elif nombre_archivo.endswith('.txt'):
                try:
                    datos = procesar_archivo_txt(archivo)
                except Exception as e:
                    return render(request, 'analisis_estadistico/index.html', {
                        'error': str(e)
                    })
            else:
                return render(request, 'analisis_estadistico/index.html', {
                    'error': 'Formato de archivo no soportado. Use .csv o .txt'
                })
        else:
            # Procesar datos manuales
            separador = request.POST.get('separador', ',')
            datos = procesar_datos_entrada(datos_texto, separador)
        
        if not datos:
            return render(request, 'analisis_estadistico/index.html', {
                'error': 'No se encontraron datos para analizar'
            })
        
        # Detectar tipo de datos
        tipo_datos = detectar_tipo_datos(datos)
        
        # Calcular estadísticas
        tabla_frecuencias = calcular_tabla_frecuencias(datos, tipo_datos)
        medidas_centrales = calcular_medidas_centrales(datos, tipo_datos)
        medidas_dispersion = calcular_medidas_dispersion(datos, tipo_datos)
        
        # Generar gráfico
        grafico_base64 = generar_grafico(datos, tipo_datos)
        
        contexto = {
            'datos_originales': datos[:20],  # Mostrar primeros 20
            'total_datos': len(datos),
            'tipo_datos': tipo_datos,
            'tabla_frecuencias': tabla_frecuencias,
            'medidas_centrales': medidas_centrales,
            'medidas_dispersion': medidas_dispersion,
            'grafico': grafico_base64,
        }
        
        return render(request, 'analisis_estadistico/resultados.html', contexto)
    
    return redirect('index')


def ejemplo(request):
    """
    Muestra un ejemplo de entrada y salida.
    """
    # Datos de ejemplo cuantitativos
    datos_ejemplo_cuantitativos = [85, 90, 78, 92, 88, 85, 91, 87, 89, 86, 90, 88, 85, 92, 89]
    
    tipo_datos = 'cuantitativo'
    tabla_frecuencias = calcular_tabla_frecuencias(datos_ejemplo_cuantitativos, tipo_datos)
    medidas_centrales = calcular_medidas_centrales(datos_ejemplo_cuantitativos, tipo_datos)
    medidas_dispersion = calcular_medidas_dispersion(datos_ejemplo_cuantitativos, tipo_datos)
    grafico_base64 = generar_grafico(datos_ejemplo_cuantitativos, tipo_datos)
    
    contexto = {
        'datos_originales': datos_ejemplo_cuantitativos,
        'total_datos': len(datos_ejemplo_cuantitativos),
        'tipo_datos': tipo_datos,
        'tabla_frecuencias': tabla_frecuencias,
        'medidas_centrales': medidas_centrales,
        'medidas_dispersion': medidas_dispersion,
        'grafico': grafico_base64,
        'es_ejemplo': True,
    }
    
    return render(request, 'analisis_estadistico/resultados.html', contexto)

