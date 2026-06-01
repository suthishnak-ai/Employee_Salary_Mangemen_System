class Employee:
    def __init__(self,Employee_ID,Employee_Name,Department,Basic_Salary,Bonus,Deduction):
        self.Employee_ID = Employee_ID
        self.Employee_Name = Employee_Name
        self.Department = Department
        self.Basic_Salary = Basic_Salary
        self.Bonus = Bonus
        self.Deduction = Deduction
        self.Final_Salary = self.Calculate_salary()

    def Calculate_salary(self):
        return self.Basic_Salary+self.Bonus-self.Deduction

class Employee_Manager():
    Emp_details = []
    def Add_employee_details(self,emp):
        self.Emp_details.append({"Employee_ID":emp.Employee_ID,
                                 "Employee_Name":emp.Employee_Name,
                                 "Department":emp.Department,
                                 "Basic_Salary":emp.Basic_Salary,
                                 "Bonus":emp.Bonus,
                                 "Deduction":emp.Deduction,
                                 "Final_Salary":emp.Final_Salary})
    def View_employee_details(self):
        if len(self.Emp_details)<1:
            print("Employee details empty")
        else:
            for emp in self.Emp_details:
                print(emp)
                print("-"*40)

    def update_salary(self,id,sal):
        for emp in self.Emp_details:
            if emp["Employee_ID"]== id:
                emp["Basic_Salary"]=sal
                emp["Final_Salary"]=(emp["Basic_Salary"]+emp["Bonus"]-emp["Deduction"])
                print("salary updated Successfully")

    def Search_emp(self):
        user=input("Do you want search employees by ID(ID) /by name(Name)")
        if user == "ID":
            id=input("Enter Employee ID: ")
            for emp in self.Emp_details:
                if emp["Employee_ID"]== id:
                    print(emp)
        elif user=="Name":
            name=input("Enter Employee Name: ")
            for emp in self.Emp_details:
                if emp["Employee_Name"]==name:
                    print(emp)





Manager=Employee_Manager()
name=input('Enter your name: ')
menu=(f"\nHi {name} let me know what is you need?\n"
      f"1 Do you want add emplayees(Add)?\n"
      f"2 Do you want view employees(View)?\n"
      f"3 Do you want calculate salary(Calculate)?\n"
      f"4 Do you want update employees salary(Update)?\n"
      f"5 Do you want search employees(Search)?\n")

user=input(menu)
while user != "Q":
        if user == "Add" or user == "1":
            Employee_ID=input("Enter Employee ID: ")
            Employee_Name=input("Enter Employee Name: ")
            Employee_Department=input("Enter Employee Department: ")
            Employee_Basic_Salary=float(input("Enter Employee Basic salary: "))
            Employee_Bonus=float(input("Enter Employee Bonus: "))
            Employee_Deduction=float(input("Enter Employee Deduction: "))

            emp=Employee(Employee_ID,Employee_Name,Employee_Department,Employee_Basic_Salary,Employee_Bonus,Employee_Deduction)
            Manager.Add_employee_details(emp)
            print("employee details added Successfully")
        elif user == "View" or user== "2":
            Manager.View_employee_details()
        elif user == "Calculate" or user== "3":
            id = input("Enter Employee ID: ")
            for emp in Manager.Emp_details:
                if emp["Employee_ID"]== id:
                    print(f"Final Salary of  {emp['Employee_Name']} is"
                          f"{emp['Final_Salary']}")

        elif user == "Update" or user== "4":
            Id=input("Do you want update employees Salary give the employee details((ID)?")
            sal=float(input("enter the salary"))
            Manager.update_salary(Id,sal)
        elif user == "Search" or user== "5":
            Manager.Search_emp()

        else:
            print("please enter valid option")
        user=input(menu)