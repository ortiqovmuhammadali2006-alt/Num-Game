import random

def sonni_top():
    print("=" * 45)
    print("   SONNI TOP O'YINIGA XSH KELIBSIZ!   ")
    print("=" * 45)

    print("\nQiyinlik darajasini tanlang:")
    print("  1 - Oson    (1-50,   10 urinish)")
    print("  2 - O'rta   (1-100,  7 urinish)")
    print("  3 - Qiyin   (1-200,  6 urinish)")
    print("  4 - Ekspert (1-500,  5 urinish)")

    while True:
        daraja = input("\nDarajani tanlang (1-4): ")
        if daraja == "1":
            max_son, max_urinish = 50, 10
            break
        elif daraja == "2":
            max_son, max_urinish = 100, 7
            break
        elif daraja == "3":
            max_son, max_urinish = 200, 6
            break
        elif daraja == "4":
            max_son, max_urinish = 500, 5
            break
        else:
            print("Iltimos, 1-4 orasida tanlang!")

    secret = random.randint(1, max_son)
    attempts = 0
    low, high = 1, max_son  # oraliq kuzatuvi

    print(f"\nMen 1 dan {max_son} gacha son o'yladim.")
    print(f"Sizda {max_urinish} ta urinish bor. Omad!\n")

    while attempts < max_urinish:
        qolgan = max_urinish - attempts
        print(f"[Urinish: {attempts + 1}/{max_urinish} | Qolgan: {qolgan} | Oraliq: {low} - {high}]")

        try:
            son = int(input("Taxminingizni kiriting: "))
        except ValueError:
            print("Iltimos, faqat son kiriting!\n")
            continue

        if son < 1 or son > max_son:
            print(f"Iltimos, 1 va {max_son} orasida son kiriting!\n")
            continue

        attempts += 1

        if son < secret:
            low = son + 1  # oraliqning quyi chegarasi yangilanadi
            print(f"Kattaroq! ({low} - {high} orasida qidiring)\n")
        elif son > secret:
            high = son - 1  # oraliqning yuqori chegarasi yangilanadi
            print(f"Kichikroq! ({low} - {high} orasida qidiring)\n")
        else:
            print("=" * 45)
            print(f"  TO'G'RI TOPDINGIZ!")
            print(f"  Yashirin son: {secret}")
            print(f"  Urinishlar soni: {attempts}/{max_urinish}")
            if attempts <= max_urinish // 2:
                print("  Natija: AJOYIB!")
            elif attempts <= max_urinish - 2:
                print("  Natija: YAXSHI!")
            else:
                print("  Natija: MEH, lekin topdingiz!")
            print("=" * 45)
            return

    print("=" * 45)
    print(f"  URINISHLAR TUGADI! Yashirin son: {secret}")
    print("=" * 45)

while True:
    sonni_top()
    qayta = input("\nQayta o'ynaysizmi? (ha/yo'q): ").strip().lower()
    if qayta != "ha":
        print("O'yin tugadi. Xayr!")
        break