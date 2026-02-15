import turtle
t = turtle.Turtle()

# --- ÖĞRETMEN GÖSTERİMİ ---
# Kullanıcıdan mesafe ve renk alalım.
mesafe = int(input("Mesafe gir (0-200): "))
renk = input("Renk gir (yeşil/kırmızı/mavi): ")

# --- ÖĞRENCİ GÖREVİ ---
# 1. Eğer mesafe 100'den büyükse VE renk "yeşil" ise:
#    Kalem kalınlığını 10 yap (t.width) ve yeşil renkte mesafe kadar ileri git.
# 2. Eğer mesafe 100'den küçükse VEYA renk "kırmızı" ise:
#    Kalem kalınlığını 2 yap ve kırmızı renkte mesafe kadar ileri git (elif kullan).
# 3. Şartlar uymuyorsa siyah renkte 50 adım git (else kullan).

# KODUNU AŞAĞIYA TAMAMLA:
