import pandas as pd
from pathlib import Path

# Ubicación de la carpeta principal del proyecto
ruta_proyecto = Path(__file__).resolve().parents[2]

# Ubicación del dataset generado por Juan Pablo
ruta_datos = ruta_proyecto / "componente_datos" / "data" / "dataset_transporte.csv"

# Cargar los datos
datos = pd.read_csv(ruta_datos)

# Revisar la información general
print("Dimensiones del dataset:", datos.shape)
print("\nPrimeros cinco registros:")
print(datos.head())

print("\nInformación de las variables:")
datos.info()

print("\nValores faltantes:")
print(datos.isnull().sum())

print("\nNúmero de escenarios:", datos["id_escenario"].nunique())

# Variables que utilizaremos para hacer la predicción
variables = [
    "tiempo_base_min",
    "dia_semana",
    "hora",
    "trafico",
    "ocupacion_pct",
    "clima"
]

X = datos[variables]

# Variable que queremos predecir
y = datos["tiempo_recorrido_min"]

# Identificador para separar los escenarios
grupos = datos["id_escenario"]

print("\nDimensiones de X:", X.shape)
print("Dimensiones de y:", y.shape)
print("Cantidad de grupos:", grupos.nunique())

from sklearn.model_selection import GroupShuffleSplit

# Separar los datos por escenarios
division = GroupShuffleSplit(
    n_splits=1,
    test_size=0.20,
    random_state=42
)

indice_train, indice_test = next(
    division.split(X, y, groups=grupos)
)

# Datos de entrenamiento
X_train = X.iloc[indice_train]
y_train = y.iloc[indice_train]

# Datos de prueba
X_test = X.iloc[indice_test]
y_test = y.iloc[indice_test]

# Verificar la separación de escenarios
grupos_train = grupos.iloc[indice_train]
grupos_test = grupos.iloc[indice_test]

print("\nRegistros de entrenamiento:", len(X_train))
print("Registros de prueba:", len(X_test))
print("Escenarios de entrenamiento:", grupos_train.nunique())
print("Escenarios de prueba:", grupos_test.nunique())

compartidos = set(grupos_train) & set(grupos_test)
print("Escenarios compartidos:", len(compartidos))


from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder

# Separar las variables según su tipo
categoricas = ["dia_semana", "clima"]

numericas = [
    "tiempo_base_min",
    "hora",
    "trafico",
    "ocupacion_pct"
]

# Convertir las categorías en columnas numéricas
preprocesador = ColumnTransformer(
    transformers=[
        ("categoricas", OneHotEncoder(handle_unknown="ignore"), categoricas),
        ("numericas", "passthrough", numericas)
    ]
)

from sklearn.tree import DecisionTreeRegressor
from sklearn.pipeline import Pipeline

# Crear el árbol de regresión
arbol = DecisionTreeRegressor(random_state=42)

# Integrar el preprocesamiento y el modelo
modelo = Pipeline([
    ("preprocesador", preprocesador),
    ("arbol", arbol)
])

# Entrenar el modelo con el 80 % de los datos
modelo.fit(X_train, y_train)

# Consultar las características del árbol entrenado
arbol_entrenado = modelo.named_steps["arbol"]

print("\nModelo entrenado correctamente")
print("Profundidad del árbol:", arbol_entrenado.get_depth())
print("Número de hojas:", arbol_entrenado.get_n_leaves())


from sklearn.model_selection import GroupKFold, cross_validate

# Dividir el entrenamiento en cinco grupos de validación
validacion = GroupKFold(n_splits=5)

# Definir las métricas de evaluación
metricas = {
    "MAE": "neg_mean_absolute_error",
    "RMSE": "neg_root_mean_squared_error",
    "R2": "r2"
}

# Evaluar el modelo inicial
resultados_cv = cross_validate(
    modelo,
    X_train,
    y_train,
    groups=grupos_train,
    cv=validacion,
    scoring=metricas,
    return_train_score=True
)

# Mostrar las métricas del modelo inicial
print("\nRESULTADOS DEL MODELO INICIAL")

print("\nEntrenamiento:")
print("MAE:", round(-resultados_cv["train_MAE"].mean(), 4))
print("RMSE:", round(-resultados_cv["train_RMSE"].mean(), 4))
print("R2:", round(resultados_cv["train_R2"].mean(), 4))

print("\nValidación cruzada:")
print("MAE:", round(-resultados_cv["test_MAE"].mean(), 4))
print("RMSE:", round(-resultados_cv["test_RMSE"].mean(), 4))
print("R2:", round(resultados_cv["test_R2"].mean(), 4))


from sklearn.model_selection import GridSearchCV

# Definir los valores que queremos evaluar
parametros = {
    "arbol__max_depth": [4, 6, 8, 10, 12, 15, None],
    "arbol__min_samples_split": [2, 5, 10],
    "arbol__min_samples_leaf": [1, 5, 10, 20, 50]
}

# Buscar la mejor combinación de hiperparámetros
busqueda = GridSearchCV(
    estimator=modelo,
    param_grid=parametros,
    scoring=metricas,
    refit="MAE",
    cv=validacion,
    n_jobs=-1,
    verbose=1,
    return_train_score=True
)

# Ejecutar la búsqueda utilizando los escenarios
busqueda.fit(X_train, y_train, groups=grupos_train)

# Recuperar el mejor modelo
modelo_optimizado = busqueda.best_estimator_

print("\nMejores hiperparámetros:")
print(busqueda.best_params_)

print("\nMejor MAE de validación:")
print(round(-busqueda.best_score_, 4))

