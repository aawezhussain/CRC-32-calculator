"""Simple reference script to compute a standard CRC-32 value.

This small helper is used during development to verify that our custom
implementation produces correct results when given the common CRC-32
generator polynomial.  It uses Python's built-in `binascii.crc32`
function and prints the result for a hard-coded test string.

Rename or modify this script as needed when testing other inputs.
"""

import binascii

# example data used for quick sanity checks
data = bytes.fromhex('12345678')
print('reference crc32: 0x%X' % (binascii.crc32(data) & 0xffffffff))
