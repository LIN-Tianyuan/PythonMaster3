# 定义类
class Car:
    # 初始化方法
    def __init__(self, color, number):
        self.color = color
        self.number = number

    # str魔法方法
    def __str__(self):
        # 字符串只能和字符串拼接
        # 1. 必须用return返回字符串
        # return "车的颜色：" + self.color + "，轮胎个数：" + str(self.number)
        # 2. 用f-string写法
        return f"车的颜色：{self.color}，轮胎个数：{self.number}"

car = Car("Red", 4)
# 如果未实现__str__ 会输出内存地址  <__main__.Car object at 0x108132590>
# 如果实现了__str__ print就自动调用该魔法方法
print(car)