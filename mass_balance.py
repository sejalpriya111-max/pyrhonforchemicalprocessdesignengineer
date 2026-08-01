def calculate_mixed_concentration(stream1_mass, stream2_mass, stream1_concentration, stream2_concentration):
    total_mass = stream1_mass + stream2_mass
    component_a_mass = (stream1_mass * stream1_concentration / 100) + (stream2_mass * stream2_concentration / 100)
    mixed_concentration = (component_a_mass / total_mass) * 100
    return total_mass, component_a_mass, mixed_concentration


def main():
    print("Mixing Mass Balance Calculator")

    try:
        stream1_mass = float(input("Enter mass flow of stream 1 (kg/h): "))
        stream2_mass = float(input("Enter mass flow of stream 2 (kg/h): "))
        stream1_concentration = float(input("Enter concentration of component A in stream 1 (%): "))
        stream2_concentration = float(input("Enter concentration of component A in stream 2 (%): "))
    except ValueError:
        print("Please enter valid numeric values.")
        return

    total_mass, component_a_mass, mixed_concentration = calculate_mixed_concentration(
        stream1_mass, stream2_mass, stream1_concentration, stream2_concentration
    )

    print(f"Total mass flow: {total_mass:.2f} kg/h")
    print(f"Mass of component A in the mix: {component_a_mass:.2f} kg/h")
    print(f"Mixed concentration of component A: {mixed_concentration:.2f}%")


if __name__ == "__main__":
    main()
