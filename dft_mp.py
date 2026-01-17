import matplotlib.pyplot as plt
import numpy as np
from mpmath import mp


def dft_mp(sig: list, prec: int):
    with mp.workprec(prec):
        n = len(sig)
        N = [i for i in range(n)]

        out = [mp.mpc(0) for _ in N]

        for k_i in N:
            X_k = 0
            for n_i in N:
                sig_mp = mp.mpf(sig[n_i])
                X_k += sig_mp * mp.expj(-mp.mpf("2") * mp.pi * k_i * n_i / n)
            
            out[k_i] = X_k
        
        return out

if __name__ =="__main__":
    mp.pretty = True

    PREC = 64       # Bit

    n = 512
    f_s = 48e3
    f_sig = f_s / n

    print(f"Evaluating for sine @ freq: {f_sig}")

    with mp.workprec(PREC):
        f_sig_mp = mp.mpf(f_sig)
        f_s_mp = mp.mpf(f_s)

        phi = [(mp.mpf("2") * mp.pi * f_sig_mp) / f_s_mp * x for x in range(n)]
        sig = [mp.sin(x) for x in phi]
    
    X = dft_mp(sig, PREC)

    with mp.workprec(PREC):
        X_power = [mp.fabs(X_k)**2 for X_k in X]         # Power
    
    bins = np.arange(n//2) * f_sig

    _, ax = plt.subplots(1, 1)

    ax.plot(bins, X_power[:n//2])
    ax.set_xlabel("Frequency (Hz)")
    ax.set_ylabel("Amplitude")
    ax.set_xscale("log")
    ax.set_xticklabels([50, 100, 200, 500, 1000, 2000, 5000, 10000])
    ax.grid()
    plt.show()