# Exercise 1 – Convert Celsius to Fahrenheit

print("----- Exercise 1: Temperature Converter -----")
temp_c = float(input("Type temperature in Celsius: "))
temp_f = (temp_c * 9/5) + 32
print(f"{temp_c}°C equals {temp_f}°F")


# Exercise 2 – Volume of Cylinder

print("\n----- Exercise 2: Cylinder Calculator -----")
h = int(input("Enter cylinder height: "))
r = int(input("Enter cylinder radius: "))
circle_area = r * r * 3.14
cyl_volume = circle_area * h
print(f"Calculated area: {circle_area}")
print(f"Calculated volume: {cyl_volume}")


# # Exercise 3 – Feet to Meter Conversion

print("\n----- Exercise 3: Length Conversion -----")
ft = float(input("Enter feet value: "))
mt = ft * 0.305
print(f"{ft} ft = {mt} meters")


# # Exercise 4 – Pounds to Kilograms

print("\n----- Exercise 4: Weight Conversion -----")
lbs = float(input("Enter weight in pounds: "))
kg = lbs * 0.454
print(f"{lbs} lbs equals {kg} kg")


# # Exercise 5 – Tip Estimator

print("\n----- Exercise 5: Tip Estimator -----")
bill = int(input("Enter bill amount: "))
tip_percent = int(input("Enter tip percentage: "))
tip_amount = bill * (tip_percent / 100)
final_bill = bill + tip_amount
print(f"Tip amount: {tip_amount}")
print(f"Total bill: {final_bill}")


# # Exercise 6 – Salary Report

print("\n----- Exercise 6: Salary Report -----")
emp_name = input("Employee name: ")
worked_hours = float(input("Hours worked: "))
rate = float(input("Hourly wage: "))
federal_rate = float(input("Federal tax rate: "))
state_rate = float(input("State tax rate: "))

gross = worked_hours * rate
fed_tax = gross * federal_rate
state_tax = gross * state_rate
deductions = fed_tax + state_tax
take_home = gross - deductions

print(f"\nName: {emp_name}")
print(f"Hours: {worked_hours}")
print(f"Hourly Pay: ${rate}")
print(f"Gross Salary: ${gross}")
print("Tax Details:")
print(f"  Federal Tax ({federal_rate * 100}%): ${fed_tax}")
print(f"  State Tax ({state_rate * 100}%): ${state_tax}")
print(f"  Total Taxes: ${deductions}")
print(f"Final Salary: ${take_home}")


# # Exercise 7 – Investment Calculator

print("\n----- Exercise 7: Investment Growth -----")
principal = float(input("Enter starting amount: "))
interest = float(input("Enter yearly interest rate: "))
yrs = int(input("Enter investment years: "))

monthly_interest = interest / 1200
total_months = yrs * 12
final_value = principal * ((1 + monthly_interest) * total_months)

print(f"Final investment value: {final_value}")


# # Exercise 8 – Miles to KM

print("\n----- Exercise 8: Distance Conversion -----")
mi = float(input("Enter miles: "))
km = mi / 0.6213
print(f"{mi} miles = {km} kilometers")
