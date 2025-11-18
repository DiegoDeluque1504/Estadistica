import matplotlib
matplotlib.use('Agg')  # Usar backend sin GUI
import matplotlib.pyplot as plt
import numpy as np
from collections import Counter
import base64
import io


def generar_grafico(datos, tipo_datos):
    """
    Genera un gráfico según el tipo de datos y lo convierte a base64.
    """
    plt.figure(figsize=(10, 6))
    
    if tipo_datos == 'cuantitativo':
        # Histograma para datos cuantitativos
        try:
            datos_numericos = [float(d) for d in datos]
            plt.hist(datos_numericos, bins=min(20, len(set(datos_numericos))), 
                    edgecolor='black', alpha=0.7, color='steelblue')
            plt.xlabel('Valores', fontsize=12)
            plt.ylabel('Frecuencia', fontsize=12)
            plt.title('Histograma de Frecuencias', fontsize=14, fontweight='bold')
            plt.grid(axis='y', alpha=0.3)
        except (ValueError, TypeError):
            # Si falla, usar gráfico de barras
            contador = Counter(datos)
            valores = list(contador.keys())[:20]  # Limitar a 20 valores
            frecuencias = [contador[v] for v in valores]
            plt.bar(range(len(valores)), frecuencias, color='steelblue', edgecolor='black')
            plt.xlabel('Valores', fontsize=12)
            plt.ylabel('Frecuencia', fontsize=12)
            plt.title('Gráfico de Barras', fontsize=14, fontweight='bold')
            plt.xticks(range(len(valores)), valores, rotation=45, ha='right')
            plt.grid(axis='y', alpha=0.3)
    else:
        # Gráfico de barras o circular para datos cualitativos
        contador = Counter(datos)
        valores = list(contador.keys())[:15]  # Limitar a 15 valores
        frecuencias = [contador[v] for v in valores]
        
        # Usar gráfico circular si hay pocos valores, sino barras
        if len(valores) <= 8:
            plt.pie(frecuencias, labels=valores, autopct='%1.1f%%', 
                   startangle=90, colors=plt.cm.Set3.colors)
            plt.title('Gráfico Circular de Frecuencias', fontsize=14, fontweight='bold')
        else:
            plt.barh(range(len(valores)), frecuencias, color='steelblue', edgecolor='black')
            plt.xlabel('Frecuencia', fontsize=12)
            plt.ylabel('Valores', fontsize=12)
            plt.title('Gráfico de Barras Horizontal', fontsize=14, fontweight='bold')
            plt.yticks(range(len(valores)), valores)
            plt.grid(axis='x', alpha=0.3)
    
    plt.tight_layout()
    
    # Convertir a base64
    buffer = io.BytesIO()
    plt.savefig(buffer, format='png', dpi=100, bbox_inches='tight')
    buffer.seek(0)
    imagen_base64 = base64.b64encode(buffer.read()).decode('utf-8')
    plt.close()
    
    return imagen_base64



