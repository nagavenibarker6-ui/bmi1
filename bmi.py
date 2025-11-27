import sys
if len(sys.argv) == 3:
    print("User provided values:")
    weight = float(sys.argv[1])     # in kg
    height = float(sys.argv[2])     # in meters
else:
    print("No input given -- using default values:")
    weight = 60.0     # default weight in kg
    height = 1.60     # default height in meters
bmi = weight / (height * height)
print("Weight (kg):", weight)
print("Height (m):", height)
print("BMI:", round(bmi, 2))
