import matplotlib.pyplot as plt
import time

# Datos del problema
objetos = [
    {"nombre": "A", "peso": 10, "valor": 60},
    {"nombre": "B", "peso": 20, "valor": 100},
    {"nombre": "C", "peso": 30, "valor": 120},
]

capacidad_mochila = 50

# Calcular valor/peso de cada objeto
for obj in objetos:
    obj["valor_peso"] = obj["valor"] / obj["peso"]

# Ordenar por valor/peso descendente (criterio voraz)
objetos.sort(key=lambda x: x["valor_peso"], reverse=True)

# Inicialización
peso_total = 0
valor_total = 0
mochila = []

# Activar modo interactivo para la animación
plt.ion()
fig, ax = plt.subplots()
ax.set_xlim(0, capacidad_mochila + 10)
ax.set_ylim(0, 150)
ax.set_xlabel("Peso (Kg)")
ax.set_ylabel("Valor acumulado (Monedas de oro)")
ax.set_title("Proceso voraz - Mochila Fraccional")
ax.grid(True)

pesos = [0]
valores = [0]
linea, = ax.plot(pesos, valores, 'bo-', linewidth=2, label='Valor acumulado')
ax.legend()

# Llenado voraz paso a paso
for obj in objetos:
    if peso_total + obj["peso"] <= capacidad_mochila:
        # Se toma el objeto completo
        peso_total += obj["peso"]
        valor_total += obj["valor"]
        mochila.append((obj["nombre"], 1.0))
        print(f"Se toma TODO el objeto {obj['nombre']} (peso={obj['peso']}kg, valor={obj['valor']})")
    else:
        # Solo se puede tomar una fracción
        fraccion = (capacidad_mochila - peso_total) / obj["peso"]
        valor_total += obj["valor"] * fraccion
        peso_total = capacidad_mochila  # la mochila llega al límite
        mochila.append((obj["nombre"], fraccion))
        print(f"Se toma {fraccion*100:.1f}% del objeto {obj['nombre']} (peso={obj['peso']*fraccion:.1f}kg, valor={obj['valor']*fraccion:.1f})")
        break  # la mochila está llena

    # Actualizar gráfica
    pesos.append(peso_total)
    valores.append(valor_total)
    linea.set_data(pesos, valores)
    plt.draw()
    plt.pause(1)

# Última actualización hasta 50 kg
pesos.append(peso_total)
valores.append(valor_total)
linea.set_data(pesos, valores)
plt.draw()
plt.pause(1)
plt.ioff()
plt.show()

# Resultado final
print("\n📦 RESULTADO FINAL 📦")
print(f"Peso total: {peso_total:.2f} kg")
print(f"Valor total: {valor_total:.2f} monedas de oro")
print("Contenido de la mochila:")
for item in mochila:
    nombre, frac = item
    print(f" - {nombre}: {frac*100:.1f}%")
