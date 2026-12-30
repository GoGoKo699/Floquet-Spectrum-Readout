# Finite verification

Use Python 3.10 or later with NumPy. In the repository root run

```sh
python3 verification/verify.py
```

The script checks the odd-call rotation by direct matrix multiplication and integrates the two-level phase gap to compare a fixed drive with repeated draws. A successful run ends with `OK`. The assertions in [the script](verify.py) apply to the displayed finite cases. The general statements require the [proof](../science/result.md).
