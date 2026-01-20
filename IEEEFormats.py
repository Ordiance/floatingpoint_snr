from dataclasses import dataclass

from mpmath import mp


@dataclass
class FPFormat():
    # Mantissa bits, excluding leading one
    fraction_bits: int
    exponent_bits: int
    bias: int
    name: str = ""
    
    def __post_init__(self):
        self.effective_bits = self.fraction_bits + 1
        self.total_bits = self.effective_bits + self.exponent_bits
    
    def max_float(self):
        p = self.fraction_bits
        emax = self.bias

        with mp.workprec(p + 10):   # A bit more precision headroom so we don't hit any overflows
            return (mp.mpf(2) - mp.power(2, -p)) * mp.power(2, emax)

# Adapted from https://en.wikipedia.org/wiki/IEEE_754
class IEEEFormats():
    float16 = FPFormat(fraction_bits=10, exponent_bits=5, bias=15, name="float16")
    float32 = FPFormat(fraction_bits=23, exponent_bits=8, bias=127, name="float32")
    float64 = FPFormat(fraction_bits=52, exponent_bits=11, bias=1023, name="float64")
    float128 = FPFormat(fraction_bits=113, exponent_bits=15, bias=16383, name="float128")
    float256 = FPFormat(fraction_bits=237, exponent_bits=19, bias=262143, name="float256")

if __name__ == "__main__":
    import numpy as np

    print("\nNumpy Formats")
    np_formats = [np.float16, np.float32, np.float64]
    for format in np_formats:
        x_max = np.finfo(format).max
        print(f"{x_max = }")
    
    print("\nIEEE Formats")
    ieee_formats = [IEEEFormats.float16, IEEEFormats.float32, IEEEFormats.float64, IEEEFormats.float128, IEEEFormats.float256]
    for format in ieee_formats:
        x_max = format.max_float()
        print(f"{x_max = }")