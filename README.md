# 📊 Sistema de Análisis Estadístico

## Descripción

Sistema web desarrollado con Django y Python que permite analizar conjuntos de datos mediante el cálculo automático de medidas estadísticas y la generación de representaciones gráficas.

## Características

### 1. Ingreso de Datos
- ✅ Ingreso manual de datos (separados por comas, espacios, etc.)
- ✅ Carga de archivos CSV
- ✅ Carga de archivos TXT
- ✅ Detección automática del tipo de datos (cualitativos o cuantitativos)

### 2. Procesamiento y Análisis
- ✅ **Tabla de frecuencias**: Frecuencia absoluta, relativa y porcentual
- ✅ **Medidas de tendencia central**:
  - Media (promedio)
  - Mediana
  - Moda
- ✅ **Medidas de dispersión**:
  - Rango
  - Desviación estándar
  - Varianza

### 3. Visualización
- ✅ Histogramas para datos cuantitativos
- ✅ Gráficos de barras para datos cualitativos
- ✅ Gráficos circulares para datos cualitativos con pocos valores

### 4. Interfaz Web
- ✅ Interfaz moderna y responsive
- ✅ Nombre del equipo y descripción del funcionamiento
- ✅ Ejemplos de entrada y salida de datos

## Instalación

### Requisitos
- Python 3.8 o superior
- pip (gestor de paquetes de Python)

### Pasos

1. **Clonar o descargar el proyecto**

2. **Crear un entorno virtual (recomendado)**
```bash
python -m venv venv
```

3. **Activar el entorno virtual**
   - En Windows:
   ```bash
   venv\Scripts\activate
   ```
   - En Linux/Mac:
   ```bash
   source venv/bin/activate
   ```

4. **Instalar dependencias**
```bash
pip install -r requirements.txt
```

5. **Realizar migraciones de la base de datos**
```bash
python manage.py migrate
```

6. **Crear un superusuario (opcional, para acceder al admin)**
```bash
python manage.py createsuperuser
```

7. **Ejecutar el servidor de desarrollo**
```bash
python manage.py runserver
```

8. **Abrir en el navegador**
   - Ir a: `http://127.0.0.1:8000/`

## Uso

### Ingreso Manual de Datos

1. En la página principal, ingrese los datos en el campo de texto.
2. Los datos pueden estar separados por:
   - Comas: `85, 90, 78, 92, 88`
   - Saltos de línea
   - Espacios
   - Tabuladores

**Ejemplo de datos cuantitativos:**
```
85, 90, 78, 92, 88, 85, 91, 87, 89, 86, 90, 88, 85, 92, 89
```

**Ejemplo de datos cualitativos:**
```
Rojo, Azul, Verde, Rojo, Azul, Amarillo, Verde, Rojo, Azul
```

### Carga de Archivos

1. Haga clic en "Seleccionar archivo"
2. Elija un archivo `.csv` o `.txt`
3. El sistema procesará automáticamente los datos

**Formato de archivo CSV:**
```csv
85
90
78
92
88
```

**Formato de archivo TXT:**
```
85, 90, 78, 92, 88
```

### Ver Ejemplo

Haga clic en "Ver Ejemplo" en el menú de navegación para ver un análisis completo con datos de ejemplo.

## Estructura del Proyecto

```
estadistica/
├── estadistica_project/      # Configuración del proyecto Django
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── analisis_estadistico/     # Aplicación principal
│   ├── models.py             # Modelos de datos
│   ├── views.py              # Vistas (lógica de negocio)
│   ├── urls.py               # URLs de la aplicación
│   ├── utils.py              # Utilidades (cálculos estadísticos)
│   ├── graficos.py           # Generación de gráficos
│   ├── admin.py              # Configuración del admin
│   └── templates/            # Plantillas HTML
│       └── analisis_estadistico/
│           ├── base.html
│           ├── index.html
│           └── resultados.html
├── manage.py
├── requirements.txt
└── README.md
```

## Tecnologías Utilizadas

- **Django 4.2.7**: Framework web de Python
- **Pandas 2.1.3**: Procesamiento de datos
- **NumPy 1.26.2**: Cálculos numéricos
- **Matplotlib 3.8.2**: Generación de gráficos
- **Pillow 10.1.0**: Procesamiento de imágenes

## Ejemplo de Salida

### Para Datos Cuantitativos:
- Tabla de frecuencias completa
- Media: 87.8
- Mediana: 88.0
- Moda: 85.0
- Rango: 14.0
- Desviación estándar: 4.2
- Varianza: 17.6
- Histograma de frecuencias

### Para Datos Cualitativos:
- Tabla de frecuencias completa
- Gráfico de barras o circular
- (Las medidas de tendencia central y dispersión no se calculan)

## Autor

Diego Armando De Luque Castillo

## Licencia

Este proyecto es de uso educativo.



