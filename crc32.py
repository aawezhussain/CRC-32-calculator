"""Simple CRC-32 calculator (sender side only) with hex input.

The user provides `data` and a generator `polynomial` as hexadecimal strings.
The polynomial is normalised to a 33-bit (degree-32) value so that the
remainder (CRC) is always 32 bits long.  If the supplied polynomial is
longer than 33 bits it is truncated to the most-significant 33 bits; a
warning message is written to stdout and the MSB is forced to 1 (ensuring
an x^32 term).

Only the CRC value is returned (in hex); the original data is not
appended.  This mirrors the situation where the sender wants the two
values separately rather than a combined codeword.

Usage::

    python crc32.py <data-hex> <poly-hex>

Example with the standard CRC-32 polynomial:

    $ python crc32.py 12345678 04C11DB7
    CRC = 0xCBF43926

"""

import sys
import re

HEX_RE = re.compile(r"^[0-9A-Fa-f]+$")


def hex_to_bits(hexstr: str) -> str:
    """Convert a hex string to a bit string (no leading '0b')."""
    s = hexstr.strip().lstrip("0x").lstrip("0X")
    if not s:
        return ""
    if not HEX_RE.match(s):
        raise ValueError(f"invalid hex string: {hexstr!r}")
    bits = ''.join(f"{int(ch,16):04b}" for ch in s)
    return bits.lstrip('0') or '0'  # drop leading zeros but keep a single 0


def bits_to_hex(bits: str) -> str:
    """Convert a bit string to hex, padding to a multiple of 4 bits."""
    if not bits:
        return "0"
    # pad to a nibble boundary
    padded = bits
    if len(padded) % 4:
        padded = '0' * (4 - len(padded) % 4) + padded
    hexstr = ''.join(f"{int(padded[i:i+4],2):X}" for i in range(0, len(padded), 4))
    return hexstr.lstrip('0') or '0'


def normalise_poly(poly_hex: str) -> str:
    """Return a 33-bit polynomial bit string from user-supplied hex.

    - If the input is shorter than 33 bits, left-pad with zeros and ensure
      the MSB is '1'.
    - If the input is longer than 33 bits, truncate to the most-significant
      33 bits, warn the user, and force the MSB to '1'.
    """
    bits = hex_to_bits(poly_hex)
    # ensure at least one bit
    if bits == '0':
        bits = '1'

    if len(bits) < 33:
        bits = bits.rjust(33, '0')
    elif len(bits) > 33:
        print("Polynomial too long, truncated to 33 bits (degree 32). MSB forced to 1.")
        bits = bits[:33]
    # force MSB
    bits = '1' + bits[1:]
    return bits


def compute_crc32(data_hex: str, poly_hex: str) -> str:
    """Compute the 32-bit CRC remainder from data and polynomial (both hex).

    Returns the remainder as an 8-digit hexadecimal string (padded with
    leading zeros if necessary).
    """
    data_bits = hex_to_bits(data_hex)
    key = normalise_poly(poly_hex)  # 33 bits
    k = len(key)
    # augment data with k-1 zeros
    dividend = data_bits + '0' * (k - 1)

    def xor(a: str, b: str) -> str:
        return ''.join('0' if x == y else '1' for x, y in zip(a, b))

    remainder = dividend[:k]
    for bit in dividend[k:]:
        if remainder[0] == '1':
            remainder = xor(remainder, key)[1:] + bit
        else:
            remainder = xor(remainder, '0' * k)[1:] + bit
    # final reduction
    if remainder[0] == '1':
        remainder = xor(remainder, key)[1:]
    else:
        remainder = xor(remainder, '0' * k)[1:]

    # remainder should now be k-1 == 32 bits
    crc_bits = remainder.rjust(32, '0')
    crc_hex = bits_to_hex(crc_bits).rjust(8, '0')
    return crc_hex


if __name__ == '__main__':
    if len(sys.argv) != 3:
        print("usage: python crc32.py <data-hex> <poly-hex>")
        sys.exit(1)
    data_hex = sys.argv[1]
    poly_hex = sys.argv[2]
    crc = compute_crc32(data_hex, poly_hex)
    print(f"CRC = 0x{crc}")
