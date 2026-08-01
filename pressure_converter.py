def convert_pressure(pressure_bar):
    pressure_kpa = pressure_bar * 100
    pressure_psi = pressure_bar * 14.5038
    return pressure_kpa, pressure_psi


def main():
    print("Pressure Unit Converter")

    try:
        pressure_bar = float(input("Enter pressure in bar: "))
    except ValueError:
        print("Please enter a valid pressure value.")
        return

    pressure_kpa, pressure_psi = convert_pressure(pressure_bar)

    print(f"Pressure in bar: {pressure_bar}")
    print(f"Pressure in kPa: {pressure_kpa:.2f}")
    print(f"Pressure in psi: {pressure_psi:.2f}")


if __name__ == "__main__":
    main()
