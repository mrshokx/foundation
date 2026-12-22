import results
import time
import problems

def kirish_ekrani():
    """O'yin qoidalarini va amallarni ekranga chiqaradi."""
    print("=" * 41)
    print("   🧮 MATH RACE O'YINIGA XUSH KELIBSIZ!")
    print("=" * 41)
    print()
    print("Sizga 10 ta matematik misol beriladi.")
    print("Maqsad: iloji boricha TEZ va TO'G'RI javob berish.")
    print()
    print("Matematik amallar:")
    print("  ➕  Qo'shish")
    print("  ➖  Ayirish")
    print("  ✖️  Ko'paytirish")
    print("  ➗  Bo'lish")
    print("  x²  Kvadratga oshirish   (masalan: 3 ^ 2)")
    print("  √   Ildiz chiqarish      (masalan: √16)")
    print()
    print("Vaqtingiz: sekundlarda o'lchanadi ⏰")
    print("Ball berish:")
    print("  ✔️  To'g'ri javob = 10 ball")
    print("  ⚡  Tez yechsangiz bonus ball olasiz!")
    input("Boshlash uchun [ENTER] tugmasini bosing...")
def daraja_tanlash():
    """Foydalanuvchidan darajani so'raydi va 1 yoki 2 qaytaradi."""
    print("Darajani tanlang:")
    print("  [1] Level 1 — faqat arifmetika")
    print("  [2] Level 2 — aralash (ildiz va daraja ham bor)")
    while True:
        tanlov = input("Tanlovingiz: ")
        if tanlov == "1" or tanlov == "2":
            return int(tanlov)
        print("⚠️ Faqat 1 yoki 2 ni kiriting!")

def oyin():
    """Bitta to'liq o'yin: kirish, 10 ta savol va natijalar."""
    xato_javobi=0
    togri_soni=0
    jami_ball=0
    natijalar=[]

    kirish_ekrani()
    daraja=daraja_tanlash()
    oyin_boshi=time.time()
    for i in range(1,11):
        print("-"*30)
        print(f"         SAVOL{i}/10        ")
        print("-"*30)
        print("Misol:")
        savol, togri_javob=problems.savol_yarat(daraja)
        print(savol)

        boshlash = time.time()  
        try:               
            javob = int(input("Javobingiz = "))
        except ValueError:
            vaqt=round(time.time()-boshlash, 2)
            print("Butun son kiritish kere edi😉")
            print(f"❌ Bu javob xato hisoblandi. To'g'ri javob: {togri_javob}")
            javob="-"
            holat="Xato"
            xato_javobi+=1
        else:
            vaqt = round(time.time() - boshlash, 2)  
            if javob == togri_javob:
                print("✅ To'g'ri!")
                print(f"⏱ Sarflangan vaqt: {vaqt} soniya")
                holat="To'g'ri"
                togri_soni+=1
            else:
                print(f"❌ Xato! To'g'ri javob: {togri_javob}")
                holat="Xato"
                xato_javobi+=1
        print()
        ball = results.ball_hisobla(holat)
        jami_ball+=ball
        natijalar.append([i, savol, javob, togri_javob, holat, vaqt, ball])
    print()
    print("=" * 42)
    print("            🎉 O'YIN TUGADI! 🎉")
    print("=" * 42)

    umumiy_vaqt = round(time.time() - oyin_boshi, 2)     
    results.natija_chiqar(natijalar, togri_soni, xato_javobi, jami_ball, umumiy_vaqt)
print()
while True:
    oyin()
    print()
    print("O'yinni qayta o'ynaysizmi?")
    print("[1] Ha, qayta boshlash")
    print("[2] Yo'q, chiqish")
    tanlov = input("Tanlovingiz: ")
    if tanlov != "1":
        print("Xayr! Yana o'ynashga keling 👋🤺")
        print()
        break