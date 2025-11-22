import Student as st
import Tree as tr

def main():
    tree = tr.BinaryTree[st.Student]()

    s1 = st.Student(1, "Шевченко Максим", 2005, "ІПЗ-1", 1)
    s2 = st.Student(2, "Петренко Петро", 2004, "ІПЗ-2", 2)
    s3 = st.Student(3, "Храпач Михайло", 2006, "ІПЗ-3", 1)

    # додавання в дерево
    tree.insert(s1)
    tree.insert(s2)
    tree.insert(s3)

    # прохід по дереву
    print("Студенти:")
    for student in tree:
        print(student.info())

    # переведення одного студента
    if tree.change_student_course(2):
        print(f"Студента переведено на наступний курс.")
    else:
        print("Студента не знайдено.")

    print("\nСписок студентів після переведення:")
    for student in tree:
        print(student.info())

if __name__ == "__main__":
    main()