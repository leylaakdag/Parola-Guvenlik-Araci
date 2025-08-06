import tkinter as tk
from tkinter import ttk, messagebox
import hashlib
import requests
import datetime
import random
import string

# --- Metinler (Türkçe ve İngilizce) ---
texts = {
    "tr": {
        "title": "Parolanız Güvenli mi?",
        "show_password": "Şifreyi Göster",
        "hide_password": "Şifreyi Gizle",
        "analyze_button": "Parolayı Analiz Et",
        "empty_password": "Lütfen bir parola girin.",
        "length_ok": "✅ Uzunluk yeterli.",
        "length_fail": "❌ Parola en az {min_length} karakter olmalı.",
        "lower_ok": "✅ Küçük harf içeriyor.",
        "lower_fail": "❌ Küçük harf içermeli.",
        "upper_ok": "✅ Büyük harf içeriyor.",
        "upper_fail": "❌ Büyük harf içermeli.",
        "digit_ok": "✅ Rakam içeriyor.",
        "digit_fail": "❌ Rakam içermeli.",
        "symbol_ok": "✅ Sembol içeriyor.",
        "symbol_fail": "❌ Sembol içermeli.",
        "common_fail": "❌ Bu parola çok yaygın!",
        "common_ok": "✅ Bu parola yaygın değil.",
        "hibp_fail": "❌ Bu parola {count} kez sızdırılmış!",
        "hibp_ok": "✅ Bu parola HIBP veritabanında yok.",
        "api_error": "API bağlantı hatası!",
        "language_label": "Dil / Language:",
        "toggle_theme": "Koyu Mod",
        "history_button": "Geçmişi Göster",
        "history_title": "Parola Analiz Geçmişi",
        "no_history": "Geçmişte analiz edilen parola bulunamadı.",
        "history_window_close": "Kapat",
        "clear_history": "Geçmişi Temizle",
        "clear_confirm": "Geçmişi tamamen silmek istediğinize emin misiniz?",
        "clear_success": "Geçmiş başarıyla temizlendi.",
        "clear_error": "Geçmiş temizlenirken hata oluştu:",
        "copy_success": "Şifre panoya kopyalandı!",
        "copy_fail": "Kopyalanacak şifre yok.",
        "generate_password": "Şifre Oluştur",
        "copy": "Kopyala",
    },
    "en": {
        "title": "Is Your Password Secure?",
        "show_password": "Show Password",
        "hide_password": "Hide Password",
        "analyze_button": "Analyze Password",
        "empty_password": "Please enter a password.",
        "length_ok": "✅ Length is sufficient.",
        "length_fail": "❌ Password must be at least {min_length} characters.",
        "lower_ok": "✅ Contains lowercase letters.",
        "lower_fail": "❌ Must contain lowercase letters.",
        "upper_ok": "✅ Contains uppercase letters.",
        "upper_fail": "❌ Must contain uppercase letters.",
        "digit_ok": "✅ Contains digits.",
        "digit_fail": "❌ Must contain digits.",
        "symbol_ok": "✅ Contains symbols.",
        "symbol_fail": "❌ Must contain symbols.",
        "common_fail": "❌ This password is very common!",
        "common_ok": "✅ This password is not common.",
        "hibp_fail": "❌ This password has been leaked {count} times!",
        "hibp_ok": "✅ This password was not found in HIBP database.",
        "api_error": "API connection error!",
        "language_label": "Language / Dil:",
        "toggle_theme": "Dark Mode",
        "history_button": "Show History",
        "history_title": "Password Analysis History",
        "no_history": "No password analyses found in history.",
        "history_window_close": "Close",
        "clear_history": "Clear History",
        "clear_confirm": "Are you sure you want to completely delete the history?",
        "clear_success": "History cleared successfully.",
        "clear_error": "Error clearing history:",
        "copy_success": "Password copied to clipboard!",
        "copy_fail": "No password to copy.",
        "generate_password": "Generate Password",
        "copy": "Copy",
    }
}


