class Animal:
    def speak(self):
        pass

class Dog(Animal):
    def speak(self):
        print("汪汪汪")

class Cat(Animal):
    def speak(self):
        print("喵喵喵")

def make_noise(animal: Animal):
    animal.speak()

dog = Dog()
cat = Cat()

make_noise(dog)
make_noise(cat)

# 同样的行为（函数），传入不同的对象，得到不同的状态，这就是多态。
# 多态成立的三个条件：
# 1.有继承：定义父类、定义子类，子类继承父类
# 2.函数重写：子类重写父类的函数
# 3.父类引用指向子类对象：函数声明需要父类对象，实际传入子类对象