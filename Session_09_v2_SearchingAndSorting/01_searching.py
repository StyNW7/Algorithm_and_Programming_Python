# =============================================================
# Session 09 (v2) - Part 1: Searching in List
# =============================================================
# Searching = mencari sesuatu di dalam list. Biasanya kita ingin tahu:
#   1. Apakah item ADA di list?          -> in / not in
#   2. Item ada di INDEX berapa?         -> index()  / loop
#   3. Item muncul BERAPA KALI?          -> count()
# =============================================================


# -------------------------------------------------------------
# 1. in dan not in  -> hasilnya True / False
# -------------------------------------------------------------
print("=== 1. in dan not in ===")
fruits = ["apple", "banana", "cherry"]

print("banana" in fruits)        # True
print("mango" in fruits)         # False
print("mango" not in fruits)     # True

# Karena hasilnya True/False, bisa langsung dipakai di if
fruit = "banana"                 # bisa diganti: input("Search fruit: ")
if fruit in fruits:
    print(fruit, "is available!")
else:
    print(fruit, "is not available.")

# Catatan: searching itu CASE SENSITIVE
print("Apple" in fruits)         # False, karena "Apple" != "apple"


# -------------------------------------------------------------
# 2. index()  -> mencari POSISI item
# -------------------------------------------------------------
print("\n=== 2. index() ===")
print(fruits.index("cherry"))    # 2

numbers = [5, 8, 5, 3]
print(numbers.index(5))          # 0 -> hanya index PERTAMA yang ditemukan

# Kalau item tidak ada, index() akan ERROR (ValueError).
# Supaya aman, cek dulu pakai in:
if "mango" in fruits:
    print(fruits.index("mango"))
else:
    print("Not found")


# -------------------------------------------------------------
# 3. count()  -> menghitung JUMLAH kemunculan item
# -------------------------------------------------------------
print("\n=== 3. count() ===")
grades = ["A", "B", "A", "C", "A"]
print(grades.count("A"))         # 3
print(grades.count("E"))         # 0 -> tidak error, hanya 0


# -------------------------------------------------------------
# 4. Searching dengan Loop (Linear Search)
# -------------------------------------------------------------
# Cek item satu per satu dari depan sampai belakang.
print("\n=== 4. Linear Search ===")
numbers = [12, 45, 7, 30, 18]
target = 30
found = False

for i in range(len(numbers)):
    if numbers[i] == target:
        print("Found at index", i)
        found = True
        break                    # sudah ketemu, tidak perlu cek sisanya

if found == False:
    print("Not found")


# Versi lebih rapi: bungkus dalam FUNCTION.
# Return index jika ketemu, return -1 jika tidak ketemu.
def search(numbers, target):
    for i in range(len(numbers)):
        if numbers[i] == target:
            return i             # return langsung menghentikan function
    return -1                    # loop selesai & tidak ketemu


print(search(numbers, 30))       # 3
print(search(numbers, 99))       # -1

# PENTING: selalu cek == -1 sebelum memakai hasilnya!
# Karena list[-1] = item TERAKHIR, jadi numbers.pop(-1) tidak error,
# tapi malah menghapus item terakhir.


# -------------------------------------------------------------
# 5. Searching di List of Dictionaries
# -------------------------------------------------------------
# Satu data biasanya punya banyak informasi -> simpan sebagai dictionary.
print("\n=== 5. List of Dictionaries ===")
student = {"id": "BN001", "name": "Budi", "score": 85}
print(student["name"])           # Budi -> akses pakai KEY, bukan index

students = [
    {"id": "BN001", "name": "Budi", "score": 85},
    {"id": "BN002", "name": "Siti", "score": 92},
    {"id": "BN003", "name": "Andi", "score": 78},
]
print(students[1])               # seluruh dictionary milik Siti
print(students[1]["name"])       # Siti


def find_student(students, student_id):
    for i in range(len(students)):
        if students[i]["id"] == student_id:
            return i
    return -1


index = find_student(students, "BN002")
if index == -1:
    print("Student not found.")
else:
    print("Name :", students[index]["name"])
    print("Score:", students[index]["score"])

# Kenapa return INDEX? Supaya setelahnya bisa dipakai untuk:
#   tampilkan -> students[index]
#   update    -> students[index]["score"] = ...
#   hapus     -> students.pop(index)
# Ide ini akan dipakai lagi di program menu (03_review_menu.py).


# -------------------------------------------------------------
# 6. Mencari SEMUA yang cocok
# -------------------------------------------------------------
# Tidak pakai break / return di dalam loop,
# tapi simpan setiap hasil yang cocok ke list baru.
print("\n=== 6. Finding All Matches ===")
passed = []
for student in students:
    if student["score"] >= 80:
        passed.append(student)

for student in passed:
    print(student["name"], "-", student["score"])

# Search nama yang MENGANDUNG kata tertentu (tidak case sensitive)
keyword = "di"                   # bisa diganti: input("Search name: ")
print(f"\nSearch name containing '{keyword}':")
for student in students:
    if keyword.lower() in student["name"].lower():
        print(student["id"], "-", student["name"])
