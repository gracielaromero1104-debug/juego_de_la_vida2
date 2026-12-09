# Juego de la Vida · Conway

Este proyecto consiste en el desarrollo de una aplicación interactiva del Juego de la Vida de Conway, un modelo matemático que simula la evolución de células mediante un conjunto de reglas. 
Anteriormente había realizado este proyecto desde cero. En esta ocasión, volvi a desarrollarlo utilizando Claude como herramienta de apoyo, con el propósito de mejorar su funcionamiento, organizar el código y agregar nuevas características. 
Fue desarrollado en Visual Studio Code utilizando Python y Streamlit, además de HTML, CSS y JavaScript para la parte visual e interactiva.

![Vista previa de la aplicación](docs/preview.png)

## Objetivo 

Desarrollar una aplicación interactiva del Juego de la Vida de Conway, utilizando herramientas de programación e inteligencia artificial como apoyo para su elaboración y funcionamiento. 

## Características

La aplicación cuenta con diferentes herramientas que permiten interactuar con el juego:
- Tablero de 40 × 40 editable: haz clic para alternar una célula o arrastra para
  pintar de forma continua.
- Controles de **Iniciar**, **Pausar**, **Paso**, **Limpiar** y **Aleatorio**.
- Velocidad ajustable de 1 a 20 generaciones por segundo. La app agrupa pasos
  cuando la latencia de Streamlit lo requiere para mantener el ritmo real.
- 16 patrones clásicos agrupados en osciladores, naves, estructuras estables,
  semillas y cañones. Incluye el planeador, el púlsar y el cañón de Gosper.
- Cinco paletas de color y tres estilos de célula, con una interfaz adaptable a
  computadora y móvil.
- Se detiene automáticamente cuando el universo se extingue o llega a un estado
  estable.
- Sin dependencias de frontend ni proceso de compilación: el tablero es un
  componente personalizado de Streamlit con HTML, CSS y JavaScript nativos.

## Funcionamiento del programa

 Funciona mediante una cuadrícula formada por células que pueden encontrarse en dos estados: vivas o muertas.
 La simulación se basa en cuatro reglas principales:
 1. Una célula viva con menos de dos células vecinas vivas muere por aislamiento.
 2. Una célula viva con dos o tres vecinas vivas continúa viva.
 3. Una célula viva con más de tres vecinas vivas muere por sobrepoblación.
 4. Una célula muerta con exactamente tres vecinas vivas se convierte en una célula viva.
 Estas reglas se aplican en cada generación, tomando en cuenta las ocho posiciones que rodean a cada célula.

 El programa permite modificar manualmente el tablero, seleccionar patrones o generar células aleatoriamente. Al iniciar la simulación, las reglas se aplican automáticamente y se puede observar cómo cambia la población de células con el paso del tiempo.

## Instalación y Ejecución 
Para ejecutar el proyecto de manera local es necesario contar con Python 3.10 o una versión superior.

### Descargar el proyecto
Descargar el repositorio desde GitHub o clonarlo utilizando el siguiente comando:

git clone URL_DEL_REPOSITORIO

### Abrir el proyecto
Abrir la carpeta descargada desde Visual Studio Code.

### Crear un entorno virtual 
python -m venv .venv

### Activar el entorno virtual 
En Windows:
.venv\Scripts\Activate.ps1

### Instalar dependencias 
pip install -r requirements.txt

El archivo requirements.txt contiene la dependencia principal del proyecto:

streamlit>=1.50,<2.0.0

### Ejecutar la aplicación 
streamlit run app.py

Al ejecutar el comando, Streamlit iniciará el servidor. Abrir la siguiente dirección en el navegador para utilizar la aplicación:

http://localhost:5000

Nota: El proyecto utiliza una configuración personalizada de Streamlit, establecida en el archivo .streamlit/config.toml, donde se define el puerto 5000.

## ¿Cómo utilizar la aplicación?
Una vez iniciada la aplicación, se mostrará el tablero principal con las células y los controles disponibles.

Para utilizarlo se pueden realizar las siguientes acciones:

1. Seleccionar las células directamente en el tablero mediante clic o arrastrando el cursor.
2. Presionar Iniciar para comenzar la simulación.
3. Utilizar Pausar para detener temporalmente la evolución.
4. Presionar Paso para avanzar una generación a la vez.
5. Utilizar Limpiar para borrar todas las células del tablero.
6. Seleccionar Aleatorio para generar una nueva distribución de células.
7. Elegir alguno de los patrones disponibles para observar su comportamiento.
8. Modificar la velocidad y la apariencia visual de la simulación.

## Patrones incluidos
El programa cuenta con 16 patrones predeterminados

| Categoría | Figuras |
| --- | --- |
| Osciladores | Parpadeo, Sapo, Faro, Púlsar, Pentadecátlon |
| Naves | Planeador, Nave ligera (LWSS) |
| Estáticas | Bloque, Colmena, Pan, Bote, Tina |
| Semillas | R-pentomino, Bellota, Duro de matar |
| Cañones | Cañón de Gosper |

## Estructura del proyecto

```text
.
├── app.py                     # Punto de entrada y composición de la app
├── juego_vida/
│   ├── board.py               # Tablero inmutable y reglas B3/S23
│   ├── patterns.py            # Catálogo de figuras y escena inicial
│   ├── state.py               # Session state, acciones y eventos del canvas
│   ├── component.py           # Puente Python ↔ componente de Streamlit
│   ├── themes.py              # Paletas y estilos de célula
│   └── ui.py                  # Header, tarjetas, miniaturas y CSS
├── frontend/
│   └── index.html             # Canvas interactivo y reloj de simulación
├── tests/                     # Pruebas unitarias del motor y los patrones
├── docs/preview.png           # Captura para este README
├── .replit                    # Arranque y puertos para Replit
├── .streamlit/config.toml     # Tema oscuro y configuración del servidor
├── requirements.txt
└── README.md
```

## Publicar en GitHub

El proyecto está preparado para un historial de commits limpio. Si partes de
una carpeta sin Git:

```bash
git init
git branch -M main

# 1. Configuración del proyecto
git add .gitignore requirements.txt .streamlit/config.toml .replit
git commit -m "chore: configura el proyecto para Streamlit y Replit"

# 2. Motor y patrones
git add juego_vida/__init__.py juego_vida/board.py juego_vida/patterns.py tests/
git commit -m "feat: agrega el motor de Conway y los patrones clásicos"

# 3. Tablero y presentación
git add juego_vida/themes.py juego_vida/component.py juego_vida/ui.py frontend/
git commit -m "feat: agrega el tablero interactivo y la interfaz visual"

# 4. Integración de la app
git add juego_vida/state.py app.py
git commit -m "feat: integra controles, estado y simulación en Streamlit"

# 5. Documentación
git add README.md docs/preview.png
git commit -m "docs: documenta uso, arquitectura y despliegue"

git remote add origin https://github.com/TU-USUARIO/juego-de-la-vida.git
git push -u origin main
```

Crea el repositorio remoto **vacío** (sin README ni licencia) para evitar
conflictos en el primer `push`.