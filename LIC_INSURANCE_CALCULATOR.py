                                                          """Version - 1"""
"""LIC INSURANCE CALCULATOR"""

print("Welcome to the LIC insurance calculator program!")
print("\n")

print("https://liccalculators.net/") # Reference for official LIC premium rates and calculations
print("\n")
# disclaimer about the estimation nature of the calculator
print("Disclaimer: This LIC Calculator gives a generic estimation. Exact premium depends on official LIC tabular rates and underwriting rules.")
print("\n")

# Show all available plan options to the user
print("Please select the plan type:")
print("1. Money back plan")
print("2. Endowment plan")
print("3. Whole life plan")
print("4. Pension plan")
print("5. Term Assurance plan")
print("\n")

plan_type = int(input("Enter the plan type (1-5): "))
print("\n")

# Set the premium rate based on the selected plan
match plan_type:
    case 1:
        print("you have selected the Money back plan.")
        rate = 0.05  # 5% rate
    case 2:
        print("you have selected the Endowment plan.")
        rate = 0.06  # 6% rate
    case 3:
        print("you have selected the Whole life plan.")
        rate = 0.07  # 7% rate
    case 4:
        print("you have selected the Pension plan.")
        rate = 0.04  # 4% rate
    case 5:
        print("you have selected the Term Assurance plan.")
        rate = 0.03  # 3% rate
    case _:
        print("Invalid plan type selected. Please select a valid plan type (1-5).")
        exit()

print("\n")

# Calculate base premium using sum assured and rate
sum_assured = float(input("Please enter the sum assured amount: "))
premium = sum_assured * rate
print(f"\nThe premium amount for the selected plan is: {premium:.2f}")
print("\n")

# Apply age-based discount on premium
age = int(input("Enter your age: "))
print("\n")
if age <= 18:
    # Young applicants get 10% discount
    print("You are eligible for a discount of 10% on the premium amount.")
    premium *= 0.9
elif age >= 60:
    # Senior citizens get 15% discount
    print("you are eligible for a discount of 15% on the premium amount.")
    premium *= 0.85

elif 19 <= age < 60:
    print("you are eligible for a discount of 5% on the premium amount.")
    premium *= 0.95
else:
    print("You are not eligible for any discount on the premium amount.")



# Calculate total premium for the entire policy duration
years = int(input("Enter the number of years you want to pay the premium: "))
total_premium = premium * years


# Apply gender-based discount on total premium
gender = input("Enter your gender (M/F/OTHER): ")
print("\n")
if gender == 'M':
    print("You are eligible for a discount of 5% on the total premium amount.")
    total_premium *= 0.95  # 5% off for male
elif gender == 'F':
    print("You are eligible for a discount of 10% on the total premium amount.")
    total_premium *= 0.9   # 10% off for female
elif gender == 'OTHER':
    print("You are eligible for a discount of 7% on the total premium amount.")
    total_premium *= 0.93  # 7% off for other gender
else:
    print("You are not eligible for any discount on the total premium amount.")

print("\n")

# Check for pre-existing medical conditions — affects eligibility
medical_condition = input("Do you have any pre-existing medical conditions? (Y/N/UNKNOWN): ")
print("\n")
if medical_condition == 'Y':
    # No discount if person has medical conditions
    print("You are not eligible for any discount on the total premium amount.")
elif medical_condition == 'N':
    print("You are eligible for a discount of 5% on the total premium amount.")
    total_premium *= 0.95  # healthy person gets 5% off
elif medical_condition == 'UNKNOWN':
    print("Since you are unsure about your medical condition, you are not eligible for any discount on the total premium amount.")

else:
    print("Invalid input. Please enter Y or N.")
    exit()
print("\n")
# Smoking habit also affects the premium
smoke = input("Do you smoke? (Y/N): ")
print("\n")
if smoke == 'Y  ':
    # Smokers are high risk so no discount
    print("You are not eligible for any discount on the total premium amount.")
elif smoke == 'N':
    print("You are eligible for a discount of 5% on the total premium amount.")
    total_premium *= 0.95  # non-smokers get 5% off
elif smoke == 'UNKNOWN':
    print("Since you are unsure about your smoking habit, you are not eligible for any discount on the total premium amount.")
else:
    print("Invalid input. Please enter Y or N.")
    exit()
    print("\n")

# Show payment breakdown in different frequencies
print("your annual premium amount is:",total_premium / years)

print("your half yearly premium amount is: ",total_premium / years * 0.5)

print("your quarterly premium amount is: ",total_premium / (years * 4))

print("your monthly premium amount is: ",total_premium / (years * 12))

print("your weekly premium amount is: ",total_premium / (years * 52))

print("your daily premium amount is: ",total_premium / (years * 365))


# Important disclaimer
print("Disclaimer: This LIC Calculator gives a generic estimation. Exact premium depends on official LIC tabular rates and underwriting rules.")
print("\n")

print("https://liccalculators.net/") # Reference for official LIC premium rates and calculations

print("Thank you for using the LIC insurance calculator program! We hope this helps you make an informed decision about your insurance needs.")
