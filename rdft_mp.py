import matplotlib.pyplot as plt
import numpy as np
from mpmath import mp


def rdft_mp(sig: list, prec: int):
    """
    Returns unnormalized single-sided complex spectrum including Nyquist-Frequency.
    
    :param sig: Signal to evaluate.
    :type sig: list
    :param prec: Bit precision, given in Mantissa bits.
    :type prec: int
    """
    with mp.workprec(prec):
        n = len(sig)
        N = [i for i in range(n)]

        out = [mp.mpc(0) for _ in N]

        for k_i in N:
            X_k = 0
            for n_i in N:
                sig_mp = mp.mpf(sig[n_i])
                X_k += sig_mp * mp.expjpi(mp.mpf(-2) * k_i * n_i / n)
            
            out[k_i] = X_k

    return out[:n//2+1]

if __name__ =="__main__":
    mp.pretty = True

    PREC = 32       # Bit

    n = 512
    f_s = 48e3
    f_sig = 1 * f_s / n

    print(f"Evaluating for sine @ freq: {f_sig}")

    with mp.workprec(PREC):
        f_sig_mp = mp.mpf(f_sig)
        f_s_mp = mp.mpf(f_s)

        phi = [(mp.mpf(2) * mp.pi * f_sig_mp) / f_s_mp * x for x in range(n)]
        sig = [mp.sin(x) for x in phi]
    
    X = rdft_mp(sig, PREC)

    with mp.workprec(PREC):
        X_power = [mp.fabs(X_k)**mp.mpf(2) for X_k in X]         # Power
    
    bins = np.arange(n//2+1) * f_sig

    _, ax = plt.subplots(2, 1, figsize=(10, 5))

    ax[0].plot(np.linspace(0, 1, n), sig)
    ax[0].set_xlabel("t (s)"); ax[0].set_ylabel("y")

    ax[1].plot(bins, X_power)
    ax[1].set_xlabel("Frequency (Hz)")
    ax[1].set_ylabel("Amplitude")
    ax[1].set_xscale("log")
    ax[1].set_xticklabels([50, 100, 200, 500, 1000, 2000, 5000, 10000])
    ax[1].grid()
    plt.show()