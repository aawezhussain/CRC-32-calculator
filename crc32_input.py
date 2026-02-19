"""CRC-32 calculator with interactive input prompts.

This module is nearly identical to `crc32.py` but instead of requiring
command-line arguments it asks the user for the data and polynomial using
`input()`.  Both values should be entered as hexadecimal strings.

The remaining behaviour—polynomial normalisation to 33 bits, mod-2 division
and returning only the remainder in hex—matches the original module.

Usage::

    python crc32_input.py

The script will prompt for data and polynomial.
"""

import re

HEX_RE = re.compile(r"^[0-9A-Fa-f]+$")


def hex_to_bits(hexstr: str) -> str:
    s = hexstr.strip().lstrip("0x").lstrip("0X")
    if not s:
        return ""
    if not HEX_RE.match(s):
        raise ValueError(f"invalid hex string: {hexstr!r}")
    bits = ''.join(f"{int(ch,16):04b}" for ch in s)
    return bits.lstrip('0') or '0'


def bits_to_hex(bits: str) -> str:
    if not bits:
        return "0"
    padded = bits
    if len(padded) % 4:
        padded = '0' * (4 - len(padded) % 4) + padded
    hexstr = ''.join(f"{int(padded[i:i+4],2):X}" for i in range(0, len(padded), 4))
    return hexstr.lstrip('0') or '0'


def normalise_poly(poly_hex: str) -> str:
    bits = hex_to_bits(poly_hex)
    if bits == '0':
        bits = '1'
    if len(bits) < 33:
        bits = bits.rjust(33, '0')
    elif len(bits) > 33:
        print("Polynomial too long, truncated to 33 bits (degree 32). MSB forced to 1.")
        bits = bits[:33]
    bits = '1' + bits[1:]
    return bits


def compute_crc32(data_hex: str, poly_hex: str) -> str:
    data_bits = hex_to_bits(data_hex)
    key = normalise_poly(poly_hex)
    k = len(key)
    dividend = data_bits + '0' * (k - 1)

    def xor(a: str, b: str) -> str:
        return ''.join('0' if x == y else '1' for x, y in zip(a, b))

    remainder = dividend[:k]
    for bit in dividend[k:]:
        if remainder[0] == '1':
            remainder = xor(remainder, key)[1:] + bit
        else:
            remainder = xor(remainder, '0' * k)[1:] + bit
    if remainder[0] == '1':
        remainder = xor(remainder, key)[1:]
    else:
        remainder = xor(remainder, '0' * k)[1:]

    crc_bits = remainder.rjust(32, '0')
    crc_hex = bits_to_hex(crc_bits).rjust(8, '0')
    return crc_hex


if __name__ == '__main__':
    data_hex = input("Enter data (hex): ").strip()
    poly_hex = input("Enter polynomial (hex): ").strip()
    try:
        crc = compute_crc32(data_hex, poly_hex)
        print(f"CRC = 0x{crc}")
    except ValueError as e:
        print(f"Error: {e}")
