def calculate_volumetric_flow(mass_flow, density):
    return mass_flow / density


def main():
    print("Process Flow Calculator")

    try:
        mass_flow = float(input("Enter mass flow rate (kg/h): "))
        density = float(input("Enter density (kg/m3): "))
    except ValueError:
        print("Please enter valid numeric values.")
        return

    volumetric_flow = calculate_volumetric_flow(mass_flow, density)

    print(f"Mass flow rate: {mass_flow:.2f} kg/h")
    print(f"Density: {density:.2f} kg/m3")
    print(f"Volumetric flow rate: {volumetric_flow:.2f} m3/h")


if __name__ == "__main__":
    main()
