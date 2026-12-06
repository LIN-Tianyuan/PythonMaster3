class Master(object):
    # 属性
    def __init__(self):
        self.kongfu = '煎饼果子配方'

    def make_cake(self):
        print(f'运用{self.kongfu}制作煎饼果子')

class Prentice(Master):
    pass

tom = Prentice()
print(tom.kongfu)
tom.make_cake()