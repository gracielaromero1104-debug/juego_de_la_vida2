# Juego de la Vida · Conway

Una reinterpretación visual e interactiva del autómata celular de John Conway.
El tablero se dibuja con un canvas fluido, pero **todas las reglas de evolución
se calculan en Python** con Streamlit.

![Vista previa de la aplicación](docs/preview.png)

## Características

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

## Inicio rápido

### Localmente

Requiere Python 3.10 o superior (se recomienda 3.11).

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

En macOS o Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

Abre **http://localhost:5000**. El puerto y la dirección están definidos en
`.streamlit/config.toml`.

### Replit

1. Importa el repositorio en Replit (**Create Repl → Import from GitHub**) o
   sube el proyecto como un Repl de Python.
2. Replit instala `requirements.txt`. Si hace falta, ejecuta en la Shell:
   ```bash
   pip install -r requirements.txt
   ```
3. Pulsa **Run**. El archivo `.replit` inicia Streamlit en `0.0.0.0:5000` y
   redirige el puerto local `5000` al puerto público `80`.
4. Si la vista previa no aparece, revisa que la app esté escuchando en el puerto
   5000 y que la sección `[[ports]]` de `.replit` siga presente.

> La configuración deja `enableCORS` y `enableXsrfProtection` desactivados para
> evitar problemas con el proxy de Replit. Este proyecto no maneja datos
> sensibles ni autenticación.

## Cómo jugar

| Acción | Resultado |
| --- | --- |
| Clic o arrastre sobre el tablero | Alterna células vivas y muertas |
| **Iniciar** | Comienza la evolución automática |
| **Pausar** | Detiene el reloj sin borrar el estado |
| **Paso** | Avanza exactamente una generación |
| **Limpiar** | Vacía el tablero y reinicia el contador |
| **Aleatorio** | Genera una población aleatoria al 24 % |
| **Cargar figura** | Coloca el patrón seleccionado en el centro |

Consejo: pulsa **Pausar**, dibuja un patrón y luego usa **Paso** para observar
cómo cambia célula por célula.

## Patrones incluidos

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

### Arquitectura en dos capas

1. **Python** es la fuente de verdad del juego. `Board` es inmutable y aplica
   las reglas de Conway; los patrones se definen como arte ASCII en
   `patterns.py`.
2. **El canvas** sólo dibuja y edita la matriz. Mientras el juego está activo,
   envía señales de reloj al componente de Streamlit; Python calcula la
   siguiente generación y la devuelve al navegador. El componente agrupa
   generaciones cuando la velocidad supera la latencia de la conexión.

## Pruebas

El proyecto usa `unittest` de la biblioteca estándar, sin dependencias extra:

```bash
python -m unittest discover -s tests -v
```

Las pruebas cubren estabilidad, osciladores, desplazamiento del planeador y la
nave ligera, bordes toroidales, validación de tableros y el catálogo de patrones.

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

## Referencias

- [Replit · Project configuration](https://docs.replit.com/features/project-setup/configuration)
- [Replit · Ports](https://docs.replit.com/features/project-setup/ports)
- [Conway's Game of Life · LifeWiki](https://conwaylife.com/wiki/Conway%27s_Game_of_Life)
