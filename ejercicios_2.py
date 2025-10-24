
# ===============================================
# EJERCICIOS 2: Funciones de Distribución y Acumulativa de Probabilidad
# Autor: Juan David Aguirre Urrego
# ===============================================

import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import binom, norm

# --------------------------------------------------
# EJERCICIO 1: Distribución Discreta (Binomial)
# --------------------------------------------------

# Parámetros
n = 10   # número de ensayos
p = 0.4  # probabilidad de éxito

# Valores posibles de X
x = np.arange(0, n + 1)

# Función de probabilidad (PMF)
pmf = binom.pmf(x, n, p)

# Función acumulativa (CDF)
cdf = binom.cdf(x, n, p)

# --- Gráficas ---
plt.figure(figsize=(10, 4))

# PMF
plt.subplot(1, 2, 1)
plt.stem(x, pmf, use_line_collection=True)
plt.title('Distribución Binomial: Función de Probabilidad')
plt.xlabel('x')
plt.ylabel('P(X = x)')
plt.grid(True)

# CDF
plt.subplot(1, 2, 2)
plt.step(x, cdf, where='post')
plt.title('Distribución Binomial: Función Acumulativa')
plt.xlabel('x')
plt.ylabel('P(X ≤ x)')
plt.grid(True)

plt.tight_layout()
plt.show()


# --------------------------------------------------
# EJERCICIO 2: Distribución Continua (Normal)
# --------------------------------------------------

# Parámetros
mu = 0      # media
sigma = 1   # desviación estándar

# Valores posibles de X
x = np.linspace(-4, 4, 200)

# Función de densidad (PDF)
pdf = norm.pdf(x, mu, sigma)

# Función acumulativa (CDF)
cdf = norm.cdf(x, mu, sigma)

# --- Gráficas ---
plt.figure(figsize=(10, 4))

# PDF
plt.subplot(1, 2, 1)
plt.plot(x, pdf)
plt.title('Distribución Normal: Función de Densidad')
plt.xlabel('x')
plt.ylabel('f(x)')
plt.grid(True)

# CDF
plt.subplot(1, 2, 2)
plt.plot(x, cdf)
plt.title('Distribución Normal: Función Acumulativa')
plt.xlabel('x')
plt.ylabel('F(x)')
plt.grid(True)

plt.tight_layout()
plt.show()
