# 定义类
class Car:
    # 初始化方法：定义品牌类
    def __init__(self, brand):
        self.brand = brand

    # 定义删除的方法
    # 当删除对象时（调用del删除对象或文件执行结束后），Python解释器会默认调用__del__()方法
    def __del__(self):
        print("del自动调用了__del__()方法")

car = Car("BMW")
print(car.brand)
# 删除对象
del car
# 再获取品牌属性，报错
print(car.brand)