# README – Clasificación con Árbol de Decisión (Wine Dataset)

## Introducción

En esta práctica se entrenó un modelo de árbol de decisión utilizando el dataset Wine de scikit-learn. El objetivo fue analizar cómo cambia el modelo al modificar el parámetro max_depth y evaluar su precisión.

## Descripción del dataset

El dataset incluye 178 muestras de vino, 13 características químicas y 3 clases diferentes. Es un conjunto de datos adecuado para tareas de clasificación.

## Proceso realizado

- Se cargó el dataset y se dividió en 80% entrenamiento y 20% prueba.
- Se entrenó un árbol de decisión con distintos valores de max_depth.
- Se visualizaron las reglas generadas.
- Se evaluó la precisión del modelo con los datos de prueba.

## Resultados

Cuando max_depth es pequeño, las reglas son simples y fáciles de interpretar.  
Al aumentar la profundidad, el modelo genera más divisiones hasta llegar al límite permitido por los datos.  
Con max_depth=None el árbol crece al máximo, generando reglas más extensas y con tendencia al sobreajuste.  
La precisión obtenida fue cercana a 1, por lo que el modelo clasificó correctamente casi todas las muestras.

## Opinión

El modelo funcionó correctamente y mostró buen desempeño. Las reglas cambian de forma notable al modificar max_depth, lo que permite observar el nivel de complejidad que puede alcanzar el árbol.

## ¿Puede usarse una base de conocimiento en un árbol de decisión?

Sí, siempre que los datos tengan características claras y clases definidas.  
Las características pueden ser numéricas o categóricas, y las clases dependen del dominio.  
Si la base no cumple con esto, sería necesario estructurarla o convertir los datos antes de usar este tipo de modelo.

## Conclusión

El árbol de decisión es adecuado para datos estructurados como el Wine Dataset. La profundidad influye directamente en la complejidad del modelo y en las reglas generadas. Un dataset bien organizado puede utilizarse sin problemas en este tipo de clasificador.
