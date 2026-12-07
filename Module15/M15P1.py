class Employee:
    # I wanted to make the email address lowercase since
    # it just made more sense to me
    def __init__(self, first, last, pay):
        self.first = first
        self.last = last
        self.pay = pay
        self.email = first.lower() + "." + last.lower() + "@company.com"
    
    def fullname(self):
        return "{} {}".format(self.first, self.last)
    
    def get_pay(self):
        return self.pay
    
    def get_email(self):
        return self.email
    
    def bonus(self, rate):
        return self.pay * rate
    
class Manager(Employee):
    def __init(self, first, last, pay):
        super().__init__(first, last, pay)
        
    def long_term_bonus(self):
        return self.pay * 0.4
    
emp1 = Employee("Aiden", "Collins", 50000)
emp2 = Employee("Joe", "Bruno", 34800)

for employee in [emp1, emp2]:
    print("\nName:", employee.fullname())
    print("Email Address:", employee.get_email())
    print("Pay: $", employee.get_pay())
    print("Bonus: $", format(employee.bonus(0.1)))
    
man1 = Manager("Darren", "Smith", 75000)
man2 = Manager("Mark", "Bo", 84300)

for manager in [man1, man2]:
    print("\nName:", manager.fullname())
    print("Email Address:", manager.get_email())
    print("Pay: $", manager.get_pay())
    print("Bonus: $", format(manager.bonus(0.1)))
    print("Long Term Bonus: $", format(manager.long_term_bonus(), ".2f"))