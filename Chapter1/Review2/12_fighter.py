class HeroFighter(object):
    def power(self):
        return 60

class AdvHeroFighter(HeroFighter):
    def power(self):
        return 80

class EnemyFighter(object):
    def attack(self):
        return 70

# 搭建对战平台
def object_play(herofighter: HeroFighter, enemyfighter: EnemyFighter):
    if herofighter.power() > enemyfighter.attack():
        print("英雄战机胜利，敌机失败")
    else:
        print("英雄战机失败，敌机胜利")

if __name__ == '__main__':
    my_hero_fighter = HeroFighter()
    my_adv_hero_fighter = AdvHeroFighter()
    my_enemy_fighter = EnemyFighter()

    # 一代战机出场
    object_play(my_hero_fighter, my_enemy_fighter)

    # 二代战机出场
    object_play(my_adv_hero_fighter, my_enemy_fighter)


# 多态的好处：在不改变框架代码的情况下，通过多态语法轻松实现模块和模块之间的解耦合，实现了软件系统的可拓展。
