# Virtual Sensor Monitor — Interface Specification

**Project:** Simulated Sensor Monitor (Swynex Technologies — Embedded Systems Internship, Curriculum V2 / Task 01)  
**Data Classification:** Synthetic practice data only (no real hardware, accounts, or personal information)

---

## 1. Input Source & Assumptions
* **Original Input Files:**
  * `original/mock-input.json` (24 synthetic records, 6 fields per record).
  * `original/data-dictionary.csv` (6 field definitions specifying `sample_id` as text, `timestamp` as ISO date/time, and `sensor`, `value`, `threshold`, `status` as fictional practice values).
* **Missing-Value Policy:** Missing, empty, or `null` values MUST **never** be silently replaced with `0` or default estimates. They must be explicitly preserved and flagged during validation.

---

## 2. Field Schema & Constraints

| Field Name | Data Type | Format / Example | Unit | Allowed Values / Constraints | Missing / Invalid Handling |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `sample_id` | String (preserve as text) | `SAMPLE-0001` | None (Identifier) | Non-empty, unique, matches `^SAMPLE-[0-9]{4}$` | Reject; flag `INVALID_SAMPLE_ID` or `MISSING_SAMPLE_ID` |
| `timestamp` | String | `2026-01-01T08:00:00Z` | UTC (ISO-8601) | Valid ISO-8601 UTC timestamp ending in `Z` | Do not auto-fill; flag `INVALID_TIMESTAMP` or `MISSING_TIMESTAMP` |
| `sensor` | String (Enum) | `"voltage"` | None | Must be one of: `voltage`, `current`, `temperature` | Reject; flag `UNKNOWN_SENSOR` |
| `value` | Number (`int`/`float`) or `null` | `42` | Dependent on `sensor` (see Section 3) | Finite number within operating bounds `[0, 100]` | Preserve `null` (do **not** replace with `0`); flag `MISSING_VALUE` |
| `threshold` | Number (`int`/`float`) | `60` | Matches `value` unit | Finite positive number (`> 0`) | Reject; flag `INVALID_THRESHOLD` or `MISSING_THRESHOLD` |
| `status` | String (Enum) | `"open"` | None | Must be one of: `open`, `pending`, `closed` | Reject; flag `INVALID_STATUS` |

---

## 3. Virtual Sensor Units & Embedded Interface Mapping

Because `original/data-dictionary.csv` labels `value` and `threshold` as fictional practice values without explicit physical units, the following virtual engineering units and typical embedded interfaces are defined for this system:

| Sensor Type | Virtual Unit | Record Count in Input | Observed `value` Range | Observed `threshold` Range | Typical Embedded Hardware Interface |
| :--- | :--- | :---: | :---: | :---: | :--- |
| `voltage` | Volts (`V`) | 8 | `19` – `87` V | `48` – `60` V | MCU ADC channel with resistive voltage divider |
| `current` | Milliamperes (`mA`) | 7 | `9` – `72` mA | `40` – `57` mA | Shunt resistor + current-sense IC (e.g., INA219 via I2C) |
| `temperature` | Degrees Celsius (`°C`) | 9 | `6` – `92` °C | `40` – `59` °C | Digital temperature sensor (e.g., DHT22 / DS18B20 via GPIO / 1-Wire) |

---

## 4. Threshold Evaluation Rule
* A valid sample with `value <= threshold` is within normal operating limits (`NORMAL`).
* A valid sample with `value > threshold` indicates a threshold breach (`ALERT_EXCEEDED`).
* Threshold evaluation is skipped whenever `value` is `null` or any schema constraint fails.

---

## 5. Change Log
* Created formal 6-field schema and virtual sensor unit mapping from `original/data-dictionary.csv` and `original/mock-input.json` without modifying the original input files.
* Added machine-readable JSON Schema (`output/interface-spec.json`) and automated validation script (`validate_interfaces.py`).
