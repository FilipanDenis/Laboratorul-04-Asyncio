# generate_data.py — f(x) = |sin x| · e^(−sin x), x ∈ [−π, 8π]
import numpy as np

def genereaza(fisier="data.txt", n=300, nr_anomalii=3, seed=None):
    rng = np.random.default_rng(seed)
    x = np.linspace(-np.pi, 8 * np.pi, n)
    y = np.abs(np.sin(x)) * np.exp(-np.sin(x))

    # anomalii (spike-uri) după fereastra de referință
    poz = np.sort(rng.choice(np.arange(15, n - 5), nr_anomalii, replace=False))
    y[poz] += 1 + 3 * rng.random(nr_anomalii)

    np.savetxt(fisier, y)
    print("Anomalii introduse la indicii:", poz.tolist())

if __name__ == "__main__":
    genereaza(seed=2026)
