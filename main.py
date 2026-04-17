import numpy as np
import matplotlib.pyplot as plt
from scipy import stats


def pedir_probabilidad():
    while True:
        entrada = input("Probabilidad de ocurrencia: ").strip()
        try:
            if "/" in entrada:
                partes = entrada.split("/")
                if len(partes) != 2:
                    print("Valor no posible")
                    continue
                numerador = float(partes[0])
                denominador = float(partes[1])
                if denominador == 0:
                    print("Valor no posible")
                    continue
                valor = numerador / denominador
            else:
                valor = float(entrada)

            if 0 <= valor <= 1:
                return valor
            else:
                print("Valor no posible")
        except ValueError:
            print("Valor no posible")


def pedir_entero_positivo(label):
    while True:
        try:
            valor = int(input(f"{label}: "))
            if valor > 0:
                return valor
            else:
                print("Valor no posible")
        except ValueError:
            print("Valor no posible")


def pedir_float_positivo(label):
    while True:
        try:
            valor = float(input(f"{label}: "))
            if valor > 0:
                return valor
            else:
                print("Valor no posible")
        except ValueError:
            print("Valor no posible")


def graficar_binomial():
    p = pedir_probabilidad()
    n = pedir_entero_positivo("Número de eventos")

    x = np.arange(0, n + 1)
    pmf = stats.binom.pmf(x, n, p)

    indices_ordenados = np.argsort(pmf)[::-1]
    cantidad = min(5, n + 1) if n > 5 else n + 1
    print("\nValores con mayor probabilidad:")
    for i in indices_ordenados[:cantidad]:
        print(f"  k={x[i]:>3}  P(X={x[i]}) = {pmf[i]:.6f}")

    plt.figure(figsize=(10, 6))
    plt.bar(x, pmf, color="steelblue", edgecolor="black", alpha=0.8)
    plt.title(f"Distribución Binomial  (n={n}, p={p})")
    plt.xlabel("k  (número de éxitos)")
    plt.ylabel("P(X = k)")
    plt.xticks(x)
    plt.grid(axis="y", linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.show()


def graficar_poisson():
    lam = pedir_float_positivo("Tasa de ocurrencia (λ)")

    limite = int(lam + 4 * np.sqrt(lam)) + 1
    x = np.arange(0, limite + 1)
    pmf = stats.poisson.pmf(x, lam)

    indices_ordenados = np.argsort(pmf)[::-1]
    cantidad = min(5, len(x)) if len(x) > 5 else len(x)
    print("\nValores con mayor probabilidad:")
    for i in indices_ordenados[:cantidad]:
        print(f"  k={x[i]:>3}  P(X={x[i]}) = {pmf[i]:.6f}")

    plt.figure(figsize=(10, 6))
    plt.bar(x, pmf, color="darkorange", edgecolor="black", alpha=0.8)
    plt.title(f"Distribución de Poisson  (λ={lam})")
    plt.xlabel("k  (número de ocurrencias)")
    plt.ylabel("P(X = k)")
    plt.xticks(x)
    plt.grid(axis="y", linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.show()


def main():
    print("Seleccione una distribución:")
    print("  1. Binomial")
    print("  2. Poisson")

    while True:
        opcion = input("Opción: ").strip()
        if opcion in ("1", "2"):
            break
        print("Opción no válida, ingrese 1 o 2")

    if opcion == "1":
        graficar_binomial()
    else:
        graficar_poisson()


if __name__ == "__main__":
    main()
