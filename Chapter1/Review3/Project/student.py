class Student(object):
    def __init__(self, name, age, gender, mobile, description):
        self.name = name
        self.age = age
        self.gender = gender
        self.mobile = mobile
        self.description = description

    def __str__(self):
        return f"{self.name}, {self.age}岁, {self.gender}, {self.mobile}, {self.description}"

if __name__ == "__main__":
    s = Student("Alex", 18, "男", "10086", "工程师")
    print(s)
    print(s.__dict__)