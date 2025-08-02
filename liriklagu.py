import time

def print_lirik():
    lines = [
        ("...", 0.2),
        ("Kami tetap di sini..", 0.2),
        ("Apapun yang kan terjadi", 0.2),
        ("Engkau slalu di hati", 0.3),
        ("Engkau jiwa raga kami", 0.3),
        ("Kemenanganmu..", 0.3),
        ("Kekalahanmu..", 0.3),
        ("Takkan merubah warna kami", 0.3),
        ("Biru di hatiku..", 0.3),
        ("Biru di jiwaku..", 0.3),
        ("Biru di hatiku..", 0.3),
        ("Kami mendukungmu..", 0.3),
        ("AAKKHHHH kagok edan, THREE-PEAT KEUN SAKALIAN POKONAMAH!!! 🔥 ", 0.1),
        ("FARHAN AKMAL:} 💙", 0.1)
    ]

    for kalimat, char_delay in lines:
        for char in kalimat:
            print(char, end='', flush=True)
            time.sleep(char_delay)
        print()  # pindah baris

# Panggil fungsi
print_lirik()