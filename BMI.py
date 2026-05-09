height = float(input("Enter your height (in meters): "))
weight = float(input("Enter your weight (in kilograms): "))
bmi = weight / (height ** 2)
print(f"\nYour BMI is: {bmi:.2f}")
if bmi < 18.5:
    print("Health Advice: You are underweight. Consider improving nutrition and exercising regularly.")
elif 18.5 <= bmi < 25:
    print("Health Advice: You have a normal weight. Keep up the good work!")
elif 25 <= bmi < 30:
    print("Health Advice: You are overweight. Consider improving your diet and exercising more.")
else:
    print("Health Advice: You are obese. Consider consulting a healthcare professional for advice.")