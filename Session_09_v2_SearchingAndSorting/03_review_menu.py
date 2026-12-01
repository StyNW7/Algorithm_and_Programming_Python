# =============================================================
# Session 09 (v2) - Part 3: Review - Student Data Menu
# =============================================================
# Menggabungkan materi sesi ini:
#   - list of dictionaries
#   - function
#   - searching (return index / -1, cari semua yang cocok)
#   - sorting dengan key
# =============================================================

students = [
    {"id": "BN001", "name": "Budi", "score": 85},
    {"id": "BN002", "name": "Siti", "score": 92},
    {"id": "BN003", "name": "Andi", "score": 78},
]


# ---------- Helper functions ----------
def find_student(student_id):
    """Return index student dengan ID tersebut, atau -1 jika tidak ada."""
    for i in range(len(students)):
        if students[i]["id"] == student_id:
            return i
    return -1


def get_score(student):
    return student["score"]


def print_students(data):
    if len(data) == 0:
        print("No data.")
        return
    print(f"{'ID':<7}{'Name':<10}{'Score':>5}")
    for student in data:
        print(f"{student['id']:<7}{student['name']:<10}{student['score']:>5}")


# ---------- Menu functions ----------
def view_students():
    print_students(students)


def add_student():
    student_id = input("ID    : ").upper()
    if find_student(student_id) != -1:          # searching untuk validasi
        print("ID already exists!")
        return
    name = input("Name  : ")
    score = int(input("Score : "))
    students.append({"id": student_id, "name": name, "score": score})
    print("Student added!")


def search_student():
    keyword = input("Search name: ").lower()
    result = []
    for student in students:                    # cari SEMUA yang cocok
        if keyword in student["name"].lower():
            result.append(student)
    print_students(result)


def update_student():
    index = find_student(input("ID to update: ").upper())
    if index == -1:                             # selalu cek -1 dulu!
        print("Student not found.")
        return
    students[index]["score"] = int(input("New score: "))
    print("Score updated!")


def delete_student():
    index = find_student(input("ID to delete: ").upper())
    if index == -1:
        print("Student not found.")
        return
    removed = students.pop(index)
    print(removed["name"], "deleted!")


def show_ranking():
    ranking = sorted(students, key=get_score, reverse=True)   # list asli tetap
    print_students(ranking)


# ---------- Main program ----------
while True:
    print("\n=== STUDENT DATA ===")
    print("1. View Students")
    print("2. Add Student")
    print("3. Search Student")
    print("4. Update Score")
    print("5. Delete Student")
    print("6. Ranking by Score")
    print("0. Exit")
    choice = input(">> ")

    if choice == "1":
        view_students()
    elif choice == "2":
        add_student()
    elif choice == "3":
        search_student()
    elif choice == "4":
        update_student()
    elif choice == "5":
        delete_student()
    elif choice == "6":
        show_ranking()
    elif choice == "0":
        print("Goodbye!")
        break
    else:
        print("Invalid choice!")
