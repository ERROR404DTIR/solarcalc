# SolarCalc

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB) ![Dependencies](https://img.shields.io/badge/dependencies-none-16A34A) ![License](https://img.shields.io/badge/license-MIT-blue)

<p align="center"><img src="assets/banner.svg" alt="SolarCalc animated banner" width="100%"></p>

SolarCalc integrates measured global horizontal irradiance over time and applies a declared system capacity and performance ratio. It is designed for quick analysis of logged data, not for equipment sizing.

## Features
- Integrates adjacent irradiance samples with the trapezoidal rule.
- Requires strictly increasing ISO 8601 timestamps.
- Reports total and per-day estimated energy in kWh.
- Keeps the performance ratio explicit and user-configurable.

## Quick start
Python 3.10+; Python standard library only.

```bash
python3 main.py irradiance.csv --capacity-kwp 4.2 --performance-ratio 0.82
python3 main.py irradiance.csv --capacity-kwp 2 --performance-ratio 0.8 --json
python3 main.py --self-test
python3 -m unittest discover -s tests -v
```

## Input and output
CSV columns: timestamp,ghi_w_m2. At least two samples are required. The timestamps determine each integration interval.

## Scope
The result is an estimate based on supplied irradiance and assumptions. It does not model shading, temperature, inverter limits, orientation or grid export.

## Layout
- `main.py` - command-line application.
- `tests/test_main.py` - synthetic regression tests.
- `assets/banner.svg` - lightweight animated project graphic.
- `.github/workflows/tests.yml` - automated test workflow.

## Contributing
Include a small synthetic fixture and an expected result with bug reports. Keep processing local and add regression tests for new behavior.

## License
MIT. See [LICENSE](LICENSE).

More projects and notes: [error404dt.ir](https://error404dt.ir).
