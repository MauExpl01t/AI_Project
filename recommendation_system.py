"""Sistema sencillo para recomendar categorías de productos con KNN."""

from pathlib import Path

import pandas as pd
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier


# Carga el archivo CSV desde la misma carpeta que este programa.
archivo_csv = Path(__file__).with_name("products.csv")
datos = pd.read_csv(archivo_csv)

# Define las características de cada producto y la categoría que se aprenderá.
columnas_caracteristicas = ["feature1", "feature2", "feature3"]
X = datos[columnas_caracteristicas]
y = datos["label"]

# Divide los datos en entrenamiento (80 %) y prueba (20 %) de forma reproducible.
X_entrenamiento, X_prueba, y_entrenamiento, y_prueba = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
)

# Entrena el clasificador KNN con cinco vecinos cercanos.
modelo = KNeighborsClassifier(n_neighbors=5)
modelo.fit(X_entrenamiento, y_entrenamiento)

# Evalúa el modelo con los datos de prueba y muestra su exactitud.
predicciones = modelo.predict(X_prueba)
exactitud = accuracy_score(y_prueba, predicciones)
print(f"Exactitud del modelo: {exactitud:.2%}")


# Recibe precio, valoración y compras; devuelve la categoría recomendada.
def recommend(product_features):
    caracteristicas = pd.DataFrame(
        [product_features],
        columns=columnas_caracteristicas,
    )
    return modelo.predict(caracteristicas)[0]


# Prueba la función con un producto de ejemplo y muestra la recomendación.
producto_ejemplo = [100.0, 4.5, 80]
categoria_recomendada = recommend(producto_ejemplo)
print(f"Categoría recomendada para {producto_ejemplo}: {categoria_recomendada}")