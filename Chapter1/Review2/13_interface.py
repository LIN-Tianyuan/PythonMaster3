class Animal:
    def speak(self):
        pass

class Dog(Animal):
    def speak(self):
        print("汪汪汪")

class Cat(Animal):
    def speak(self):
        print("喵喵喵")

# 父类用来确定有哪些方法（父类制定接口标准）
# 具体的方法实现有子类来实现（子类实现接口标准）
# 这种方法，就叫做抽象类（也可以称之为接口）

# 抽象类：含有抽象方法的类
# 抽象方法：方法体是空实现的（pass）