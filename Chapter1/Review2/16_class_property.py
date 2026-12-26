class Person(object):
    # 类属性：类所拥有的属性，它被共享于整个类中
    # 所有对象都可以直接调用
    # 类属性直接写在类里面、方法外面
    count = 1

# 类名.类属性名
print(Person.count)

# 对象名.类属性名
person = Person()
print(person.count)