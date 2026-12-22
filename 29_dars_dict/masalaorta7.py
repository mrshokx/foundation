grades = {
    "Ali": {"Matematika": 85, "Fizika": 90, "Ingliz tili": 78},
    "Vali": {"Matematika": 88, "Fizika": 85, "Ingliz tili": 82},
    "Hasan": {"Matematika": 92, "Fizika": 80, "Ingliz tili": 85}
}
eng_ball={}
eng_talaba={}
for ism, fanlar in grades.items():
    for fan, ball in fanlar.items():
        if fan not in eng_ball or ball > eng_ball[fan]:
            eng_ball[fan] = ball
            eng_talaba[fan] = ism

for fan in eng_ball:
    print(f"{fan} bo'yicha eng yuqori ball: {eng_talaba[fan]} ({eng_ball[fan]})")