themes = {
    "light": {
        "bg": "#f0f4f8",
        "fg": "#1a1a2e",
        "entry_bg": "white",
        "entry_fg": "#1a1a2e",
        "button_bg": "#4caf50",
        "button_fg": "white",
        "button_hover_bg": "#45a045",
        "frame_bg": "#f0f4f8",
        "highlight": "#4caf50",
        "text_bg": "white",
        "text_fg": "#1a1a2e",
    },
    "dark": {
        "bg": "#1e1e2f",
        "fg": "#d0d0f0",
        "entry_bg": "#2e2e42",
        "entry_fg": "#d0d0f0",
        "button_bg": "#3a9d4d",
        "button_fg": "white",
        "button_hover_bg": "#2e7d3c",
        "frame_bg": "#1e1e2f",
        "highlight": "#3a9d4d",
        "text_bg": "#2e2e42",
        "text_fg": "#d0d0f0",
    }
}


current_theme = "light"
current_lang = "tr"
min_length = 8
uppercase_required = True
digit_required = True
symbol_required = True

# --- Yardımcı Fonksiyonlar ---

def center_window(win, width=600, height=500):
    screen_width = win.winfo_screenwidth()
    screen_height = win.winfo_screenheight()
    x = int((screen_width - width) / 2)
    y = int((screen_height - height) / 2)
    win.geometry(f"{width}x{height}+{x}+{y}")

def on_enter(e):
    e.widget['background'] = themes[current_theme]['button_hover_bg']

def on_leave(e):
    e.widget['background'] = themes[current_theme]['button_bg']

def apply_theme():
    colors = themes[current_theme]
    window.configure(bg=colors['bg'])
    frame.configure(bg=colors['frame_bg'])
    entry_password.config(bg=colors['entry_bg'], fg=colors['entry_fg'], insertbackground=colors['fg'])
    text_result.config(bg=colors['text_bg'], fg=colors['text_fg'])
    lbl_title.config(bg=colors['frame_bg'], fg=colors['fg'])
    lbl_lang.config(bg=colors['frame_bg'], fg=colors['fg'])
    combo_lang.config(background=colors['entry_bg'], foreground=colors['fg'])
    for btn in buttons:
        btn.configure(bg=colors['button_bg'], fg=colors['button_fg'], activebackground=colors['button_hover_bg'], relief='flat')
        btn.bind("<Enter>", on_enter)
        btn.bind("<Leave>", on_leave)

def toggle_theme():
    global current_theme
    current_theme = "dark" if current_theme == "light" else "light"
    apply_theme()
    btn_theme_toggle.config(text=f"{texts[current_lang]['toggle_theme']} ({'On' if current_theme == 'dark' else 'Off'})")

def change_language(event=None):
    global current_lang
    current_lang = combo_lang.get()
    lbl_title.config(text=texts[current_lang]["title"])
    btn_analyze.config(text=texts[current_lang]["analyze_button"])
    btn_history.config(text=texts[current_lang]["history_button"])
    btn_clear.config(text=texts[current_lang]["clear_history"])
    btn_theme_toggle.config(text=f"{texts[current_lang]['toggle_theme']} ({'On' if current_theme == 'dark' else 'Off'})")

    btn_generate.config(text=texts[current_lang]["generate_password"])
    btn_copy.config(text=texts[current_lang]["copy"])

    if entry_password.cget("show") == "*":
        btn_show_hide.config(text=texts[current_lang]["show_password"])
    else:
        btn_show_hide.config(text=texts[current_lang]["hide_password"])

def check_hibp(password):
    sha1_password = hashlib.sha1(password.encode('utf-8')).hexdigest().upper()
    prefix = sha1_password[:5]
    suffix = sha1_password[5:]
    url = f"https://api.pwnedpasswords.com/range/{prefix}"
    try:
        res = requests.get(url, timeout=5)
        if res.status_code != 200:
            return False, texts[current_lang]["api_error"]
        hashes = (line.split(':') for line in res.text.splitlines())
        for hash_suffix, count in hashes:
            if hash_suffix == suffix:
                return True, texts[current_lang]["hibp_fail"].format(count=count)
        return False, texts[current_lang]["hibp_ok"]
    except:
        return False, texts[current_lang]["api_error"]

