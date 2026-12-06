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
    def __init__(self):
        self.kongfu = '徒弟煎饼果子配方'

    def make_cake(self):
        print(f'运用{self.kongfu}制作煎饼果子')

tom = Prentice()
print(tom.kongfu)
tom.make_cake()

# 子类重写了父类的属性和方法，会优先调用子类的属性和方法。