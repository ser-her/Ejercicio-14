import numpy as np
from scipy import stats

print("=" * 60)
print("EJERCICIO 1 - Prueba t de una muestra")
print("=" * 60)

# H0: μ = 500 ml (el contenido promedio es exactamente 500 ml)
# H1: μ ≠ 500 ml (el contenido promedio es diferente a 500 ml)
# Es de DOS COLAS: el inspector quiere saber si es diferente (más o menos)

datos = np.array([498, 501, 499, 502, 500, 497, 503, 499, 501, 500])
valor_nulo = 500
alpha = 0.05

t_stat, p_value = stats.ttest_1samp(datos, popmean=valor_nulo)

print(f"\nH0: μ = 500 ml")
print(f"H1: μ ≠ 500 ml (dos colas)")
print(f"\nEstadístico t : {t_stat:.4f}")
print(f"p-value       : {p_value:.4f}")
print(f"Alpha         : {alpha}")

if p_value < alpha:
    print("\nDecisión: Se RECHAZA H0.")
    print("Conclusión: Hay evidencia estadística suficiente para afirmar que")
    print("el contenido promedio de las botellas es diferente a 500 ml.")
else:
    print("\nDecisión: No se rechaza H0.")
    print("Conclusión: No hay evidencia estadística suficiente para afirmar")
    print("que el contenido promedio difiere de 500 ml. La empresa podría")
    print("tener razón... o simplemente haber tenido suerte. Las dos cosas pasan.")


print("\n" + "=" * 60)
print("EJERCICIO 2 - Prueba t de dos muestras independientes (Welch)")
print("=" * 60)

# H0: μ_musica = μ_silencio (no hay diferencia entre los grupos)
# H1: μ_musica ≠ μ_silencio (sí hay diferencia entre los grupos)
# Grupos independientes → ttest_ind con equal_var=False (Welch)

grupo_musica   = np.array([65, 70, 68, 72, 66, 69, 71, 67, 70, 68])
grupo_silencio = np.array([85, 88, 90, 87, 92, 86, 89, 91, 88, 90])
alpha = 0.01

t_stat2, p_value2 = stats.ttest_ind(grupo_musica, grupo_silencio, equal_var=False)

print(f"\nH0: μ_música = μ_silencio")
print(f"H1: μ_música ≠ μ_silencio (dos colas)")
print(f"\nMedia grupo música   : {grupo_musica.mean():.2f}")
print(f"Media grupo silencio : {grupo_silencio.mean():.2f}")
print(f"\nEstadístico t : {t_stat2:.4f}")
print(f"p-value       : {p_value2:.6f}")
print(f"Alpha         : {alpha}")

if p_value2 < alpha:
    print("\nDecisión: Se RECHAZA H0.")
    print("Conclusión: Existe diferencia estadísticamente significativa entre")
    print("las calificaciones de ambos grupos. Los estudiantes que estudian")
    print("en silencio obtienen mejores resultados. Dato no sorprendente,")
    print("pero aparentemente necesario de demostrar científicamente.")
else:
    print("\nDecisión: No se rechaza H0.")
    print("Conclusión: No hay evidencia suficiente de diferencia entre grupos.")


print("\n" + "=" * 60)
print("EJERCICIO 3 - Prueba Chi-cuadrado de bondad de ajuste")
print("=" * 60)

# H0: La distribución actual sigue las proporciones históricas (40%, 35%, 25%)
# H1: La distribución actual NO sigue las proporciones históricas
# Una sola variable categórica → chi2 de bondad de ajuste

observados  = np.array([200, 120, 80])
n           = observados.sum()
proporciones = np.array([0.40, 0.35, 0.25])
esperados   = n * proporciones
alpha       = 0.05
gl          = len(observados) - 1  # grados de libertad = k - 1

chi2_stat, p_value3 = stats.chisquare(f_obs=observados, f_exp=esperados)

print(f"\nH0: La distribución actual sigue las proporciones históricas")
print(f"H1: La distribución actual NO sigue las proporciones históricas")
print(f"\nCarrera        | Observados | Esperados")
print(f"---------------|------------|----------")
print(f"Ingeniería     |    {observados[0]}     |   {esperados[0]:.1f}")
print(f"Administración |    {observados[1]}     |   {esperados[1]:.1f}")
print(f"Psicología     |     {observados[2]}     |   {esperados[2]:.1f}")
print(f"\nGrados de libertad : {gl}")
print(f"Estadístico χ²     : {chi2_stat:.4f}")
print(f"p-value            : {p_value3:.4f}")
print(f"Alpha              : {alpha}")

if p_value3 < alpha:
    print("\nDecisión: Se RECHAZA H0.")
    print("Conclusión: La distribución actual de estudiantes por carrera")
    print("difiere significativamente de las proporciones históricas.")
    print("Algo ha cambiado en los patrones de inscripción este año.")
else:
    print("\nDecisión: No se rechaza H0.")
    print("Conclusión: No hay evidencia suficiente para afirmar que la")
    print("distribución actual difiere de la histórica.")
