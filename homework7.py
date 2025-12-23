import sqlite3

DB_NAME = "students.db"


# --- Создание базы данных и таблицы ---
def create_table():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        name TEXT NOT NULL,
        age INTEGER NOT NULL,
        course INTEGER NOT NULL
    )
    """)

    conn.commit()
    conn.close()


# --- CREATE ---
def add_student(name, age, course):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO students (name, age, course) VALUES (?, ?, ?)",
        (name, age, course)
    )

    conn.commit()
    conn.close()


# --- READ (все записи) ---
def get_all_students():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT rowid, * FROM students")
    students = cursor.fetchall()

    conn.close()
    return students


# --- READ (по rowid) ---
def get_by_rowid(row_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT rowid, * FROM students WHERE rowid = ?",
        (row_id,)
    )
    student = cursor.fetchone()

    conn.close()
    return student


# --- UPDATE ---
def update_student(row_id, name, age, course):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE students
        SET name = ?, age = ?, course = ?
        WHERE rowid = ?
        """,
        (name, age, course, row_id)
    )

    conn.commit()
    conn.close()


# --- DELETE ---
def delete_student(row_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM students WHERE rowid = ?",
        (row_id,)
    )

    conn.commit()
    conn.close()


# --- Пример использования ---
if __name__ == "__main__":
    create_table()

    # Добавление записей
    add_student("Нурсултан", 20, 2)
    add_student("Талант", 19, 1)
    add_student("Аяна", 21, 3)

    print("Все студенты:")
    for student in get_all_students():
        print(student)

    print("\nСтудент с rowid = 1:")
    print(get_by_rowid(1))

    print("\nОбновляем студента с rowid = 2")
    update_student(2, "Элиза", 20, 2)

    print("\nУдаляем студента с rowid = 3")
    delete_student(3)

    print("\nИтоговый список:")
    for student in get_all_students():
        print(student)

