# 父类(基类)
class Father(object):
    def __init__(self):
        # 属性
        self.sex = "男"

    def walk(self):
        # 行为
        print("喜欢散步行走...")

# 子类(派生类)
class Son(Father):
    pass

# 创建对象
son = Son()
print(son.sex)
son.walk()