## 🧠 ¿Cuándo es apropiado usar un algoritmo voraz?

Un **algoritmo voraz (greedy)** es apropiado cuando el problema cumple las siguientes condiciones:

### 🔹 Propiedad de elección voraz (Greedy Choice)
En cada paso, tomar la **mejor decisión local** (la más rentable o eficiente en ese momento) lleva también a la **solución global óptima**.

### 🔹 Subestructura óptima
El problema puede dividirse en **subproblemas más pequeños** cuya solución óptima puede combinarse para formar la solución total.

👉 En el **problema de la mochila fraccional**, estas condiciones se cumplen porque:

- Podemos **tomar fracciones** de los objetos.  
- Escoger el objeto con **mayor valor por peso** en cada paso **siempre produce la mejor solución global**.  

Por eso el método voraz **es el más adecuado** para este tipo de problema.

---

## ⚠️ ¿Cuáles son las limitaciones?

El algoritmo voraz **no siempre garantiza una solución óptima** en todos los tipos de problemas.  
Sus principales limitaciones son:

### ❌ No funciona en problemas sin fraccionamiento
En la **mochila 0/1** (donde los objetos se toman o se dejan por completo), el método voraz puede dar una **solución no óptima**.  
Por ejemplo, a veces tomar el objeto más valioso primero impide aprovechar mejor el espacio total.

### ⚖️ No revisa combinaciones alternativas
El enfoque voraz **no retrocede** ni evalúa otras opciones posibles; toma decisiones inmediatas que pueden bloquear un mejor resultado posterior.

### 🧮 Depende fuertemente del criterio elegido
Si el criterio **local** (por ejemplo, valor/peso) **no está bien definido**, el algoritmo puede fallar.
