"""
instrument_reader.py
--------------------
Practice file for the BU-KABlab Git Workshop.

This module simulates reading from a pressure sensor (like those used
in the PANDA / ASMI setups). It converts a raw ADC count from the
sensor into a physical pressure value in kPa.

Hardware context:
  - Sensor output: 12-bit ADC (0 to 4095 counts)
  - Full-scale range: 0 to 40.95 kPa
  - Scale factor:    40.95 / 4095 = 0.01 kPa per count

There is a bug somewhere in this file.
Your job: find it, fix it, and submit a pull request.
"""

# ── Configuration ────────────────────────────────────────────────────────────

SENSOR_NAME = "pressure_sensor_A"
SCALE_FACTOR = 0.01          # kPa per ADC count  (40.95 kPa / 4095 counts)
UNITS = "kPa"
ADC_MAX = 4095               # 12-bit ADC maximum
PRESSURE_LIMIT = 40.95       # kPa — hardware safe limit

# ── Simulated raw ADC data (stand-in for actual hardware reads) ───────────────

SIMULATED_READINGS = [1024, 2048, 3000, 512, 4095, 0, 750]


# ── Sensor functions ──────────────────────────────────────────────────────────

def read_raw_adc():
    """
    In a real setup this would query the hardware over USB/serial.
    For the workshop, we cycle through SIMULATED_READINGS instead.
    """
    import random
    return random.choice(SIMULATED_READINGS)


def convert_to_pressure(raw_adc):
    """
    Convert a raw ADC count to pressure in kPa.

    Parameters
    ----------
    raw_adc : int
        Raw ADC value from the sensor (0 to 4095).

    Returns
    -------
    float
        Pressure in kPa.

    >>> convert_to_pressure(0)
    0.0
    >>> convert_to_pressure(4095)
    40.95
    >>> convert_to_pressure(2048)
    20.48
    """
    # ── BUG IS ON THE NEXT LINE ──────────────────────────────────────────────
    return raw_adc             # <-- should be: return raw_adc * SCALE_FACTOR
    # ─────────────────────────────────────────────────────────────────────────


def check_pressure_limit(pressure_kpa):
    """
    Return True if pressure is within the safe operating range.
    Raises a ValueError if the reading is negative (sensor fault).
    """
    if pressure_kpa < 0:
        raise ValueError(f"Negative pressure reading ({pressure_kpa} kPa) — check sensor connection.")
    return pressure_kpa <= PRESSURE_LIMIT


def read_and_report():
    """
    Full pipeline: read raw ADC -> convert -> safety check -> print report.
    This is the function called by the main experiment script.
    """
    raw = read_raw_adc()
    pressure = convert_to_pressure(raw)
    safe = check_pressure_limit(pressure)

    print(f"  Sensor : {SENSOR_NAME}")
    print(f"  Raw ADC: {raw} counts")
    print(f"  Pressure: {pressure:.2f} {UNITS}")
    print(f"  Status : {'OK' if safe else 'OVER LIMIT'}")
    print()

    return pressure


# ── Entry point ───────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("=" * 40)
    print("  BU-KABlab Instrument Reader")
    print("  Git Workshop Practice File")
    print("=" * 40)
    print()

    print("Running 5 sample readings...\n")
    for i in range(5):
        print(f"Reading {i + 1}:")
        reading = read_and_report()

    print("Done.")
    print()
    print("If pressure values look wrong (in the thousands),")
    print("you have found the bug. Fix it and open a PR!")
