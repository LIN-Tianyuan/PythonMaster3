class Dog(object):
    # 类方法：类所拥有的方法，需要用装饰器@classmethod来标识
    # 类方法的第一个参数必须是类对象本身，通常写作cls
    # 就像self代表对象一样
    @classmethod
    def eat(cls):
        print("小狗都喜欢啃硬骨头...")

Dog.eat() # 类名直接访问