def is_common_password(password):
    try:
        with open("10k-most-common.txt", "r", encoding="utf-8") as file:
            common_passwords = set(line.strip().lower() for line in file)
        return password.lower() in common_passwords
    except FileNotFoundError:
        print("Yaygın parola listesi dosyası bulunamadı.")
        return False

def analyze_password():
    password = entry_password.get().strip()
    if not password:
        messagebox.showwarning("Uyarı", texts[current_lang]["empty_password"])
        return

    results = []
    
    if len(password) < min_length:
        results.append(texts[current_lang]["length_fail"].format(min_length=min_length))
    else:
        results.append(texts[current_lang]["length_ok"])


    if any(c.islower() for c in password):
        results.append(texts[current_lang]["lower_ok"])
    else:
        results.append(texts[current_lang]["lower_fail"])

    
    if uppercase_required:
        if any(c.isupper() for c in password):
            results.append(texts[current_lang]["upper_ok"])
        else:
            results.append(texts[current_lang]["upper_fail"])
    else:
        results.append(texts[current_lang]["upper_ok"])

   
    if digit_required:
        if any(c.isdigit() for c in password):
            results.append(texts[current_lang]["digit_ok"])
        else:
            results.append(texts[current_lang]["digit_fail"])
    else:
        results.append(texts[current_lang]["digit_ok"])

    
    symbols = "!@#$%^&*()-_=+[{]}\\|;:'\",<.>/?~"
    if symbol_required:
        if any(c in symbols for c in password):
            results.append(texts[current_lang]["symbol_ok"])
        else:
            results.append(texts[current_lang]["symbol_fail"])
    else:
        results.append(texts[current_lang]["symbol_ok"])


    if is_common_password(password):
        results.append(texts[current_lang]["common_fail"])
    else:
        results.append(texts[current_lang]["common_ok"])

    # HIBP kontrolü
    breached, message = check_hibp(password)
    results.append(message)

    
    text_result.config(state="normal")
    text_result.delete(1.0, tk.END)
    text_result.insert(tk.END, "\n".join(results))
    text_result.config(state="disabled")

    
    save_to_history(password, results)

def save_to_history(password, results_list):
    try:
        with open("analiz_gecmisi.txt", "a", encoding="utf-8") as f:
            time_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            f.write(f"{time_str} - Parola: '{password}'\n")
            for line in results_list:
                f.write(f"    {line}\n")
            f.write("\n")
    except Exception as e:
        print("Geçmiş kaydetme hatası:", e)

def show_history():
    history_win = tk.Toplevel(window)
    history_win.title(texts[current_lang]["history_title"])
    history_win.geometry("600x400")
    history_win.resizable(False, False)
    center_window(history_win, 600, 400)

    text_hist = tk.Text(history_win, wrap="word", font=("Segoe UI", 11))
    text_hist.pack(expand=True, fill="both", padx=10, pady=10)

    try:
        with open("analiz_gecmisi.txt", "r", encoding="utf-8") as f:
            data = f.read()
        if not data.strip():
            text_hist.insert(tk.END, texts[current_lang]["no_history"])
        else:
            text_hist.insert(tk.END, data)
    except FileNotFoundError:
        text_hist.insert(tk.END, texts[current_lang]["no_history"])

    text_hist.config(state="disabled")

    btn_close = ttk.Button(history_win, text=texts[current_lang]["history_window_close"], command=history_win.destroy)
    btn_close.pack(pady=10)

def clear_history():
    result = messagebox.askyesno("Onay", texts[current_lang]["clear_confirm"])
    if result:
        try:
            with open("analiz_gecmisi.txt", "w", encoding="utf-8") as f:
                f.write("")
            messagebox.showinfo("Bilgi", texts[current_lang]["clear_success"])
        except Exception as e:
            messagebox.showerror("Hata", f"{texts[current_lang]['clear_error']} {e}")

