# Penmobil

A Python scaffold for a modular authorized-security-testing suite.

## Current status

Early development scaffold. The command-line parser accepts `scan`, `exploit`, and `report`, but module loading and execution are not implemented. Running a command currently prints an initialization message; it does not perform a scan, exploit, or report.

No production readiness, complete test coverage, or operational capability is claimed.

## Current structure

- `penmobil.py` - command-line argument parsing
- `core/scanner.py` - abstract scanner interface
- `modules/` - reserved for future modules
- `utils/` - reserved for future utilities
- `requirements.txt` - preliminary dependency notes requiring cleanup before use
- `LICENSE` - MIT license

The current entry point and abstract scanner use only the Python standard library. Do not treat the preliminary dependency file as a validated installation manifest.

## Inspect the interface

```bash
python3 penmobil.py --help
python3 penmobil.py scan -t 192.0.2.1
python3 -m py_compile penmobil.py core/scanner.py
```

The address `192.0.2.1` is reserved for documentation. The example only demonstrates the command-line parser and does not contact that address.

## Next implementation steps

- Define authorized module interfaces and result schemas
- Implement and test a benign local scanner first
- Replace the preliminary dependency notes with a validated manifest
- Add unit tests and continuous integration
- Add explicit scope checks and safe error handling before enabling active tests

Use this project only on systems you own or have explicit written permission to assess.
