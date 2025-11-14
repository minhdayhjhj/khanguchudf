import tkinter as tk
from tkinter import scrolledtext, messagebox
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from time import sleep

class FriendToolApp:
    def __init__(self, root):
        self.root = root
        self.root.title("KhangDevx Auto Friend Tool")
        self.root.geometry("700x500")
        self.root.configure(bg="#1e1e1e")

        self.banner = tk.Label(root, text="KHANGDEVX AUTO FRIEND TOOL", font=("Consolas", 16, "bold"), fg="#00ffff", bg="#1e1e1e")
        self.banner.pack(pady=10)

        self.cookie_label = tk.Label(root, text="Nhập Cookie Facebook:", font=("Arial", 12), fg="#ffffff", bg="#1e1e1e")
        self.cookie_label.pack()
        self.cookie_entry = tk.Entry(root, width=80)
        self.cookie_entry.pack(pady=5)

        self.start_button = tk.Button(root, text="Bắt đầu", command=self.start_process, bg="#00cc66", fg="white", font=("Arial", 11, "bold"))
        self.start_button.pack(pady=10)

        self.log_area = scrolledtext.ScrolledText(root, width=85, height=20, bg="#262626", fg="#00ff99", font=("Consolas", 10))
        self.log_area.pack(pady=10)

    def log(self, message):
        self.log_area.insert(tk.END, message + "\n")
        self.log_area.see(tk.END)

    def start_process(self):
        cookie = self.cookie_entry.get()
        if not cookie:
            messagebox.showerror("Lỗi", "Vui lòng nhập Cookie Facebook!")
            return

        self.log("🔍 Đang kiểm tra tài khoản...")
        driver = self.setup_driver(cookie)
        name = self.check_account(driver)
        if not name:
            self.log("❌ Cookie không hợp lệ hoặc tài khoản bị đăng xuất.")
            driver.quit()
            return

        self.log(f"✅ Đăng nhập thành công: {name}")
        self.log("🚀 Bắt đầu gửi lời mời kết bạn từ gợi ý...")
        self.auto_add_friends(driver)
        driver.quit()
        self.log("🎉 Hoàn tất!")

    def setup_driver(self, cookie):
        options = Options()
        options.add_argument("--headless")
        options.add_argument("--disable-blink-features=AutomationControlled")
        driver = webdriver.Chrome(options=options)
        driver.get("https://mbasic.facebook.com")
        driver.delete_all_cookies()
        for part in cookie.split(";"):
            if "=" in part:
                name, value = part.strip().split("=", 1)
                driver.add_cookie({'name': name, 'value': value})
        return driver

    def check_account(self, driver):
        try:
            driver.get("https://mbasic.facebook.com/me")
            return driver.title
        except:
            return None

    def auto_add_friends(self, driver):
        driver.get("https://mbasic.facebook.com/friends/center/suggestions/")
        links = driver.find_elements(By.XPATH, "//a[contains(@href, '/a/friends/add/')]")
        count = 0
        for link in links:
            href = link.get_attribute("href")
            if href:
                driver.get(href)
                count += 1
                self.log(f"[{count}] Đã gửi lời mời kết bạn tới: {href}")
                sleep(3)

if __name__ == "__main__":
    root = tk.Tk()
    app = FriendToolApp(root)
    root.mainloop()
