"""Illustrative affine quantization of a signed range into unsigned codes."""
def quantize(values, bits=8):
    if not values or not 1 <= bits <= 16:
        raise ValueError("Provide values and a bit depth of 1 to 16.")
    lo, hi = min(0, min(values)), max(0, max(values))
    limit = (1 << bits) - 1
    scale = (hi - lo) / limit or 1.0
    zero = round(-lo / scale)
    codes = [min(limit, max(0, round(v / scale) + zero)) for v in values]
    return codes, [(c - zero) * scale for c in codes], scale


if __name__ == "__main__":
    sample = [-1.0, -0.2, 0.0, 0.7, 3.0]
    for bits in (4, 8):
        codes, recovered, step = quantize(sample, bits)
        error = max(abs(a - b) for a, b in zip(sample, recovered))
        assert error <= step / 2 + 1e-12 and recovered[2] == 0
        print(bits, codes, round(error, 6))
    assert quantize([0])[1] == [0]
