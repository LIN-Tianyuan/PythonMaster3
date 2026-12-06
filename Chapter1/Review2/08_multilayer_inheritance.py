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

    def make_master_cake(self):
        Master.__init__(self)
        Master.make_cake(self)

    def make_school_cake(self):
        School.__init__(self)
        School.make_cake(self)

class Follower(Prentice):
    pass

tom = Follower()
print(tom.kongfu)
tom.make_cake()
tom.make_master_cake()
tom.make_school_cake()

# 多层继承：C继承了B,B继承了A. Follower什么都没写，却能用Prentice、School、Master的所有东西。