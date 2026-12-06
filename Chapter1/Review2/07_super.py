class School(object):
    def __init__(self):
        self.kongfu = '学校煎饼果子配方'

    def make_cake(self):
        print(f'运用{self.kongfu}制作煎饼果子')

class Prentice(School):
    def __init__(self):
        self.kongfu = '徒弟煎饼果子配方'

    def make_cake(self):
        print(f'运用{self.kongfu}制作煎饼果子')

    def make_old_cake(self):
        # 方法一：类名修改
        # 传self，可以指定哪个父类，多继承时使用
        # School.__init__(self)
        # School.make_cake(self)
        # 方法二：使用super实现
        # 不用传self，不能指定哪个父类，单继承时使用
        super().__init__()
        super().make_cake()

tom = Prentice()
tom.make_old_cake()