class A(object):
    # 类属性
    a = 0
    def __init__(self):
        self.b = 1   # 实例属性

aa = A()
# 返回类内部所有属性和方法对应的字典
print(A.__dict__)
# 返回实例(object, instance)属性和值组成的字典
print(aa.__dict__)