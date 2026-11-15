class SweetPotato:
    def __init__(self):
        self.cook_time = 0               # 被烤的时间
        self.cook_state = "生的"          # 生熟状态
        self.condiments = []             # 调料列表

    # 地瓜被烤
    def cook(self, time):
        self.cook_time = self.cook_time + time
        if 0 <= self.cook_time < 3:
            self.cook_state = "生的"
        elif 3 <= self.cook_time < 7:
            self.cook_state = "半生不熟"
        elif 7 <= self.cook_time < 12:
            self.cook_state = "熟了"
        elif self.cook_time > 12:
            self.cook_state = "烤糊了"

    # 添加调料
    def add_condiments(self, condiment):
        self.condiments.append(condiment)

    def __str__(self):
        return f"这个地瓜被烤的时间是 {self.cook_time} 分钟，状态是 {self.cook_state}，添加的调料有 {self.condiments}"

potato1 = SweetPotato()
print(potato1)

potato1.cook(2)
potato1.add_condiments("辣椒")
print(potato1)

potato1.cook(2)
potato1.add_condiments("酱油")
print(potato1)