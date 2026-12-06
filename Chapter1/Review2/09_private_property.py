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
        # 私有属性
        self.__money = 2000000

    # 定义公共方法，获取私有属性：get_xx
    def get_money(self):
        return self.__money

    # 定义公共方法，修改私有属性：set_xx
    def set_money(self):
        self.__money = 500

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
# print(tom.__money)
print(tom.get_money())
tom.set_money()
print(tom.get_money())
