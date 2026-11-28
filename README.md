# Bitmask Calculator

Inspect an integer mask at a selected width or combine several masks with bitwise OR. Output includes padded binary/hexadecimal forms, set bit positions (0-based), and population count. Values outside the chosen width and negative values are rejected.

```powershell
python bitmask_calculator.py inspect 0b10100100 --width 8
python bitmask_calculator.py or 0x03 0x80 --width 8
```

Accepts decimal, `0x` hexadecimal, and `0b` binary input. Width is 1–128 bits. Requires Python 3.10+ and the standard library only.

Run tests with `python -m unittest discover -s tests -v`.
