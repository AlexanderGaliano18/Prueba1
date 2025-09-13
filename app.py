import streamlit as st
import numpy as np

st.set_page_config(page_title="Calculadora de Determinante", page_icon="🧮")

st.title("🧮 Calculadora de Determinante de una Matriz")
st.write("Ingresa el tamaño de la matriz cuadrada (por ejemplo 2 para una matriz 2x2).")

# Paso 1: Selección del tamaño de la matriz
n = st.number_input("Tamaño de la matriz (n x n)", min_value=2, max_value=5, step=1)

# Paso 2: Mostrar campos para ingresar la matriz
if "matriz" not in st.session_state:
    st.session_state.matriz = np.zeros((n, n))

if st.button("Ingresar elementos de la matriz"):
    st.session_state.matriz = np.zeros((n, n))  # reset matriz

st.write("### Elementos de la matriz")

matrix_input = []
for i in range(n):
    row = []
    cols = st.columns(n)
    for j in range(n):
        cell_value = cols[j].number_input(f"a[{i+1},{j+1}]", value=float(st.session_state.matriz[i][j]), key=f"cell_{i}_{j}")
        row.append(cell_value)
    matrix_input.append(row)

matriz_np = np.array(matrix_input)

# Paso 3: Calcular determinante
if st.button("Calcular Determinante"):
    determinante = round(np.linalg.det(matriz_np), 4)
    st.write(f"### 🔢 Determinante: `{determinante}`")

    if determinante == 0:
        st.warning("⚠️ La determinante es **cero**. La matriz es **singular** y no tiene inversa.")
    else:
        st.success("✅ La matriz **no es singular** (determinante distinta de cero).")

# Mostrar la matriz ingresada
st.write("### 🧾 Matriz Ingresada:")
st.write(matriz_np)
