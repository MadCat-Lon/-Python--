import re

def read_students_from_md(Studentes):
    """
    Чтение данных студентов из markdown файла с новыми метриками
    Возвращает список словарей с информацией о студентах
    """
    students = []
    try:
        with open(Studentes, 'r', encoding='utf-8') as file:
            content = file.read()
            
        # Регулярное выражение для поиска строк таблицы с новыми полями
        table_pattern = r'\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*(\d{4})\s*\|\s*(\d+)\s*\|'
        matches = re.findall(table_pattern, content)
        
        for match in matches:
            full_name, group, college, admission_year, course = match
            if full_name.lower() != 'фио':  # Пропускаем заголовок
                students.append({
                    'full_name': full_name.strip(),
                    'group': group.strip(),
                    'college': college.strip(),
                    'admission_year': int(admission_year),
                    'course': int(course)
                })
                
    except FileNotFoundError:
        print(f"Ошибка: Файл {Studentes} не найден")
    except Exception as e:
        print(f"Ошибка при чтении файла: {e}")
        
    return students

def find_student(students, full_name):
    """
    Поиск студента по ФИО (регистронезависимый)
    """
    for student in students:
        if student['full_name'].lower() == full_name.lower():
            return student
    return None

# Тестирование функций
if __name__ == "__main__":
    # Протестируйте ваши функции
    students = read_students_from_md("students.md")
    print("Прочитано студентов:", len(students))
    
    if students:
        found = find_student(students, students[0]['full_name'])
        print("Найден студент:", found)

def main():
    """
    Основная функция приложения
    """
    filename = 'students.md'
    students = read_students_from_md(filename)
    
    print("🎓 Система управления студентами")
    print("=" * 50)
    print("Доступные команды:")
    print("• Введите ФИО студента для поиска")
    print("• 'список' - показать всех студентов")
    print("• 'выход' - завершить программу")
    
    while True:
        print("\n" + "-" * 30)
        user_input = input("Введите команду: ").strip()
        
        if user_input.lower() == 'выход':
            print("👋 До свидания!")
            break
        elif user_input.lower() == 'список':
            print("\n📋 Список всех студентов:")
            for i, student in enumerate(students, 1):
                print(f"{i}. {student['full_name']} - {student['group']}")
        else:
            student = find_student(students, user_input)
            
            if student:
                display_student_info(student)
            else:
                new_student = register_new_student(user_input, students, filename)
                if new_student:
                    display_student_info(new_student)

if __name__ == "__main__":
    main()