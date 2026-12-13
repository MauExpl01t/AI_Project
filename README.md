# AI_Project · Sistema de recomendación con GitHub Copilot

**Asignatura:** Tendencias de Inteligencia Artificial Aplicada (ETVI02) · INACAP Sede Santiago Sur
**Actividad formativa:** GitHub Copilot (Unidad 3, semana 8)
**Estudiante:** Mauricio Alejandro Maluenda Cuello · Ingeniería en Ciberseguridad

## Objetivo

Explorar una tendencia emergente de la IA, los **asistentes de programación**, usando GitHub Copilot
para generar el código inicial de un sistema de recomendación de productos en Python, y documentar el
proceso completo con Git y GitHub.

## Contenido del repositorio

| Archivo | Para qué sirve |
|---|---|
| `recommendation_system.py` | Código generado con GitHub Copilot: entrena un modelo KNN y recomienda una categoría de producto |
| `products.csv` | Datos de ejemplo: 120 productos con 3 características y su categoría |
| `capturas/` | Capturas de pantalla de cada paso |
| `README.md` | Esta documentación |

### Datos (`products.csv`)

| Columna | Significado |
|---|---|
| `feature1` | Precio del producto (miles de pesos) |
| `feature2` | Valoración promedio de los clientes (1 a 5) |
| `feature3` | Compras del último mes |
| `label` | Categoría a recomendar: `electronica`, `hogar` o `deporte` |

## Proceso seguido

### 1. Cuenta de GitHub y acceso a Copilot
Ingresé a github.com con mi cuenta **MauExpl01t**. Desde el botón **+** elegí *New repository*. Copilot quedó disponible en Visual Studio Code al iniciar sesión con esta misma cuenta.

![Cuenta de GitHub y menú New repository](capturas/01_cuenta_github.png)

### 2. Creación del repositorio
Creé el repositorio `AI_Project` con la opción *New*, lo dejé **público** y lo inicialicé con
un archivo README y un `.gitignore` de Python.

![Crear repositorio](capturas/02_crear_repositorio.png)

### 3. Clonar el repositorio y abrirlo en Visual Studio Code
Cloné el repositorio en el Escritorio, agregué `products.csv` y abrí la carpeta en VS Code. En la captura se ve el proyecto en el explorador y el prompt listo en el chat de Copilot. El comando equivalente es:

```bash
git clone https://github.com/MauExpl01t/AI_Project.git
cd AI_Project
```

![Repositorio abierto en VS Code](capturas/03_repositorio_en_vscode.png)

### 4. Generar el código con GitHub Copilot
Usé el chat de GitHub Copilot en modo **Agent** (`Ctrl + Alt + I`) con este prompt:

> Soy estudiante de Ingeniería en Ciberseguridad. Crea el archivo recommendation_system.py con un
> sistema de recomendación simple en Python usando pandas y scikit-learn:
> - Carga products.csv (columnas feature1=precio, feature2=valoración, feature3=compras, label=categoría)
> - Separa 80% entrenamiento y 20% prueba con random_state=42
> - Entrena un KNeighborsClassifier con n_neighbors=5 y muestra la exactitud
> - Crea una función recommend(product_features) y pruébala con un producto de ejemplo
> - Comenta cada bloque en español

**Qué sugirió Copilot:** en 7 pasos y 32 segundos creó `recommendation_system.py` (50 líneas): carga `products.csv`, divide los datos 80/20, entrena un KNN con 5 vecinos, muestra la exactitud y define la función `recommend()`. Además ejecutó el programa por su cuenta para comprobar que funcionaba.

**Qué revisé o cambié yo:** Antes de presionar "Mantener" leí el código completo para entender cada bloque y lo ejecuté para comprobar que el resultado (87,50 %) fuera el mismo que informó Copilot. No cambié nada del código. Al revisarlo noté que el modelo no escala los datos: el precio tiene valores mucho más grandes que la valoración (1 a 5), por lo que pesa más al buscar productos parecidos. Una mejora sería agregar `StandardScaler` antes de entrenar.

![Copilot generando el código](capturas/04_copilot_codigo.png)

### 5. Ejecución y resultado
Ejecuté el programa con `python recommendation_system.py`. Resultado obtenido:

```
Exactitud del modelo: 87.50%
Categoría recomendada para [100.0, 4.5, 80]: deporte
```

![Resultado en la terminal](capturas/05_resultado.png)

### 6. Commit y push

```bash
git add .
git commit -m "Add recommendation system example"
git push -u origin main
```

![Push a GitHub](capturas/06_push.png)

## Reflexión

GitHub Copilot generó en 32 segundos un programa funcional, comentado en español y probado, algo que me habría tomado bastante más tiempo escribir solo. Me sirvió para aprender, porque al leer el código entendí cómo se separan los datos, cómo se entrena un modelo KNN y cómo se mide su exactitud. Sin embargo, como estudiante de Ingeniería en Ciberseguridad, creo que no se debe aceptar el código sin revisarlo: la IA puede proponer soluciones incompletas o inseguras, y en el modo agente puede ejecutar comandos en el computador. Los asistentes de programación son una tendencia que llegó para quedarse, pero el criterio y la responsabilidad siguen siendo del programador.

## Referencias

- GitHub. (s. f.). *GitHub Copilot Documentation*. https://docs.github.com/en/copilot
- GitHub. (s. f.). *Getting Started with GitHub Copilot*. https://docs.github.com/en/copilot/getting-started-with-github-copilot
