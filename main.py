with open("baholar.txt", "w") as f:
    n = int(input("Nechta talaba kiritasiz: "))
    for i in range(n):
        ism = input("Talaba ismi: ")
        baho = int(input("Bahosi: "))
        if 0 <= baho <= 5:
            f.write(ism + "," + str(baho) + "\n")
        else:
            print("Xato baho! (0-5 oralig'ida bo'lishi kerak)")
with open("baholar.txt", "a") as f:
   pass
with open("baholar.txt", "r") as f:
    data = f.read().splitlines()
baholar = []
eng_katta = 0
for line in data:
    ism, baho = line.split(",")
    baho = int(baho)
    baholar.append(baho)
    if baho > eng_katta:
        eng_katta = baho
orta = sum(baholar) / len(baholar)
print("O'rtacha baho:", orta)
print("Eng yuqori baho:", eng_katta)
qidir = input("Qaysi talabani qidirasiz: ")
for line in data:
    ism, baho = line.split(",")
    if ism.lower() == qidir.lower():
        print(f"{ism} bahosi: {baho}")
with open("natija.txt", "w") as f:
    f.write(f"O'rtacha baho: {orta}\n")
    f.write(f"Eng yuqori baho: {eng_katta}\n")
# bu kod talabalarni o'rtacha baxosini chiqaradi
#hamda talaba sonini foydalanivchidan surash orqali takaba kiritadi
#hamda talabalar orasidan talaba qidiradi va mavjud talabani chiqaradi