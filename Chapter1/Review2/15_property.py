class Phone(object):
    def __init__(self):
        self.brand = "华为"

# 对象属性
phone = Phone()
print(f"访问属性：{phone.brand}")
phone.color = "Yellow"
print(f"访问颜色：{phone.color}")