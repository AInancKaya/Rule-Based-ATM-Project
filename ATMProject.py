import tkinter as tk

HESAP_NO = "123456"
PIN = "1234"
bakiye = 1000
giris = False
pin_hata = 0
islemler = []
dil = None
beklenen_islem = None

METIN = {
    "tr": {
        "welcome": "ATM'ye Hoş Geldiniz\nHesap No ve PIN giriniz",
        "help": "Yardım ister misiniz?",
        "menu": "Ne yapmak istiyorsunuz?",
        "wrong": "Hesap numarası veya PIN hatalı",
        "blocked": "3 kez hatalı giriş!\nKart bloke edildi.",
        "balance": "Güncel bakiyeniz: ",
        "insufficient": "Yetersiz bakiye",
        "enter_amount": "Lütfen miktar belirtiniz",
        "unknown": "Sizi anlayamadım",
        "withdraw_done": "{} TL çekildi\nKalan bakiye: {} TL",
        "deposit_done": "{} TL yatırıldı\nBakiye: {} TL",
        "summary_empty": "Bugün işlem yapılmadı",
        "summary_text": "Gün Sonu Özeti:\n{}",
        "buttons": {
            "balance": "Bakiye",
            "withdraw": "Para Çek",
            "deposit": "Para Yatır",
            "summary": "Gün Sonu",
            "confirm": "ONAY",
            "exit": "ÇIKIŞ"
        }
    },
    "en": {
        "welcome": "Welcome to ATM\nEnter account number and PIN",
        "help": "Do you need help?",
        "menu": "What would you like to do?",
        "wrong": "Wrong account number or PIN",
        "blocked": "Card blocked after 3 attempts",
        "balance": "Current balance: ",
        "insufficient": "Insufficient balance",
        "enter_amount": "Please enter amount",
        "unknown": "I could not understand",
        "withdraw_done": "{} TL withdrawn\nRemaining balance: {} TL",
        "deposit_done": "{} TL deposited\nBalance: {} TL",
        "summary_empty": "No transactions today",
        "summary_text": "Daily Summary:\n{}",
        "buttons": {
            "balance": "Balance",
            "withdraw": "Withdraw",
            "deposit": "Deposit",
            "summary": "Summary",
            "confirm": "CONFIRM",
            "exit": "EXIT"
        }
    }
}

istekler = {
    "tr": {
        "balance": ["bakiye"],
        "withdraw": ["çek", "para çek"],
        "deposit": ["yatır", "para yatır"],
        "summary": ["özet", "gün sonu"],
        "help": ["evet", "yardım", "yardım istiyorum", "olur"]
    },
    "en": {
        "balance": ["balance"],
        "withdraw": ["withdraw"],
        "deposit": ["deposit"],
        "summary": ["summary"],
        "help": ["yes", "help", "ok"]
    }
}

def istek_bul(metin):
    metin = metin.lower()
    for istek, kelimeler in istekler[dil].items():
        for k in kelimeler:
            if k in metin:
                return istek
    return "unknown"

def miktar_bul(m):
    for k in m.split():
        if k.isdigit():
            return int(k)
    return None

def islem(metin):
    global giris, pin_hata, bakiye, beklenen_islem

    if not giris:
        if HESAP_NO in metin and PIN in metin:
            giris = True
            return METIN[dil]["help"]
        else:
            pin_hata += 1
            if pin_hata >= 3:
                return METIN[dil]["blocked"]
            return METIN[dil]["wrong"]

    if beklenen_islem:
        miktar = miktar_bul(metin)
        if not miktar:
            return METIN[dil]["enter_amount"]

        if beklenen_islem == "withdraw":
            if miktar > bakiye:
                return METIN[dil]["insufficient"]
            bakiye -= miktar
            islemler.append(f"- {miktar} TL")
            beklenen_islem = None
            return METIN[dil]["withdraw_done"].format(miktar, bakiye)

        if beklenen_islem == "deposit":
            bakiye += miktar
            islemler.append(f"+ {miktar} TL")
            beklenen_islem = None
            return METIN[dil]["deposit_done"].format(miktar, bakiye)

    istek = istek_bul(metin)

    if istek == "withdraw":
        beklenen_islem = "withdraw"
        return METIN[dil]["enter_amount"]

    if istek == "deposit":
        beklenen_islem = "deposit"
        return METIN[dil]["enter_amount"]

    if istek == "balance":
        return METIN[dil]["balance"] + str(bakiye) + " TL"

    if istek == "summary":
        return METIN[dil]["summary_text"].format("\n".join(islemler)) if islemler else METIN[dil]["summary_empty"]

    if istek == "help":
        return METIN[dil]["menu"]

    return METIN[dil]["unknown"]

