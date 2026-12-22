def get_valid_input():
    while True:
        try:
            javob = input("Javobingiz: ").upper()
            if javob not in ["A", "B", "C", "D"]:
                raise ValueError
            return javob
        except ValueError:
            print("Faqat A, B, C yoki D yozing!")
