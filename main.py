print("Welcome to my Weekly Payroll program!!")

# Get inputs from user
employeeID = input("Enter employee ID: ")
hoursWorked = float(input("Enter hours worked: "))
hourlyRate = float(input("Enter hourly rate: $"))
federalRate = float(input("Enter federal withholding rate (%): "))

# Calculate payroll
grossPay = hoursWorked * hourlyRate
federalTax = (grossPay * federalRate) / 100
netPay = grossPay - federalTax

# Show results
print("\nYour Payroll Summary:")
print(f"Total Gross Pay: ${grossPay:.2f}")
print(f"Federal Tax Withholding: ${federalTax:.2f}")
print(f"Net Pay: ${netPay:.2f}")

print("\nThank you for using my Weekly Payroll program!!")