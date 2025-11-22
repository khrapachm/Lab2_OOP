from datetime import datetime
class Student:
    def __init__(self, ticket_number: int, full_name: str, birth_year: int, group_number: str, course: int = 1):
        self.ticket_number = ticket_number
        self.full_name = full_name
        self.birth_year = birth_year
        self.group_number = group_number
        self.course = course
    
    def change_course(self):    # переведення на курс
        self.course += 1

    def get_age(self) -> int:    # обчислення віку
        current_year = datetime.now().year
        return current_year - self.birth_year

    # повертає інформацію
    def info(self) -> str:
        return (f"{self.full_name}, Номер квитка: {self.ticket_number}, "
                f"Рік народження: {self.birth_year} ({self.get_age()} р.), "
                f"Група: {self.group_number}, Курс: {self.course}")

    def __lt__(self, other):    # порівнює в яку гілку вставляється студент
        return self.ticket_number < other.ticket_number
    
    #
    def __repr__(self):
        return f"{self.full_name} (#{self.ticket_number})"