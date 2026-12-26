class Game(object):
    # 静态方法需要用装饰器@staticmethod来标识，它不需要定义任何特殊参数
    # 既没有self，也没有cls
    @staticmethod
    def show_menu():
        print("=" * 20)
        print(" 【1】开始游戏；")
        print(" 【2】暂停；")
        print(" 【0】结束. ")

# 类名直接访问
Game.show_menu()

# 对象名访问
game = Game()
game.show_menu()

# 1.实例方法（Méthode d'instance)：用于操作具体的对象
# 对象.方法()
# 2.类方法（Méthode de classe)：用于访问和修改类本身的属性
# 类名.方法()
# 3.静态方法（Méthode statique)：不需要访问对象，也不要自动接收类本身，它就像一个普通函数