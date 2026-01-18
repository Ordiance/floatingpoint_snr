from dataclasses import dataclass

from mpmath import mp


@dataclass
class FPFormat():
    mantissa_bits: int
    exponent_bits: int
    bias: int
    
    def __post_init__(self):
        self.bits = self.mantissa_bits + self.exponent_bits
    
    def max_float(self):
        """
        Compute the maximum finite floating-point value
        for an IEEE-style binary format.
        """
        p = self.mantissa_bits
        emax = self.bias

        # Ensure sufficient working precision
        with mp.workprec(p + 10):
            return (mp.mpf(2) - mp.power(2, -p)) * mp.power(2, emax)

class IEEEFormats():
    float16 = FPFormat(mantissa_bits=11, exponent_bits=5, bias=15)
    float32 = FPFormat(mantissa_bits=24, exponent_bits=8, bias=127)
    float64 = FPFormat(mantissa_bits=53, exponent_bits=11, bias=1023)
    float128 = FPFormat(mantissa_bits=113, exponent_bits=15, bias=16383)
    float256 = FPFormat(mantissa_bits=237, exponent_bits=19, bias=262143)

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