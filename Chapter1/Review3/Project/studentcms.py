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
        age = input("请输入要添加的年龄：")
        gender = input("请输入要添加的性别：")
        mobile = input("请输入要添加的联系方式：")
        description = input("请输入要添加的描述信息：")
        # 2.创建学员对象
        student = Student(name, age, gender, mobile, description)
        self.student_list.append(student)
        print("学生信息已添加成功！！")

    def update_student(self):
        pass

    def delete_student(self):
        pass

    def query_student(self):
        pass

    def show_all_student(self):
        # 显示学生信息
        print("\t姓名\t\t年龄\t性别\t联系方式\t\t描述信息")
        for student in self.student_list:
            print(f"\t{student.name}\t{student.age}\t{student.gender}\t{student.mobile}\t\t\t{student.description}")

    def save_student(self):
        pass

    def start(self):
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
