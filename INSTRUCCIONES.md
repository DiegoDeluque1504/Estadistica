# 📋 Instrucciones de Instalación y Uso

## Instalación Rápida

### Paso 1: Instalar dependencias
```bash
pip install -r requirements.txt
```

### Paso 2: Configurar la base de datos
```bash
python manage.py migrate
```

### Paso 3: Ejecutar el servidor
```bash
python manage.py runserver
```

### Paso 4: Abrir en el navegador
Navegar a: `http://127.0.0.1:8000/`

## Uso del Sistema

### Opción 1: Ingreso Manual

1. En la página principal, escriba los datos en el campo de texto.
2. Ejemplos:
   - **Cuantitativos**: `85, 90, 78, 92, 88, 85, 91, 87, 89, 86`
   - **Cualitativos**: `Rojo, Azul, Verde, Rojo, Azul, Amarillo`
3. Seleccione el separador si es necesario.
4. Haga clic en "Analizar Datos".

### Opción 2: Cargar Archivo

1. Haga clic en "Seleccionar archivo".
2. Elija un archivo `.csv` o `.txt` de la carpeta `ejemplos/`.
3. El sistema procesará automáticamente los datos.
4. Haga clic en "Analizar Datos".

### Ver Ejemplo Pre-cargado

1. Haga clic en "Ver Ejemplo" en el menú de navegación.
2. Se mostrará un análisis completo con datos de ejemplo.

## Archivos de Ejemplo

En la carpeta `ejemplos/` encontrará:
- `datos_cuantitativos.csv`: Datos numéricos de ejemplo
- `datos_cualitativos.txt`: Datos de texto de ejemplo
- `datos_notas.csv`: Calificaciones de ejemplo

## Solución de Problemas

### Error: "No module named 'django'"
**Solución**: Instale las dependencias con `pip install -r requirements.txt`

### Error: "No such table"
**Solución**: Ejecute `python manage.py migrate`

### El gráfico no se muestra
**Solución**: Asegúrese de que matplotlib esté instalado correctamente.

## Características Implementadas

✅ Ingreso manual de datos
✅ Carga de archivos CSV y TXT
✅ Detección automática de tipo de datos
✅ Tabla de frecuencias completa
✅ Medidas de tendencia central (media, mediana, moda)
✅ Medidas de dispersión (rango, desviación estándar, varianza)
✅ Visualizaciones gráficas (histogramas, barras, circulares)
✅ Interfaz web moderna y responsive



