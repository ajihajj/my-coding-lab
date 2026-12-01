import tkinter as tk
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import threading
import schedule

# ================= CONFIG =================
MODEM_URL = "http://192.168.1.1"
USERNAME = "user"
PASSWORD = "user1234"
CHROMEDRIVER_PATH = r"C:\chromedriver\chromedriver.exe"
HEADLESS = False
# =========================================


def reboot_modem():
    try:
        options = Options()
        if HEADLESS:
            options.add_argument("--headless=new")

        service = Service(CHROMEDRIVER_PATH)
        driver = webdriver.Chrome(service=service, options=options)
        wait = WebDriverWait(driver, 30)

        driver.get(MODEM_URL)

        # ================= LOGIN =================
        wait.until(EC.presence_of_element_located((By.ID, "user_name"))).send_keys(USERNAME)
        driver.find_element(By.ID, "loginpp").send_keys(PASSWORD)
        driver.find_element(By.ID, "login_btn").click()

        time.sleep(3)

        # ================= MANAGEMENT MENU =================
        management_menu = wait.until(
            EC.element_to_be_clickable((By.ID, "first_menu_manage"))
        )
        driver.execute_script("arguments[0].click();", management_menu)

        time.sleep(1.5)

        # ================= DEVICE REBOOT (FIX UTAMA) =================
        # Menu ini TIDAK bisa diklik Selenium → panggil JS langsung
        driver.execute_script("menuLeft.changeThrMenu(null, 0);")
        time.sleep(2)

        # ================= CLICK REBOOT BUTTON =================
        reboot_button = wait.until(
            EC.element_to_be_clickable((By.ID, "Restart_button"))
        )
        driver.execute_script("arguments[0].click();", reboot_button)

        time.sleep(3)
        driver.quit()

        print("✅ Modem berhasil direboot")

    except Exception as e:
        print(f"❌ Gagal reboot modem: {e}")


# ================= SCHEDULE =================
def schedule_reboot():
    schedule.every().day.at("02:00").do(reboot_modem)
    schedule.every().day.at("14:00").do(reboot_modem)

    while True:
        schedule.run_pending()
        time.sleep(30)


# ================= TKINTER GUI =================
def start_gui():
    root = tk.Tk()
    root.title("Auto Reboot Modem IndiHome")

    tk.Label(
        root,
        text="Auto Reboot Modem IndiHome\n(02:00 & 14:00)",
        font=("Arial", 14),
        justify="center"
    ).pack(pady=10)

    tk.Button(
        root,
        text="Reboot Sekarang",
        font=("Arial", 12),
        width=20,
        command=reboot_modem
    ).pack(pady=10)

    tk.Button(
        root,
        text="Keluar",
        font=("Arial", 12),
        width=20,
        command=root.destroy
    ).pack(pady=5)

    threading.Thread(target=schedule_reboot, daemon=True).start()
    root.mainloop()


if __name__ == "__main__":
    start_gui()
