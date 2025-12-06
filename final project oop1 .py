from abc import ABC ,abstractmethod
# كلاس الاب
class Person(ABC):
    def __init__(self, name, age):
        self.__name = name
        self.__age = age

    @property
    def name(self):
        return self.__name

    @property
    def age(self):
        return self.__age

    @name.setter
    def name(self, new_name):
        self.__name = new_name

    @age.setter
    def age(self, new_age):
        if new_age > 0:
            self.__age = new_age
        else:
            print(" العمر لازم أكبر من الصفر!")

    # عرض
    @abstractmethod
    def display_info(self): pass
        # return f":الاسم : {self.get_name()}, :العمر : {self.get_age()}"


# كلاس الابن
class Student(Person):
    def __init__(self, student_id, name, age, department, gpa):
        super().__init__(name, age)
        self.__id = student_id
        self.__department = department
        self.__gpa = gpa

    @property
    def id(self):
        return self.__id

    @property
    def department(self):
        return self.__department

    @property
    def gpa(self):
        return self.__gpa

    @department.setter
    def department(self, new_department):
        self.__department = new_department

    @gpa.setter
    def gpa(self, new_gpa):
        if 0.0 <= new_gpa <= 4.0:
            self.__gpa = new_gpa
        else:
            print(" المعدل لازم بين 0.0 و 4.0")

    #تطبيق دالة التجريد في الكلاس الاول
    def display_info(self):
        return f"ID: {self.get_id()} | name:{self.name} | age:{self.age} | dpt:{self.department} | gpa:{self.gpa}"
#الى هنا الكود مابي اي مشكلة

# كلاس الادارة
class StudentManager:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        self.students.append(student)
        print(" اضيف الطالب بنجاح!\n")

    def show_all(self):
        if not self.students:
            print(" لا يوجد طلاب مسجلين.\n")
        else:
            print("\n قائمة الطلاب:")
            for s in self.students:
                print(s.display_info())
            print()

    def update_student(self, student_id, new_name=None, new_age=None, new_department=None, new_gpa=None):
        for s in self.students:
            if s.get_id() == student_id:
                if new_name:
                    s.set_name(new_name)
                if new_age is not None:
                    s.set_age(new_age)
                if new_department:
                    s.set_department(new_department)
                if new_gpa is not None:
                    s.set_gpa(new_gpa)
                print(" تم تحديث بيانات الطالب.\n")
                return
        print(" لم يتم العثور على الطالب.\n")

    def delete_student(self, student_id):
        for s in self.students:
            if s.get_id() == student_id:
                self.students.remove(s)
                print("🗑 تم حذف الطالب.\n")
                return
        print(" لم يتم العثور على الطالب.\n")


# للتنفيذ
manager = StudentManager()

while True:
    print("===== نظام إدارة الطلاب =====")
    print("1.  إضافة طالب جديد")
    print("2.  عرض جميع الطلاب")
    print("3.  تحديث بيانات طالب")
    print("4.  حذف طالب")
    print("5.  خروج")

    choice = input("اختيارك: ")

    if choice == "1":
        sid = input("أدخل ID الطالب: ")
        name = input("أدخل الاسم: ")
        age = int(input("أدخل العمر: "))
        dept = input("أدخل القسم: ")
        gpa = float(input("أدخل المعدل (0.0 - 4.0): "))
        student = Student(sid, name, age, dept, gpa)
        manager.add_student(student)

    elif choice == "2":
        manager.show_all()
    elif choice == "3":
        sid = input("أدخل ID الطالب لتحديثه: ")
        name = input("الاسم الجديد (اتركه فارغ إذا لا يوجد تغيير): ")
        age_input = input("العمر الجديد (اتركه فارغ إذا لا يوجد تغيير): ")
        dept = input("القسم الجديد (اتركه فارغ إذا لا يوجد تغيير): ")
        gpa_input = input("المعدل الجديد (اتركه فارغ إذا لا يوجد تغيير): ")

        age = int(age_input) if age_input else None
        gpa = float(gpa_input) if gpa_input else None

        manager.update_student(sid, name or None, age, dept or None, gpa)

    elif choice == "4":
        sid = input("أدخل ID الطالب للحذف: ")
        manager.delete_student(sid)

    elif choice == "5":
        print("انتهى البرنامج.")
        break

    else:
        print(" اختر احد الخيارات الموجودةادناه!\n")