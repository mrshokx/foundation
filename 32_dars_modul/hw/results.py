from tabulate import tabulate


def ball_hisobla(holat):
    """Bitta savol uchun ball qaytaradi: to'g'ri javob = 10, xato = 0."""
    if holat == "Xato":
        return 0
    return 10


def tezlik_bonusi(ortacha):
    """O'rtacha vaqtga qarab bonus qaytaradi: 3 s dan kam = +20, 5 s dan kam = +10."""
    if ortacha < 3:
        return 20
    elif ortacha < 5:
        return 10
    return 0


def natija_chiqar(natijalar, togri_soni, xato_soni, jami_ball, umumiy_vaqt):
    """O'yin natijalarini, ballarni va motivatsion xabarni chiqaradi."""
    ortacha = umumiy_vaqt / len(natijalar)          # aniq o'rtacha vaqt
    asosiy_ball = jami_ball                         # har bir to'g'ri javob = 10 ball
    bonus_ball = tezlik_bonusi(ortacha)             # bonus bitta marta, o'rtacha vaqtga qarab
    yakuniy_ball = asosiy_ball + bonus_ball

    umumiy = [
        ["📝 Jami savollar", f"{len(natijalar)} ta"],
        ["✅ To'g'ri javoblar", f"{togri_soni} ta"],
        ["❌ Noto'g'ri javoblar", f"{xato_soni} ta"],
        ["⏰ Umumiy vaqt", f"{umumiy_vaqt} soniya"],
        ["📊 O'rtacha vaqt", f"{round(ortacha, 2)} soniya"],
        ["🎯 To'g'ri javoblar uchun", f"{asosiy_ball} ball"],
        ["⚡ Tezlik uchun bonus", f"+{bonus_ball} ball"],
        ["🏆 Umumiy ball", f"{yakuniy_ball} ball"],
    ]
    print()
    print("          🏁 NATIJALAR")
    print(tabulate(umumiy, tablefmt="fancy_grid"))
    print()

    if yakuniy_ball >= 90:
        print("🔥 Ajoyib ishladingiz! Tezlik ham, aniqlik ham juda zo'r!")
    elif yakuniy_ball >= 60:
        print("💪 Yaxshi natija! Biroz ko'proq mashq qilsangiz yanada kuchli bo'lasiz!")
    else:
        print("🙂 Hali hammasi oldinda! Mashq qilsangiz juda yaxshilanadi.")