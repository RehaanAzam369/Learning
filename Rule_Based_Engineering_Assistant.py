def stress_calculator(force, area):

    """
    Calculate the stress given force and area.

    Parameters:
    force (float): The applied force in Newtons.
    area (float): The cross-sectional area in square meters.

    Returns:
    float: The calculated stress in Pascals.
    """
    if area <= 0:
        raise ValueError("Area must be greater than zero.")
    stress = force / area
    return stress
def strain_calculator(original_length, change_in_length): 
    """
    Calculate the strain given original length and change in length.

    Parameters:
    original_length (float): The original length in meters.
    change_in_length (float): The change in length in meters.

    Returns:
    float: The calculated strain.
    """
    if original_length <= 0:
        raise ValueError("Original length must be greater than zero.")
    strain = change_in_length / original_length
    return strain
def factor_of_safety_calculator(ultimate_strength, working_stress):
    """
    Calculate the factor of safety given ultimate strength and working stress.

    Parameters:
    ultimate_strength (float): The ultimate strength in Pascals.
    working_stress (float): The working stress in Pascals.

    Returns:
    float: The calculated factor of safety.
    """
    if working_stress <= 0:
        raise ValueError("Working stress must be greater than zero.")
    factor_of_safety = ultimate_strength / working_stress
    return factor_of_safety
def main():
    print("What do you want to calculate?")
    print("1. Stress")
    print("2. Strain")
    print("3. Factor of Safety")

    choice = input("Enter the number of your choice: ")
    if choice == '1':
        force = float(input("Enter the applied force(N):"))
        area = float(input("Enter the cross-sectional area(m^2):"))
        stress = stress_calculator(force, area)
        print(f"The calculated stress is {stress} Pa.")
    elif choice == '2':
        original_length = float(input("Enter the original length(m):"))
        change_in_length = float(input("Enter the change in length(m):"))
        strain = strain_calculator(original_length, change_in_length)
        print(f"The calculated strain is {strain}.")
    elif choice == '3':
        ultimate_strength = float(input("Enter the ultimate strength(Pa):"))
        working_stress = float(input("Enter the working stress(Pa):"))
        factor_of_safety = factor_of_safety_calculator(ultimate_strength, working_stress)
        print(f"The calculated factor of safety is {factor_of_safety}.")
if __name__ == "__main__":
    main()