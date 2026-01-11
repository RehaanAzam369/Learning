def validate_inputs(force, area):
    if force is None or area is None:
        return False, "Input missing."
    #Check for non-physical values
    if force < 0 or area <= 0:
        return False, "Non-physical values detected."
    if area <=0:
        return False, "Area must be greater than zero."
    return True, "Inputs are valid."
def calculate_stress(force, area):
    stress = force/area
    return stress
print("Engineering Input Validation Agent")
print("Problem: Stress Calculation")
force = float(input("Enter the force applied (in N): "))
area = float(input("Enter the area over which the force is applied (in m^2): "))
is_valid, message = validate_inputs(force, area)
if is_valid:
    stress = calculate_stress(force, area)
    print(f"The calculated stress is: {stress} Pa")
else:
    print(f"Input Error: {message}")