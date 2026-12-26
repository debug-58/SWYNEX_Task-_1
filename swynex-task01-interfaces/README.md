# Swynex Technologies — Embedded Systems Internship (Curriculum V2 / Task 01)

## Assignment: Define Interfaces (Simulated Sensor Monitor)

This repository contains the interface specification, validation test suite, observed evidence, and supporting virtual sensor simulation files for **Task 01: Define Interfaces**.

---

## Folder Structure

```text
swynex-task01-interfaces/
├── original/
│   ├── mock-input.json          # Untouched original synthetic practice input (24 records, 6 fields)
│   └── data-dictionary.csv      # Untouched original field reference (6 fields)
├── output/
│   ├── interface-spec.md        # Human-readable virtual sensor interface & units specification
│   ├── interface-spec.json      # Machine-readable JSON Schema (Draft-07)
│   ├── validation-results.csv   # Structured validation table (Expected vs Observed + Evidence)
│   └── validation-log.txt       # Raw console execution evidence from validate_interfaces.py
├── wokwi/
│   ├── diagram.json             # Optional Wokwi ESP32 + DHT22 + Potentiometer virtual circuit
│   └── sketch.ino               # Virtual firmware printing JSON payloads for TC-01, TC-02, TC-03
├── validate_interfaces.py       # Reproducible Python 3 validation script (standard library only)
└── README.md                    # Documentation, assumptions, limitations, and reproduction steps
```

---

## Tools Used
* **Python 3** (standard library only: `json`, `re`, `datetime`) — for offline schema validation and evidence logging.
* **Markdown & JSON Schema (Draft-07)** — for documenting the interface contract.
* **Wokwi Online ESP32 Simulator** (optional virtual hardware demo) — for illustrating virtual sensor JSON serial output.

---

## How to Reproduce
1. Clone or unzip this project folder locally.
2. Run the validation script from the project root:
   ```bash
   python3 validate_interfaces.py
   ```
3. Compare the console output against `output/validation-log.txt` and `output/validation-results.csv`.
4. *(Optional)* To test the virtual sensor output in Wokwi, open [wokwi.com/esp32](https://wokwi.com/esp32), paste `wokwi/diagram.json` and `wokwi/sketch.ino`, and run the simulation to view the Serial Monitor output.

---

## Assumptions
* All data in `original/mock-input.json`, `original/data-dictionary.csv`, and synthetic test cases (`TC-02`, `TC-03`) are fictional practice data.
* `sample_id` is preserved strictly as text and `timestamp` follows UTC ISO-8601 format per `original/data-dictionary.csv`.
* Virtual engineering units (`V` for voltage, `mA` for current, `°C` for temperature) were defined as documented assumptions because raw records store numeric practice values without a `unit` field.
* Missing or `null` values are preserved and flagged rather than silently replaced with `0`.

---

## Limitations
* Operates strictly offline/locally on synthetic practice records; does not connect to physical sensors, cloud IoT platforms, or live accounts.
* Validates single-record schema compliance and static bounds `[0, 100]` rather than time-series drift, sensor calibration curves, or hardware sampling jitter.

---

## Submission Hygiene
* No passwords, API keys, cloud tokens, or personal information are included in any file.
* Original input files remain untouched inside `original/`.
