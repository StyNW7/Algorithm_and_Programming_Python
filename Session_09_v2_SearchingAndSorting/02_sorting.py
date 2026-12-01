# =============================================================
# Session 09 (v2) - Part 2: Function Sort in List
# =============================================================
# Sorting = menyusun item di list dengan urutan tertentu
# (kecil -> besar, atau A -> Z). Python sudah menyediakan:
#   list.sort()   -> mengubah list ASLI
#   sorted(list)  -> membuat list BARU, list asli tetap
# =============================================================


# -------------------------------------------------------------
# 1. sort()  -> ascending (kecil ke besar)
# -------------------------------------------------------------
print("=== 1. sort() ===")
numbers = [40, 10, 30, 20]
numbers.sort()
print(numbers)                   # [10, 20, 30, 40]

names = ["Siti", "Andi", "Budi"]
names.sort()
print(names)                     # ['Andi', 'Budi', 'Siti'] -> A ke Z

numbers = [40, 10, 30, 20]
numbers.sort(reverse=True)       # descending (besar ke kecil)
print(numbers)                   # [40, 30, 20, 10]

# Hal yang perlu diingat tentang sort():
# 1) Mengubah list aslinya secara langsung
# 2) Tidak me-return apa-apa -> numbers = numbers.sort() adalah KESALAHAN
wrong = [3, 1, 2].sort()
print(wrong)                     # None
# 3) Huruf KAPITAL (A-Z) diurutkan sebelum huruf kecil (a-z)
words = ["banana", "Cherry", "apple"]
words.sort()
print(words)                     # ['Cherry', 'apple', 'banana']


# -------------------------------------------------------------
# 2. sorted()  -> return list baru, list asli tidak berubah
# -------------------------------------------------------------
print("\n=== 2. sorted() ===")
numbers = [40, 10, 30, 20]
new_numbers = sorted(numbers)

print(numbers)                   # [40, 10, 30, 20] -> tetap
print(new_numbers)               # [10, 20, 30, 40]
print(sorted(numbers, reverse=True))   # [40, 30, 20, 10]

# Pakai yang mana?
#   list.sort()  -> kalau urutan asli sudah tidak dibutuhkan
#   sorted(list) -> kalau urutan asli masih mau disimpan


# -------------------------------------------------------------
# 3. Sorting dengan key
# -------------------------------------------------------------
# key diisi sebuah FUNCTION. Python akan mengurutkan berdasarkan
# nilai yang di-return function tersebut untuk setiap item.
print("\n=== 3. Sorting with key ===")

# a) Urut berdasarkan panjang kata -> key=len
words = ["banana", "kiwi", "apple", "fig"]
print(sorted(words, key=len))    # ['fig', 'kiwi', 'apple', 'banana']

# b) Urut A-Z tanpa peduli huruf besar/kecil -> key=str.lower
words = ["banana", "Cherry", "apple"]
print(sorted(words, key=str.lower))    # ['apple', 'banana', 'Cherry']

# c) Urut list of dictionaries -> buat function sendiri
students = [
    {"id": "BN001", "name": "Budi", "score": 85},
    {"id": "BN002", "name": "Siti", "score": 92},
    {"id": "BN003", "name": "Andi", "score": 78},
]


def get_score(student):
    return student["score"]      # urutkan berdasarkan score


def get_name(student):
    return student["name"]       # urutkan berdasarkan name


print("Ranking (score tertinggi dulu):")
for student in sorted(students, key=get_score, reverse=True):
    print(student["name"], "-", student["score"])

print("\nUrut nama A-Z:")
for student in sorted(students, key=get_name):
    print(student["name"], "-", student["score"])

# Catatan: tulis key=get_score (TANPA tanda kurung).
# Kita memberikan function-nya, bukan memanggilnya.
