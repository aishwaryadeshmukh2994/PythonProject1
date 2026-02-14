class demo:

    def __init__(self, empName,EmpID,EmpSalary,EmpLocation,EmpDesignation):

        self.empName = empName
        self.EmpID = EmpID
        self.EmpSalary = EmpSalary
        self.EmpLocation = EmpLocation
        self.EmpDesignation = EmpDesignation


    def EmpDetails(self):
        print("Employee name =",self.empName)
        print("Employee ID =", self.EmpID)
        print("Employee Salary =", self.EmpSalary)
        print("Employee Location =", self.EmpLocation)
        print("Employee Designation =", self.EmpDesignation)

Emp1= demo("Aish", 12, 20000,"pune","Manual Tester")
Emp2 = demo("Anshul",13,"","pune","Automation tester")
Emp3 = demo("vedant","","","","")

Emp1.EmpDetails()
Emp2.EmpDetails()
Emp3.EmpDetails()
