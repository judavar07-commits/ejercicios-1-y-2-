
# =============================================================
# Archivo: ejercicios_1.py
# Autor: Juan David Aguirre Urrego
# Descripción: Resolución de 6 ejercicios de Estadística en Python
# =============================================================

import math
import itertools
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import binom

# =============================================================
# EJERCICIO 1: Selección de 3 estudiantes (con y sin reemplazo)
# =============================================================

# Datos
E = 8   # Electrónica
S = 9   # Sistemas
I = 3   # Industrial
N = E + S + I

# SIN REEMPLAZO
# a) 3 de Electrónica
p_elect = math.comb(E, 3) / math.comb(N, 3)

# b) 3 de Sistemas
p_sist = math.comb(S, 3) / math.comb(N, 3)

# c) 2 de E y 1 de S
p_e2s1 = (math.comb(E, 2) * math.comb(S, 1)) / math.comb(N, 3)

# d) Al menos uno de Sistemas
p_ninguno_s = math.comb(N - S, 3) / math.comb(N, 3)
p_al_menos_uno_s = 1 - p_ninguno_s

print("=== EJERCICIO 1: SIN REEMPLAZO ===")
print(f"P(3 Electrónica) = {p_elect:.4f}")
print(f"P(3 Sistemas) = {p_sist:.4f}")
print(f"P(2E y 1S) = {p_e2s1:.4f}")
print(f"P(Al menos un Sistema) = {p_al_menos_uno_s:.4f}")

# CON REEMPLAZO
espacio = N**3
p_elect_rep = (E**3) / espacio
p_sist_rep = (S**3) / espacio
p_2E1S_rep = (E**2 * S) / espacio
p_al_menos_uno_s_rep = 1 - ((N - S) / N)**3

print("\n=== EJERCICIO 1: CON REEMPLAZO ===")
print(f"P(3 Electrónica) = {p_elect_rep:.4f}")
print(f"P(3 Sistemas) = {p_sist_rep:.4f}")
print(f"P(2E y 1S) = {p_2E1S_rep:.4f}")
print(f"P(Al menos un Sistema) = {p_al_menos_uno_s_rep:.4f}")

# =============================================================
# EJERCICIO 2: Ordenamiento de 12 libros
# =============================================================

I = 4
IngS = 6
F = 2
total = 12

# a) Libros de cada área no juntos
n_total = math.factorial(total)
n_no_juntos = n_total  # No hay restricción
print("\n=== EJERCICIO 2 ===")
print(f"Total ordenamientos posibles = {n_total:.2e}")

# b) Solo libros de profesores juntos
n_prof = math.factorial(9) * math.factorial(3)
print(f"Ordenamientos con 3 profesores juntos = {n_prof:.2e}")

# =============================================================
# EJERCICIO 3: Comité de 2 ingenieros y 3 abogados
# =============================================================

Ing = 5
Abo = 7

# a) Cualquier combinación
n1 = math.comb(Ing, 2) * math.comb(Abo, 3)

# b) Un abogado fijo
n2 = math.comb(Ing, 2) * math.comb(Abo - 1, 2)

print("\n=== EJERCICIO 3 ===")
print(f"Cualquier combinación: {n1}")
print(f"Con un abogado fijo: {n2}")

# =============================================================
# EJERCICIO 4: Orden sin falla
# =============================================================

n = 20
f = 6
b = 2
N = math.comb(n, b) * math.comb(f, 2)
print("\n=== EJERCICIO 4 ===")
print(f"Número de combinaciones sin falla: {N}")

# =============================================================
# EJERCICIO 5: Lanzamiento de dados
# =============================================================

# a) No obtener 7 u 11
p_no7u11 = 1 - ((6+2)/36)
print("\n=== EJERCICIO 5 ===")
print(f"P(No obtener 7 u 11) = {p_no7u11:.4f}")

# b) Obtener 3 veces un número 6 en 5 lanzamientos
n = 5
k = 3
p = 1/6
p_3de5 = math.comb(n, k) * (p**k) * ((1-p)**(n-k))
print(f"P(Obtener 3 veces el número 6) = {p_3de5:.4f}")

# =============================================================
# EJERCICIO 6: Memorias defectuosas
# =============================================================

n = 600
p = 0.03
x = np.arange(0, 30)

# Probabilidad binomial
binomial_pmf = binom.pmf(x, n, p)

# Gráfica de la distribución
plt.figure(figsize=(10,5))
plt.bar(x, binomial_pmf, color='skyblue', edgecolor='black')
plt.title('Ejercicio 6: Distribución Binomial (n=600, p=0.03)')
plt.xlabel('Número de defectuosas (x)')
plt.ylabel('P(X=x)')
plt.grid(True)
plt.tight_layout()
plt.show()

# Calcular P(X=18)
p_x18 = binom.pmf(18, n, p)
print("\n=== EJERCICIO 6 ===")
print(f"P(X=18) = {p_x18:.5f}")
