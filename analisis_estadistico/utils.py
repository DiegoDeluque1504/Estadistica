import pandas as pd
import numpy as np
from collections import Counter
import re


def detectar_tipo_datos(datos):
    """
    Detecta si los datos son cualitativos o cuantitativos.
    """
    if not datos:
        return 'cualitativo'
    
    # Intentar convertir a numérico
    numericos = 0
    total = 0
    
    for valor in datos:
        if valor and str(valor).strip():
            total += 1
            try:
                float(str(valor).strip())
                numericos += 1
            except (ValueError, TypeError):
                pass
    
    # Si más del 80% son numéricos, es cuantitativo
    if total > 0 and (numericos / total) >= 0.8:
        return 'cuantitativo'
    else:
        return 'cualitativo'


def procesar_datos_entrada(datos_texto, separador=','):
    """
    Procesa los datos de entrada y los convierte en una lista.
    """
    if not datos_texto:
        return []
    
    # Dividir por líneas primero
    lineas = datos_texto.strip().split('\n')
    datos = []
    
    for linea in lineas:
        if separador in linea:
            # Si hay separador, dividir por separador
            valores = [v.strip() for v in linea.split(separador) if v.strip()]
            datos.extend(valores)
        else:
            # Si no hay separador, usar la línea completa
            if linea.strip():
                datos.append(linea.strip())
    
    return datos


def calcular_tabla_frecuencias(datos, tipo_datos):
    """
    Calcula la tabla de frecuencias.
    """
    if not datos:
        return []
    
    contador = Counter(datos)
    total = len(datos)
    
    tabla = []
    for valor, frecuencia in contador.most_common():
        frecuencia_relativa = frecuencia / total
        frecuencia_porcentual = frecuencia_relativa * 100
        
        tabla.append({
            'valor': valor,
            'frecuencia_absoluta': frecuencia,
            'frecuencia_relativa': round(frecuencia_relativa, 4),
            'frecuencia_porcentual': round(frecuencia_porcentual, 2),
        })
    
    # Ordenar por valor si es cuantitativo
    if tipo_datos == 'cuantitativo':
        try:
            tabla.sort(key=lambda x: float(x['valor']))
        except (ValueError, TypeError):
            pass
    
    return tabla


def calcular_medidas_centrales(datos, tipo_datos):
    """
    Calcula las medidas de tendencia central.
    """
    if tipo_datos != 'cuantitativo':
        return {
            'media': None,
            'mediana': None,
            'moda': None,
        }
    
    try:
        datos_numericos = [float(d) for d in datos]
    except (ValueError, TypeError):
        return {
            'media': None,
            'mediana': None,
            'moda': None,
        }
    
    if not datos_numericos:
        return {
            'media': None,
            'mediana': None,
            'moda': None,
        }
    
    # Media
    media = np.mean(datos_numericos)
    
    # Mediana
    mediana = np.median(datos_numericos)
    
    # Moda
    contador = Counter(datos_numericos)
    moda_valores = contador.most_common(1)
    moda = moda_valores[0][0] if moda_valores else None
    
    return {
        'media': round(media, 4),
        'mediana': round(mediana, 4),
        'moda': round(moda, 4) if moda else None,
    }


def calcular_medidas_dispersion(datos, tipo_datos):
    """
    Calcula las medidas de dispersión.
    """
    if tipo_datos != 'cuantitativo':
        return {
            'rango': None,
            'desviacion_estandar': None,
            'varianza': None,
        }
    
    try:
        datos_numericos = [float(d) for d in datos]
    except (ValueError, TypeError):
        return {
            'rango': None,
            'desviacion_estandar': None,
            'varianza': None,
        }
    
    if not datos_numericos or len(datos_numericos) < 2:
        return {
            'rango': None,
            'desviacion_estandar': None,
            'varianza': None,
        }
    
    # Rango
    rango = max(datos_numericos) - min(datos_numericos)
    
    # Desviación estándar
    desviacion_estandar = np.std(datos_numericos, ddof=0)
    
    # Varianza
    varianza = np.var(datos_numericos, ddof=0)
    
    return {
        'rango': round(rango, 4),
        'desviacion_estandar': round(desviacion_estandar, 4),
        'varianza': round(varianza, 4),
    }


def procesar_archivo_csv(archivo):
    """
    Procesa un archivo CSV y extrae los datos.
    """
    try:
        # Intentar leer como CSV
        df = pd.read_csv(archivo)
        
        # Tomar la primera columna o todas las columnas
        if len(df.columns) == 1:
            datos = df.iloc[:, 0].dropna().tolist()
        else:
            # Si hay múltiples columnas, usar la primera
            datos = df.iloc[:, 0].dropna().tolist()
        
        # Convertir a string y limpiar
        datos = [str(d).strip() for d in datos if str(d).strip()]
        
        return datos
    except Exception as e:
        raise Exception(f"Error al procesar archivo CSV: {str(e)}")


def procesar_archivo_txt(archivo):
    """
    Procesa un archivo TXT y extrae los datos.
    """
    try:
        contenido = archivo.read()
        if isinstance(contenido, bytes):
            contenido = contenido.decode('utf-8')
        
        # Dividir por líneas
        lineas = contenido.strip().split('\n')
        datos = []
        
        for linea in lineas:
            linea = linea.strip()
            if not linea:
                continue
            
            # Intentar dividir por comas, espacios o tabs
            if ',' in linea:
                valores = [v.strip() for v in linea.split(',') if v.strip()]
                datos.extend(valores)
            elif '\t' in linea:
                valores = [v.strip() for v in linea.split('\t') if v.strip()]
                datos.extend(valores)
            elif ' ' in linea:
                valores = [v.strip() for v in linea.split() if v.strip()]
                datos.extend(valores)
            else:
                datos.append(linea)
        
        return datos
    except Exception as e:
        raise Exception(f"Error al procesar archivo TXT: {str(e)}")