def generate_password():
    length = max(min_length, 12)
    charset = string.ascii_lowercase
    if uppercase_required:
        charset += string.ascii_uppercase
    if digit_required:
        charset += string.digits
    if symbol_required:
        charset += "!@#$%^&*()-_=+[{]}\\|;:'\",<.>/?~"

    password_chars = []

    # En az 1 gerekli karakter tipi ekle
    if uppercase_required:
        password_chars.append(random.choice(string.ascii_uppercase))
    if digit_required:
        password_chars.append(random.choice(string.digits))
    if symbol_required:
        password_chars.append(random.choice("!@#$%^&*()-_=+[{]}\\|;:'\",<.>/?~"))
    password_chars.append(random.choice(string.ascii_lowercase))

    # Geri kalanını rastgele seç
    password_chars += [random.choice(charset) for _ in range(length - len(password_chars))]
    random.shuffle(password_chars)

    generated = ''.join(password_chars)
    entry_password.delete(0, tk.END)
    entry_password.insert(0, generated)

def toggle_password_visibility():
    if entry_password.cget("show") == "*":
        entry_password.config(show="")
        btn_show_hide.config(text=texts[current_lang]["hide_password"])
    else:
        entry_password.config(show="*")
        btn_show_hide.config(text=texts[current_lang]["show_password"])

def copy_password():
    pwd = entry_password.get().strip()
    if pwd:
        window.clipboard_clear()
        window.clipboard_append(pwd)
        messagebox.showinfo("Bilgi", texts[current_lang]["copy_success"])
    else:
        messagebox.showwarning("Uyarı", texts[current_lang]["copy_fail"])


window = tk.Tk()
window.title(texts[current_lang]["title"])
center_window(window, 600, 500)
window.resizable(False, False)
window.option_add("*Font", ("Segoe UI",10))

frame = tk.Frame(window)
frame.pack(padx=20, pady=15, fill="both", expand=True)

lbl_title = tk.Label(frame, text=texts[current_lang]["title"], font=("Segoe UI", 20, "bold"))
lbl_title.pack(pady=(0,20))

entry_password = tk.Entry(frame, width=30, font=("Segoe UI", 14), show="*")
entry_password.pack(pady=(0,10))

btn_show_hide = tk.Button(frame, text=texts[current_lang]["show_password"], width=15, command=toggle_password_visibility)
btn_show_hide.pack()

frame_buttons = tk.Frame(frame)
frame_buttons.pack(pady=20, fill="x")

btn_analyze = tk.Button(frame_buttons, text=texts[current_lang]["analyze_button"], width=15, command=analyze_password)
btn_generate = tk.Button(frame_buttons, text=texts[current_lang]["generate_password"], width=15, command=generate_password)
btn_copy = tk.Button(frame_buttons, text=texts[current_lang]["copy"], width=15, command=copy_password)

btn_analyze.pack(side="left", padx=10)
btn_generate.pack(side="left", padx=10)
btn_copy.pack(side="left", padx=10)

frame_bottom = tk.Frame(frame)
frame_bottom.pack(fill="x", pady=(10,0))

lbl_lang = tk.Label(frame_bottom, text=texts[current_lang]["language_label"])
lbl_lang.pack(side="left")

combo_lang = ttk.Combobox(frame_bottom, values=["tr", "en"], width=5, state="readonly")
combo_lang.set(current_lang)
combo_lang.pack(side="left", padx=5)
combo_lang.bind("<<ComboboxSelected>>", change_language)

btn_theme_toggle = tk.Button(frame_bottom, text=f"{texts[current_lang]['toggle_theme']} (Off)", width=15, command=toggle_theme)
btn_theme_toggle.pack(side="left", padx=15)

btn_history = tk.Button(frame_bottom, text=texts[current_lang]["history_button"], width=15, command=show_history)
btn_history.pack(side="right", padx=5)

btn_clear = tk.Button(frame_bottom, text=texts[current_lang]["clear_history"], width=15, command=clear_history)
btn_clear.pack(side="right", padx=5)

text_result = tk.Text(frame, height=8, state="disabled", wrap="word")
text_result.pack(fill="both", expand=True)

buttons = [btn_analyze, btn_generate, btn_copy, btn_theme_toggle, btn_history, btn_clear]

apply_theme()

window.mainloop()
