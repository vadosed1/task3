# Варіант 9

class Student:
    def __init__(self, surname, name, birth_year):
        self.surname = surname
        self.name = name
        self.birth_year = birth_year

    def __str__(self):
        return f"Студент: {self.surname} {self.name}, Рік народження: {self.birth_year}"


class Study(Student):
    def __init__(self, surname, name, birth_year):
        super().__init__(surname, name, birth_year)
        self.__marks = {}

    #Геттер
    def get_marks(self):
        return self.__marks

    #Сеттер (додавання оцінки)
    def add_mark(self, subject, mark):
        if subject not in self.__marks:
            self.__marks[subject] = []

        self.__marks[subject].append(mark)

    #Приватний метод для середнього балу по предмету
    def __calculate_subject_average(self, subject):
        if subject in self.__marks:
            marks = self.__marks[subject]
            return sum(marks) / len(marks)

        return 0
    #Публічний метод
    def get_subject_average(self, subject):
        return self.__calculate_subject_average(subject)
    #Приватний метод загального середнього балу
    def __calculate_semester_average(self):
        total_marks = []

        for marks in self.__marks.values():
            total_marks.extend(marks)

        if len(total_marks) > 0:
            return sum(total_marks) / len(total_marks)

        return 0
    #Публічний метод
    def get_semester_average(self):
        return self.__calculate_semester_average()

student = Study("Кульчицький", "Вадим", 2007)
print(student)

student.add_mark("Математика", 90)
student.add_mark("Математика", 85)
student.add_mark("Фізика", 95)
student.add_mark("Фізика", 80)

print("Оцінки:", student.get_marks())
print("Середній бал з математики:", student.get_subject_average("Математика"))
print("Середній бал з фізики:", student.get_subject_average("Фізика"))
print("Середній бал за семестр:", student.get_semester_average())