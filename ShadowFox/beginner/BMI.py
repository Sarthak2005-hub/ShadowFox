h = float(input("Enter height: "))
w = float(input("Enter weight: "))

bmi = w / (h * h)

if bmi >= 30:
    print("Obesity")
elif bmi >= 25:
    print("Overweight")
elif bmi >= 18.5:
    print("Normal")
else:
    print("Underweight")