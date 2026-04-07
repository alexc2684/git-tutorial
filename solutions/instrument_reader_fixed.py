"""
instrument_reader_fixed.py
--------------------------
PRESENTER COPY — do not share with students before the workshop.

This is the corrected version of instrument_reader.py.
The only change is on line 64: added * SCALE_FACTOR.
"""

SENSOR_NAME = "pressure_sensor_A"
SCALE_FACTOR = 0.01
UNITS = "kPa"
ADC_MAX = 4095
PRESSURE_LIMIT = 40.95

SIMULATED_READINGS = [1024, 2048, 3000, 512, 4095, 0, 750]


def read_raw_adc():
    import random
    return random.choice(SIMULATED_READINGS)


def convert_to_pressure(raw_adc):
    """
    >>> convert_to_pressure(0)
    0.0
    >>> convert_to_pressure(4095)
    40.95
    >>> convert_to_pressure(2048)
    20.48
    """
    # FIXED: multiply by SCALE_FACTOR to convert counts -> kPa
    return raw_adc * SCALE_FACTOR


def check_pressure_limit(pressure_kpa):
    if pressure_kpa < 0:
        raise ValueError(f"Negative pressure reading ({pressure_kpa} kPa) — check sensor connection.")
    return pressure_kpa <= PRESSURE_LIMIT


def read_and_report():
    raw = read_raw_adc()
    pressure = convert_to_pressure(raw)
    safe = check_pressure_limit(pressure)

    print(f"  Sensor : {SENSOR_NAME}")
    print(f"  Raw ADC: {raw} counts")
    print(f"  Pressure: {pressure:.2f} {UNITS}")
    print(f"  Status : {'OK' if safe else 'OVER LIMIT'}")
    print()

    return pressure


if __name__ == "__main__":
    print("=" * 40)
    print("  BU-KABlab Instrument Reader (FIXED)")
    print("=" * 40)
    print()
    for i in range(5):
        print(f"Reading {i + 1}:")
        read_and_report()
    print("Done. Values should now be between 0 and 40.95 kPa.")
