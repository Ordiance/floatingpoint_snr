import matplotlib.pyplot as plt
import numpy as np


def dft(sig: np.ndarray):
    n = len(sig)
    N = np.arange(n)
    
    out = np.zeros_like(sig, dtype=np.complex64)
    for k in N:
        x_k = np.sum(sig * np.exp(-1j * 2 * np.pi * N * k / n))
        out[k] = x_k
    
    return out / n

if __name__ == "__main__":
    n = 4096
    f_s = 48000
    f = f_s / n

    sig = np.sin((2 * np.pi * f) / f_s * np.arange(n))

    X = dft(sig)
    ss_amp = 2 * np.abs(X)
    bins = np.arange(n//2) * f

    X_np = np.abs(np.fft.rfft(sig))**2

    _, ax = plt.subplots(1, 1)

    ax.plot(bins, X_np[:n//2])
    ax.set_xlabel("Frequency (Hz)")
    ax.set_ylabel("Amplitude")
    ax.set_xscale("log")
    ax.set_xticklabels([50, 100, 200, 500, 1000, 2000, 5000, 10000])
    ax.grid()
    plt.show()