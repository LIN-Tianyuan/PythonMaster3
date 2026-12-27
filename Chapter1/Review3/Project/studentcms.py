import time

from student import Student

class StudentCms(object):
    def __init__(self):
        self.student_list = []

    def show_operate_view(self):
        """显示操作界面"""
        print("*" * 20)
        print("本学生管理系统v2.0可完成如下操作：")
        print("\t1.添加学生；")
        print("\t2.修改学生；")
        print("\t3.删除学生；")
        print("\t4.查询某个学生；")
        print("\t5.显示所有学生；")
        print("\t6.保存信息；")
        print("\t0.退出系统。")
        print("*" * 20)

    def add_student(self):
        # 1.用户输入学员信息
        name = input("请输入要添加的姓名：")
        age = int(input("请输入要添加的年龄："))
        gender = input("请输入要添加的性别：")
        mobile = input("请输入要添加的联系方式：")
        description = input("请输入要添加的描述信息：")
        # 2.创建学员对象
        student = Student(name, age, gender, mobile, description)
        self.student_list.append(student)
        print("学生信息已添加成功！！")

    def update_student(self):
        # 1. 输入要修改的学员姓名
        update_name = input("请输入要修改的学生姓名：")
        # 2. 遍历学员并修改
        for student in self.student_list:
            if student.name == update_name:
                student.age = int(input("请输入新的年龄："))
                student.gender = input("请输入新的性别：")
                student.mobile = input("请输入新的联系方式：")
                student.description = input("请输入新的描述信息：")
                print(f"学生信息: {student}")
                break
        else:
            print("你要修改的学生信息不存在...")

    def delete_student(self):
        # 1. 用户输入要删除的学员姓名
        delete_name = input("请输入要删除的学生姓名：")
        # 2. 遍历列表，存在即删除，否则提示不存在
        # for循环的else只有在循环没有被break打断时才执行
        for student in self.student_list:
            if student.name == delete_name:
                self.student_list.remove(student)
                print(f"学生信息已删除成功。{student.name}")
                break
        else:
            print("你要删的学生不存在...")

    def query_student(self):
        # 1. 用户输入要查询的学员姓名
        query_name = input("请输入要查询的学生姓名：")
        for student in self.student_list:
            # 这里用in，属于模糊查询
            # 输入小：能找到小明
            if query_name in student.name:
                print(student)
                break
        else:
            print("你要查询的学生不存在...")

    def show_all_student(self):
        # 显示学生信息
        print("\t姓名\t\t年龄\t性别\t联系方式\t\t\t描述信息")
        for student in self.student_list:
            print(f"\t{student.name}\t\t{student.age}\t{student.gender}\t{student.mobile}\t\t\t{student.description}")

    def save_student(self):
        # 1. 打开文件
        student_file = open("./data/student.data", "w", encoding="utf-8")
        # 2. 文件写入学员数据
        # 文件写入的数据：对象列表 -> 字典列表 -> 字符串
        # 对学生来说，student.__dict__ 就是 {'name': 'Alex', 'age': 18, 'gender': '男', 'mobile': '10086', 'description': '工程师'}
        # 正是我们需要的
        student_strs = str([student.__dict__ for student in self.student_list])
        student_file.write(student_strs)
        # 3.关闭文件
        student_file.close()
        print("学生信息已保存成功！！")

    def load_student(self):
        # 1. 尝试以r模式打开学员数据文件，如果文件不存在则以w模式打开文件(新建)
        try:
            student_file = open('./data/student.data', 'r', encoding='utf-8')
        except FileNotFoundError:
            student_file = open('./data/student.data', 'w+', encoding='utf-8')
        # 2. 读取数据
        contents = student_file.read()
        if len(contents) == 0:
            contents = "[]"
        # 3. 字符串 -> 字典列表 -> 学员对象列表
        # eval() 可以将字符串作为Python表达式进行求值
        datas = eval(contents)
        # datas = [{'name': '小明', 'age': 18, 'gender': '男', 'mobile': '10086', 'description': '资深开发'}, {'name': '小灰', 'age': 18, 'gender': '男', 'mobile': '10010', 'description': '程序员'}, {'name': '小红', 'age': 16, 'gender': '女', 'mobile': '10000', 'description': '程序媛'}]
        self.student_list = [Student(i["name"], i["age"], i["gender"], i["mobile"], i["description"]) for i in datas]
        # 4. 关闭文件
        student_file.close()

    def start(self):
        self.load_student()
        if len(self.student_list) == 0:
            # 添加默认学员
            s1 = Student('小明', 18, '男', '10086', '资深开发')
            self.student_list.append(s1)
            s2 = Student('小灰', 18, '男', '10010', '程序员')
            self.student_list.append(s2)
            s3 = Student('小红', 16, '女', '10000', '程序媛')
            self.student_list.append(s3)
        print("系统启动中，请稍候...")
        time.sleep(3)
        while True:
            # 显示操作页面
            self.show_operate_view()
            # 输入功能序号
            number = int(input("请输入你要操作的序号："))
            if number == 1:
                print("----------1.添加学生----------")
                self.add_student()
            elif number == 2:
                print("----------2.修改学生----------")
                self.update_student()
            elif number == 3:
                print("----------3.删除学生----------")
                self.delete_student()
            elif number == 4:
                print("----------4.查询某个学生----------")
                self.query_student()
            elif number == 5:
                print("----------5.显示所有学生----------")
                self.show_all_student()
            elif number == 6:
                print("----------6.保存信息----------")
                self.save_student()
            elif number == 0:
                print("----------0.退出系统----------")
                out_str = input("你是否真的确认退出(Y/N): \n")
                if out_str.lower() == "y":
                    time.sleep(2)
                    print("感谢使用，下次再见！")
                    break
            else:
                print("你输入的序号不存在，请重新输入...")


# 一退出程序，列表就没了，因为它只存在于内存中。我们要把它写进文件。
# 两个问题：
# 1. 如果直接把str(self.student_list)写进文件，写进去的是什么？ -- 是内存地址，下次启动根本用不了
# 2. 文件里能写入什么类型的数据？ -- 文本文件只能写字符串
