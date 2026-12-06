class Master(object):
    # 属性
    def __init__(self):
        self.kongfu = '师父煎饼果子配方'

    def make_cake(self):
        print(f'运用{self.kongfu}制作煎饼果子')

class School(object):
    def __init__(self):
        self.kongfu = '学校煎饼果子配方'

    def make_cake(self):
        print(f'运用{self.kongfu}制作煎饼果子')

class Prentice(School, Master):
    pass

tom = Prentice()
print(tom.kongfu)
tom.make_cake()

# 一个类继承多个父类时，优先继承第一个父类的同名属性和方法。
# 查看调用顺序：MRO（Method Resolution Order）
print(Prentice.__mro__)
print(Prentice.mro())

# 继承：子类继承了父类的属性与方法
# 单继承：一个类只继承一个父类
# 多继承：一个类继承了多个父类
