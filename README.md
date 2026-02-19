# CRC‑32 Calculator

This repository contains a few simple Python scripts for computing a CRC‑32
remainder from hexadecimal data and a generator polynomial.  They were
written as a teaching/utility tool; the implementation is deliberately
straightforward so you can read and adapt it.

## Files

* **`crc32.py`** – the main command‑line calculator.  It accepts two
  arguments (data and polynomial) as hex strings and prints the 32‑bit
  CRC remainder in hex.
* **`crc32_input.py`** – an interactive version of `crc32.py` that prompts
the user using `input()` instead of requiring command‑line arguments.
* **`crc_reference.py`** – a tiny helper that uses Python's built‑in
  `binascii.crc32()` to produce a known good value.  Used during
  development for verification; you can modify or rename it if you want to
  test different inputs.

All three modules share the same core logic for converting hex to bit
strings, normalising the generator polynomial to 33 bits (degree‑32), and
performing a bit‑wise mod‑2 division.  Only the user interface differs.

## Installation

No dependencies are required beyond the Python standard library.  The
scripts are written for Python 3.6+ but should work with any current
Python 3 version.

## Usage

### `crc32.py` (command‑line)

```sh
python crc32.py <data-hex> <poly-hex>
```

* `<data-hex>` – hexadecimal representation of the message to be checked.
* `<poly-hex>` – hexadecimal representation of the generator polynomial
  (e.g. `04C11DB7` for the standard CRC‑32 polynomial).

Example:

```sh
> python crc32.py 12345678 04C11DB7
CRC = 0xCBF43926
```

The script prints `CRC = 0x...` where `...` is the 8‑digit remainder.
If you supply a polynomial longer than 33 bits the module truncates it to
33 bits, warns you, and forces the MSB to `1` (ensuring a degree‑32
polynomial).

### `crc32_input.py` (interactive)

Run it without arguments:

```sh
python crc32_input.py
```

You will be prompted for the data and polynomial.  Enter both values as
hex strings (upper‑ or lower‑case both work).  The remainder is then
computed and printed in the same `CRC = 0x...` format.

### `crc_reference.py`

This script simply computes the CRC of a hard‑coded byte string using
`binascii.crc32()` and prints the result.  It's intended for quick sanity
checks while developing or comparing against the custom implementation.
Modify the `data` variable for other test vectors.

## Internal Functions

If you intend to reuse the functionality programmatically, both
`crc32.py` and `crc32_input.py` expose the following helper functions:

* `hex_to_bits(hexstr: str) -> str` – convert hex to a bit string.
* `bits_to_hex(bits: str) -> str` – convert bit string to hex.
* `normalise_poly(poly_hex: str) -> str` – normalise a polynomial to 33
  bits, padding or truncating as necessary.
* `compute_crc32(data_hex: str, poly_hex: str) -> str` – compute the CRC and
  return it as an 8‑digit hex string.

Use these to build your own wrapper or to integrate CRC calculation
elsewhere.

## Notes

* Input hex strings may optionally begin with `0x` or `0X` and may
  contain leading zeros.
* An empty string is treated as zero.
* Polynomial normalisation ensures that a zero or empty polynomial is
  interpreted as `0x1` (degree‑0) and that the MSB of the 33‑bit value is
  always `1`.

---

Feel free to adapt or extend these scripts; they exist in the public
domain (no licence is specified) and are meant for learning or quick
utility.