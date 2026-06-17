class PTITStudent:
    # Khởi tạo thuộc tính
    def __init__(self, name, gpa):
        self._name = name
        self.__gpa = gpa
        self.age = 19

    @property
    def name(self):
        return self._name

    # Tạo getter để lấy GPA
    @property
    def gpa(self):
        return self.__gpa
    
    @gpa.setter
    def update_gpa(self, new_gpa : float):
        if new_gpa < 0:
            raise ValueError("Điểm không được nhỏ hơn 0")
        self.__gpa = new_gpa

    # Method - Hành vi của đối tượng
    def say_hi(self, class_name):
        print(f"Tôi là {self._name}, tôi chào lớp {class_name} nha!")

    #  Tạo 1 method dùng để in ra xếp loại của sv dựa trên GPA
    # GPA > 3.6 là sx, > 3.2 là giỏi, > 3.0 khá, cuối cùng là trung bình
    def cal_rank(self):
        if self.__gpa > 3.6:
            print(f"{self._name} xếp loại xuất sắc")
        elif self.__gpa > 3.2:
            print(f"{self._name} xếp loại giỏi")
        elif self.__gpa > 3.0:
            print(f"{self._name} xếp loại khá")
        else:
            print(f"{self._name} học lại")

    @staticmethod
    def say_goodbye():
        print("Tạm biệt")

student_rikkei = PTITStudent("Khiêm", 3.2)
student_tuxa = PTITStudent("Trứ", 3.7)
student_chinhquy = PTITStudent("Khoa", 4.0)


# KHông chạy được
# print(student_rikkei.name, student_rikkei.__gpa)
#  Chạy được
# print(student_rikkei.name, student_rikkei.gpa)
# student_rikkei.name = "Trường"
# student_rikkei.update_gpa = -3.8
# print(student_rikkei.name, student_rikkei.gpa)

# student_rikkei.cal_rank()

print("Tên:", student_chinhquy.name)
# 





# print(student_rikkei.name, student_rikkei.gpa)
# student_rikkei.say_hi("CNTT7")
# student_chinhquy.say_hi("CT2501")
# student_tuxa.say_hi("TX001")
# student_chinhquy.cal_rank()
# student_rikkei.cal_rank()
# student_tuxa.cal_rank()

# student_chinhquy.say_goodbye()
# PTITStudent.say_goodbye()
# PTITStudent.cal_rank()

# print(student_tuxa.age)