# Recuperar los resultados de la mejor combinación
mejor_indice = busqueda.best_index_
resultados = busqueda.cv_results_

print("\nRESULTADOS DEL MODELO OPTIMIZADO")

print("\nEntrenamiento:")
print("MAE:", round(-resultados["mean_train_MAE"][mejor_indice], 4))
print("RMSE:", round(-resultados["mean_train_RMSE"][mejor_indice], 4))
print("R2:", round(resultados["mean_train_R2"][mejor_indice], 4))

print("\nValidación cruzada:")
print("MAE:", round(-resultados["mean_test_MAE"][mejor_indice], 4))
print("RMSE:", round(-resultados["mean_test_RMSE"][mejor_indice], 4))
print("R2:", round(resultados["mean_test_R2"][mejor_indice], 4))

# Consultar la estructura del árbol optimizado
arbol_opt = modelo_optimizado.named_steps["arbol"]

print("\nProfundidad del árbol:", arbol_opt.get_depth())
print("Número de hojas:", arbol_opt.get_n_leaves())

from sklearn.metrics import (
    mean_absolute_error,
    root_mean_squared_error,
    r2_score
)

# Predecir los tiempos de recorrido de los nuevos escenarios
predicciones = modelo_optimizado.predict(X_test)

# Calcular las métricas finales
mae_final = mean_absolute_error(y_test, predicciones)
rmse_final = root_mean_squared_error(y_test, predicciones)
r2_final = r2_score(y_test, predicciones)

print("\nEVALUACIÓN FINAL DEL MODELO OPTIMIZADO")

print("MAE:", round(mae_final, 4))
print("RMSE:", round(rmse_final, 4))
print("R2:", round(r2_final, 4))

print("Error absoluto promedio en segundos:",
      round(mae_final * 60, 2))


# Utilizar los tiempos originales como modelo de referencia
predicciones_base = X_test["tiempo_base_min"]

# Calcular las métricas de referencia
mae_base = mean_absolute_error(y_test, predicciones_base)
rmse_base = root_mean_squared_error(y_test, predicciones_base)
r2_base = r2_score(y_test, predicciones_base)

print("\nRESULTADOS DEL MODELO BASE")

print("MAE:", round(mae_base, 4))
print("RMSE:", round(rmse_base, 4))
print("R2:", round(r2_base, 4))

# Calcular la reducción porcentual de los errores
mejora_mae = ((mae_base - mae_final) / mae_base) * 100
mejora_rmse = ((rmse_base - rmse_final) / rmse_base) * 100

print("\nMEJORA DEL MODELO OPTIMIZADO")

print("Reducción del MAE:", round(mejora_mae, 2), "%")
print("Reducción del RMSE:", round(mejora_rmse, 2), "%")

# Crear la ruta para guardar los resultados
ruta_resultados = ruta_proyecto / "componente_modelo" / "resultados"
ruta_resultados.mkdir(exist_ok=True)

# Organizar los resultados de las predicciones
tabla_predicciones = pd.DataFrame({
    "id_escenario": grupos_test,
    "tramo": datos.loc[X_test.index, "tramo"],
    "tiempo_base": predicciones_base,
    "tiempo_simulado": y_test,
    "tiempo_predicho": predicciones,
    "error": y_test - predicciones,
    "error_absoluto": abs(y_test - predicciones)
})

# Guardar los resultados en CSV
tabla_predicciones.to_csv(
    ruta_resultados / "predicciones.csv",
    index=False
)

print("\nPredicciones guardadas correctamente")
print(tabla_predicciones.head())


# Obtener los nombres de las variables transformadas
nombres_variables = modelo_optimizado.named_steps[
    "preprocesador"
].get_feature_names_out()

# Obtener la importancia de cada variable
importancias = arbol_opt.feature_importances_

# Organizar los resultados
tabla_importancia = pd.DataFrame({
    "variable": nombres_variables,
    "importancia": importancias
})

# Ordenar de mayor a menor importancia
tabla_importancia = tabla_importancia.sort_values(
    by="importancia",
    ascending=False
)

# Guardar los resultados
tabla_importancia.to_csv(
    ruta_resultados / "importancia_variables.csv",
    index=False
)

print("\nIMPORTANCIA DE LAS VARIABLES")
print(tabla_importancia)


import matplotlib.pyplot as plt
from sklearn.tree import plot_tree

# Simplificar los nombres de las variables
nombres_limpios = [
    nombre.replace("numericas__", "")
          .replace("categoricas__", "")
    for nombre in nombres_variables
]

# Visualizar los primeros niveles del árbol
plt.figure(figsize=(20, 10))

plot_tree(
    arbol_opt,
    feature_names=nombres_limpios,
    max_depth=3,
    filled=True,
    rounded=True,
    fontsize=10,
    precision=2
)

plt.title(
    "Primeros niveles del árbol de regresión optimizado",
    fontsize=18
)

plt.tight_layout()

plt.savefig(
    ruta_resultados / "05_arbol_regresion.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("\nGráfica del árbol generada correctamente")


# Guardar los escenarios utilizados en el entrenamiento
escenarios_train = pd.DataFrame({
    "id_escenario": grupos_train.unique()
})

# Guardar los escenarios utilizados en la prueba
escenarios_test = pd.DataFrame({
    "id_escenario": grupos_test.unique()
})

escenarios_train.to_csv(
    ruta_resultados / "escenarios_train.csv",
    index=False
)

escenarios_test.to_csv(
    ruta_resultados / "escenarios_test.csv",
    index=False
)

print("\nEscenarios guardados correctamente")

