from questions import questions
from utils import get_valid_input
def start_quiz():
    print("🧠 Python Test Tizimiga xush kelibsiz!")
    ball = 0
    raqam = 0

    for q in questions:
        raqam += 1
        print(str(raqam) + ".", q["savol"])
        for v in q["variantlar"]:
            print(v)

        javob = get_valid_input()
        if javob == q["togrisi"]:
            print("✅ To'g'ri!\n")
            ball += 1
        else:
            print("❌ Noto'g'ri! To'g'ri javob:", q["togrisi"], "\n")

    print("🧾 Test yakunlandi. Sizning ballingiz:", ball, "/", len(questions))
    if ball <= 1:
        print("Baho: Yomon")
    elif ball <= 3:
        print("Baho: Qoniqarli")
    elif ball == 4:
        print("Baho: Yaxshi")
    else:
        print("Baho: A'lo")