def check_hemoglobin():
    sex = input("Enter biological sex (male/female): ").lower()
    value = float(input("Enter hemoglobin value (g/l): "))

    if sex == "female":
        low, high = 117, 155
    elif sex == "male":
        low, high = 134, 167
    else:
        print("Invalid input.")
        return

    if value < low:
        print("Hemoglobin value is low.")
    elif value <= high:
        print("Hemoglobin value is normal.")
    else:
        print("Hemoglobin value is high.")


check_hemoglobin()
