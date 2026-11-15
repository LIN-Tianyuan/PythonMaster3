# 1. 定义类
class Student:
    # 1.1 实现__init__方法
    def __init__(self, name, weight):
        self.name = name
        self.weight = weight

    # 1.2 跑步方法
    def run(self):
        self.weight = self.weight - 0.5
        print(f"{self.name}跑步一次，减少0.5kg，当前体重为 {self.weight} kg。")

    # 1.3 大吃大喝方法
    def eat(self):
        self.weight = self.weight + 2
        print(f"{self.name}大吃大喝一次，增加2kg，当前体重为 {self.weight} kg。")

# 2. 创建对象
student = Student("小明", 100)
# 3. 调用方法
student.run()
student.eat()

