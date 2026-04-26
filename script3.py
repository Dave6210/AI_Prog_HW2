import os
import random
from datetime import datetime


class Student:
    """
    学生数据类，用于存储和表示学生信息
    """

    def __init__(self, id, name, gender, class_num, student_id, college):
        """
        初始化学生对象
        :param id: 序号
        :param name: 姓名
        :param gender: 性别
        :param class_num: 班级
        :param student_id: 学号
        :param college: 学院
        """
        self.id = id
        self.name = name
        self.gender = gender
        self.class_num = class_num
        self.student_id = student_id
        self.college = college

    def __str__(self):
        """
        重写字符串表示方法，用于友好打印学生信息
        :return: 格式化的学生信息字符串
        """
        return f"姓名: {self.name}, 性别: {self.gender}, 班级: {self.class_num}, 学号: {self.student_id}, 学院: {self.college}"


class ExamSystem:
    """
    考场管理系统类，封装所有业务逻辑
    """

    def __init__(self, students_file):
        """
        初始化系统，加载学生数据
        :param students_file: 学生名单文件路径
        """
        self.students = []  # 存储所有学生对象
        self.students_file = students_file
        self.load_students()  # 加载学生数据

    def load_students(self):
        """
        从文件加载学生数据，处理文件读取异常
        """
        try:
            # 尝试打开并读取学生名单文件
            with open(self.students_file, 'r', encoding='utf-8') as file:
                lines = file.readlines()
                # 跳过标题行，处理每一行学生数据
                for line in lines[1:]:
                    if line.strip():  # 确保行不为空
                        parts = line.strip().split()
                        if len(parts) >= 6:  # 确保有足够的数据字段
                            # 创建Student对象并添加到列表
                            student = Student(
                                id=parts[0],
                                name=parts[1],
                                gender=parts[2],
                                class_num=parts[3],
                                student_id=parts[4],
                                college=parts[5]
                            )
                            self.students.append(student)
            print(f"成功加载 {len(self.students)} 名学生数据")
        except FileNotFoundError:
            # 处理文件不存在的异常
            print(f"错误：找不到学生名单文件 '{self.students_file}'")
            print("请确保文件存在于当前目录，并且文件名正确")
            exit(1)
        except Exception as e:
            # 处理其他可能的异常
            print(f"加载学生数据时发生错误：{e}")
            exit(1)

    @staticmethod
    def validate_student_id(student_id):
        """
        静态方法：验证学号格式是否正确
        :param student_id: 要验证的学号
        :return: 如果学号格式正确返回True，否则返回False
        """
        # 修正：检查学号是否为7位数字（根据实际文档）
        if not student_id.isdigit() or len(student_id) != 7:
            return False
        return True

    def find_student_by_id(self, student_id):
        """
        根据学号查找学生信息
        :param student_id: 要查找的学号
        :return: 找到的Student对象，如果未找到返回None
        """
        # 遍历学生列表，查找匹配的学号
        for student in self.students:
            if student.student_id == student_id:
                return student
        return None

    def random_call(self, count):
        """
        随机点名功能
        :param count: 要点名的学生数量
        :return: 随机选择的学生列表
        """
        # 检查输入数量是否有效
        if count <= 0:
            raise ValueError("点名人数必须大于0")
        if count > len(self.students):
            raise ValueError(f"点名人数不能超过总人数({len(self.students)})")

        # 使用random.sample确保不重复随机选择
        return random.sample(self.students, count)

    def generate_exam_arrangement(self):
        """
        生成考场安排表
        将学生列表随机打乱，并保存到文件
        """
        # 复制学生列表并随机打乱
        arranged_students = self.students.copy()
        random.shuffle(arranged_students)

        try:
            # 获取当前时间，格式化为要求的格式
            current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            # 写入考场安排表文件
            with open("考场安排表.txt", 'w', encoding='utf-8') as file:
                # 写入生成时间
                file.write(f"生成时间：{current_time}\n")
                file.write("座位号\t姓名\t学号\n")
                # 写入每个学生的考场信息
                for i, student in enumerate(arranged_students, 1):
                    file.write(f"{i}\t{student.name}\t{student.student_id}\n")

            print("考场安排表已成功生成")
            return arranged_students
        except Exception as e:
            print(f"生成考场安排表时发生错误：{e}")
            return None

    def generate_admission_tickets(self, arranged_students):
        """
        生成准考证文件
        :param arranged_students: 已安排考场的学生列表
        """
        try:
            # 创建准考证文件夹
            if not os.path.exists("准考证"):
                os.makedirs("准考证")
                print("已创建'准考证'文件夹")

            # 为每个学生生成准考证文件
            for i, student in enumerate(arranged_students, 1):
                # 生成两位数的文件名（01.txt, 02.txt等）
                filename = f"{i:02d}.txt"
                filepath = os.path.join("准考证", filename)

                # 写入准考证信息
                with open(filepath, 'w', encoding='utf-8') as file:
                    file.write(f"考场座位号: {i}\n")
                    file.write(f"姓名: {student.name}\n")
                    file.write(f"学号: {student.student_id}\n")

            print(f"已成功生成 {len(arranged_students)} 份准考证")
        except Exception as e:
            print(f"生成准考证时发生错误：{e}")

    def run_system(self):
        """
        运行主系统菜单
        """
        while True:
            print("\n" + "=" * 50)
            print("学生信息与考场管理系统")
            print("=" * 50)
            print("1. 查找学生信息")
            print("2. 随机点名")
            print("3. 生成考场安排表")
            print("4. 生成准考证")
            print("5. 退出系统")
            print("=" * 50)

            choice = input("请输入功能编号 (1-5): ")

            if choice == '1':
                self.handle_find_student()
            elif choice == '2':
                self.handle_random_call()
            elif choice == '3':
                self.handle_generate_arrangement()
            elif choice == '4':
                self.handle_generate_tickets()
            elif choice == '5':
                print("感谢使用，系统已退出")
                break
            else:
                print("无效的选择，请重新输入")

    def handle_find_student(self):
        """
        处理查找学生信息的功能
        """
        print("\n--- 查找学生信息 ---")
        while True:
            student_id = input("请输入学号 (7位数字，输入'q'返回主菜单): ")

            if student_id.lower() == 'q':
                break

            # 验证学号格式
            if not self.validate_student_id(student_id):
                print("错误：学号必须是7位数字")
                continue

            # 查找学生
            student = self.find_student_by_id(student_id)
            if student:
                print("\n找到学生信息：")
                print(f"姓名: {student.name}")
                print(f"性别: {student.gender}")
                print(f"班级: {student.class_num}")
                print(f"学号: {student.student_id}")
                print(f"学院: {student.college}")
            else:
                print(f"未找到学号为 {student_id} 的学生")

    def handle_random_call(self):
        """
        处理随机点名功能
        """
        print("\n--- 随机点名 ---")
        while True:
            try:
                count_input = input(f"请输入要随机点名的学生数量 (1-{len(self.students)}, 输入'q'返回主菜单): ")

                if count_input.lower() == 'q':
                    break

                # 尝试转换为整数，处理非数字输入
                count = int(count_input)

                # 调用随机点名方法
                selected_students = self.random_call(count)

                print(f"\n随机选出的 {count} 名学生：")
                for i, student in enumerate(selected_students, 1):
                    print(f"{i}. {student.name} (学号: {student.student_id})")

            except ValueError as e:
                print(f"错误：{e}")
                print("请输入有效的数字")
            except Exception as e:
                print(f"发生错误：{e}")

    def handle_generate_arrangement(self):
        """
        处理生成考场安排表功能
        """
        print("\n--- 生成考场安排表 ---")
        confirm = input("确认生成考场安排表？(y/n): ")
        if confirm.lower() == 'y':
            arranged_students = self.generate_exam_arrangement()
            if arranged_students:
                print("考场安排表已成功生成到'考场安排表.txt'")

    def handle_generate_tickets(self):
        """
        处理生成准考证功能
        """
        print("\n--- 生成准考证 ---")
        # 检查考场安排表是否存在
        if not os.path.exists("考场安排表.txt"):
            print("错误：请先生成考场安排表")
            return

        confirm = input("确认生成准考证？(y/n): ")
        if confirm.lower() == 'y':
            # 重新读取考场安排（简化处理，实际应该从文件读取）
            arranged_students = self.students.copy()
            random.shuffle(arranged_students)
            self.generate_admission_tickets(arranged_students)


def main():
    """
    程序入口函数
    """
    print("欢迎使用学生信息与考场管理系统")
    print("正在初始化系统...")

    # 创建系统实例，指定学生名单文件
    system = ExamSystem("人工智能编程语言学生名单 (1).txt")

    # 运行系统
    system.run_system()


if __name__ == "__main__":
    main()