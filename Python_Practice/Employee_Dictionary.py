# Employee Database
Employees = []
n = int(input("How many Employees?"))

for i in range(n):
    Employee = {}
    Employee["ID"] = input("Enter the Employee ID:")
    Employee["Name"] = str(input("Enter the Employee Name:"))
    Employee["Working Days"] = int(input("Total Working Days:"))
    Employee["Present Days"] = int(input("Enter the Number of Days the Employee had worked:"))
    Employee["Daily Salary"] = float(input("Enter the Daily Salary of the Employee:"))
    #Performance Analysis
    Employee["Performance Score"] = int(input("Enter the Performance Score of the Employee: "))

    Employees.append(Employee)

print(Employees)

# Display the Result

for emp in Employees:
    print(f"ID: {emp['ID']}")
    print(f"Name: {emp['Name']}")
    print(f"Attendance: {emp['Present Days']}/{emp['Working Days']}")
    AP = emp['Present Days'] / emp['Working Days'] * 100
    if AP > 90 and emp['Performance Score'] > 90:
        Bonus = 1000
    elif 80<=AP<=90 and emp['Performance Score'] > 90:
        Bonus = 500
    else:
        Bonus = 0
    GH = f"{AP:.2f}"
    print("Attendance Percentage: ",GH)
    print(f"Performance Score: {emp['Performance Score']}")
    print(f"Salary: ₹{emp['Daily Salary']}")
    Total_Salary = emp['Present Days'] * emp['Daily Salary'] 
    Final_Salary = Total_Salary + Bonus
    print("Total Salary: ₹", Total_Salary)
    print("Bonus: ₹", Bonus)
    print("Final Salary: ₹", Final_Salary)
    print("-" * 30)