def gonder():
    ekran.config(text=islem(entry.get()))
    entry.delete(0, tk.END)

def yaz_ve_gonder(t):
    entry.insert(0, t)
    gonder()

def dil_sec(secim):
    global dil
    dil = secim
    secim_frame.destroy()
    atm_frame.pack(fill="both", expand=True)

    btn_bakiye.config(text=METIN[dil]["buttons"]["balance"])
    btn_cek.config(text=METIN[dil]["buttons"]["withdraw"])
    btn_yatir.config(text=METIN[dil]["buttons"]["deposit"])
    btn_ozet.config(text=METIN[dil]["buttons"]["summary"])
    btn_onay.config(text=METIN[dil]["buttons"]["confirm"])
    btn_cikis.config(text=METIN[dil]["buttons"]["exit"])

    ekran.config(text=METIN[dil]["welcome"])
    entry.focus_set()

def cikis():
    p.destroy()

p = tk.Tk()
p.title("ATM")
p.geometry("620x720")
p.configure(bg="#e0e0e0")

secim_frame = tk.Frame(p, bg="#e0e0e0")
secim_frame.pack(pady=60)

tk.Label(secim_frame, text="Dil Seçiniz / Select Language",
         font=("Arial", 14), bg="#e0e0e0").pack(pady=10)

tk.Button(secim_frame, text="Türkçe", width=20,
          command=lambda: dil_sec("tr")).pack(pady=5)
tk.Button(secim_frame, text="English", width=20,
          command=lambda: dil_sec("en")).pack(pady=5)

atm_frame = tk.Frame(p, bg="#e0e0e0")

ekran_frame = tk.Frame(atm_frame, bg="#1f3c5b", width=520, height=280)
ekran_frame.pack(pady=20)

ekran = tk.Label(ekran_frame, bg="#1f3c5b", fg="white",
                 font=("Arial", 13), wraplength=480, justify="center")
ekran.place(relx=0.5, rely=0.5, anchor="center")

entry = tk.Entry(atm_frame, width=42, font=("Arial", 11))
entry.pack(pady=10)
entry.bind("<Return>", lambda event: gonder())

btn_onay = tk.Button(atm_frame, width=15, command=gonder)
btn_onay.pack(pady=5)

btn_cikis = tk.Button(atm_frame, width=15, command=cikis)
btn_cikis.pack(pady=5)

btn_frame = tk.Frame(atm_frame, bg="#e0e0e0")
btn_frame.pack(pady=20)


btn_bakiye = tk.Button(btn_frame, width=15,
                       command=lambda: yaz_ve_gonder(METIN[dil]["buttons"]["balance"].lower()))
btn_bakiye.grid(row=0, column=0, pady=10)

btn_cek = tk.Button(btn_frame, width=15,
                    command=lambda: yaz_ve_gonder(METIN[dil]["buttons"]["withdraw"].lower()))
btn_cek.grid(row=1, column=0, pady=10)


btn_yatir = tk.Button(btn_frame, width=15,
                      command=lambda: yaz_ve_gonder(METIN[dil]["buttons"]["deposit"].lower()))
btn_yatir.grid(row=0, column=2, pady=10)


btn_ozet = tk.Button(btn_frame, width=15,
                     command=lambda: yaz_ve_gonder(METIN[dil]["buttons"]["summary"].lower()))
btn_ozet.grid(row=1, column=2, pady=10)

p.bind("<Escape>", lambda e: cikis())

p.mainloop()
