import requests
import os
import time
import sys
import re
import socket

# ==============================================
#        WEB VIRUS & SAFETY SCANNER
#             BY ILHAMGZ_OFFICIAL
# ==============================================

def clear():
    os.system('clear' if os.name == 'posix' else 'cls')

def banner():
    print("""
╔═══════════════════════════════════════════════╗
║  ██████  ██▓███   ██████  ██▓     ██▓    ▓█████ 
║▒██    ▒ ▓██░  ██▒██    ▒ ▓██▒     ▓██▒    ▓█   ▀ 
║░ ▓██▄   ▓██░ ██▒░ ▓██▄   ▒██░     ▒██░    ▒███   
║  ▒   ██▒▒██▄█▓▒ ░ ▒   ██▒▒██░     ▒██░    ▒▓█  ▄ 
║▒██████▒▒▒██▒ █▄ ▒██████▒░░██████▒░██████▒░▒████▒
║▒ ▒▓▒ ▒ ░▒▓▒ ▒ ░ ▒ ▒▓▒ ▒ ░ ░░▓  ░░ ░░▓  ░░░ ▒░ ░
║░ ░▒  ░ ░░▒▒ ▄▌ ░ ░▒  ░ ░ ░ ▒  ░ ░ ▒  ░ ░ ░  ░
║░  ░  ░  ░░ ▐▌  ░ ░  ░  ░   ░ ░      ░ ░      ░ 
║░      ░   ░  ░      ░  ░      ░  ░   ░  ░   ░  ░ 
║                                               
║════════════════════════════════════════════════
║     ⚡ ULTIMATE VIRUS & PHISHING SCANNER ⚡                 
║            BY ILHAMGZ_OFFICIAL                                   
╚═══════════════════════════════════════════════╝
    """)

# ==============================================
#           🔒 FUNGSI LOGIN 🔒
# ==============================================
def login():
    clear()
    banner()
    print("\n[ 🔐 SYSTEM REQUIRED AUTHENTICATION ]")
    print("-" * 50)
    
    USERNAME = "ILHAMGZ"
    PASSWORD = "201212"
    
    user = input("[?] Username: ")
    pasw = input("[?] Password: ")
    
    print("\n[!] Verifying data... ", end="")
    for i in range(3):
        time.sleep(0.5)
        print(". ", end="")
    
    if user == USERNAME and pasw == PASSWORD:
        print(" ✅ ACCESS GRANTED!")
        print("[!] Welcome back Boss! 😎")
        time.sleep(1)
        return True
    else:
        print(" ❌ ACCESS DENIED!")
        time.sleep(2)
        return False

# ==============================================
#               FUNGSI SCAN WEB
# ==============================================
def scan_web(url):
    print(f"\n[+] Target URL: {url}")
    print("[+] Starting scan engine...")
    print("-" * 50)
    
    for i in range(1, 101):
        time.sleep(0.005)
        print(f"\r[!] Scanning... {i}% ", end="")
    print("\n")

    try:
        response = requests.get(url, timeout=10)
        headers = dict(response.headers)
        content = str(response.text).lower()
        
        print("[✅] CONNECTION STATUS: ONLINE")
        print(f"[ℹ️] Status Code: {response.status_code}")
        
        print("\n[⚠️] DETECTION RESULT:")
        print("-" * 50)
        
        bahaya = 0
        aman = 0
        
        if url.startswith("https"):
            print("[✅] Menggunakan HTTPS")
            aman += 1
        else:
            print("[❌] TIDAK ADA HTTPS!")
            bahaya += 1
            
        malware_signs = ["eval(", "unescape(", "base64", "virus", "malware", "hack", "steal", "login.php"]
        for sign in malware_signs:
            if sign in content:
                print(f"[⚠️] Terdeteksi: {sign}")
                bahaya += 1
                
        if "X-Frame-Options" not in headers:
            print("[❌] Rentan Clickjacking")
            bahaya += 1
        else:
            print("[✅] Proteksi Clickjacking OK")
            aman +=1

        print("\n" + "="*50)
        print("[📊] SCAN SUMMARY:")
        print(f"    ✅ Aman: {aman} | ❌ Bahaya: {bahaya}")
        
        if bahaya >= 3:
            print("\n[💀] VERDICT: SITE BERBAHAYA!")
        elif bahaya == 0:
            print("\n[🛡️] VERDICT: RELATIF AMAN")
        else:
            print("\n[⚠️] VERDICT: WASPADA!")
            
        print("="*50)

    except Exception as e:
        print(f"\n[❌] GAGAL! Error: {str(e)[:50]}")

# ==============================================
#          FUNGSI SCAN PHISHING
# ==============================================
def scan_phishing(url):
    print(f"\n[+] Target Link: {url}")
    print("[+] Analyzing Domain...")
    print("-" * 50)
    
    for i in range(1, 101):
        time.sleep(0.01)
        print(f"\r[!] Checking... {i}% ", end="")
    print("\n")

    bahaya = 0
    pesan = []

    domain = url.replace("http://","").replace("https://","").split('/')[0]
    phish_words = ["login", "signin", "verify", "account", "bank", "dana", "ovo", "gopay", "secure", "official", "free", "gift", "bonus"]
    original_brands = ["facebook", "google", "instagram", "paypal", "bank", "dana", "bca", "mandiri"]
    
    print("[🔍] DOMAIN ANALYSIS:")
    for brand in original_brands:
        if brand in domain and not (".com" in domain or ".id" in domain):
            pesan.append(f"⚠️ Domain mirip {brand.upper()} tapi palsu!")
            bahaya += 2
            
    if re.search(r'[0-9]{5,}', domain) or "-" in domain and len(domain) > 20:
        pesan.append("⚠️ Domain pakai angka aneh!")
        bahaya += 1
        
    for word in phish_words:
        if word in url.lower():
            pesan.append(f"⚠️ Kata kunci: {word}")
            bahaya += 1
            break

    if not url.startswith("https"):
        pesan.append("❌ TIDAK PAKAI HTTPS!")
        bahaya += 3

    print("\n[📝 DETECTION LOG:")
    if pesan:
        for p in pesan:
            print("   "+p)
    else:
        print("   ✅ Aman.")

    print("\n" + "="*50)
    print("[🚨 FINAL VERDICT: ]")
    
    if bahaya >= 4:
        print("""
        ██████╗ ██╗   ██╗███████╗
        ██╔══██╗██║   ██║██╔════╝
        ██████╔╝██║   ██║█████╗  
        ██╔══██╗██║   ██║██╔══╝  
        ██║  ██║╚██████╔╝███████╗
        ╚═╝  ╚═╝ ╚═════╝ ╚══════╝
        """)
        print("💀 LINK INI PHISHING / SCAM!")
    elif bahaya >= 2:
        print("⚠️  WASPADA! Link mencurigakan.")
    else:
        print("✅ Link NORMAL / AMAN.")
        
    print("="*50)

# ==============================================
#       🆕 FUNGSI BARU: SCAN IP & PORT 🆕
# ==============================================
def scan_ip_port():
    clear()
    banner()
    print("""
╔═══════════════════════════════════════════════╗
║       🌐 IP RESOLVER & PORT SCANNER         ║
╚═══════════════════════════════════════════════╝
    """)
    
    domain = input("[?] Masukkan Domain/Website (Contoh: google.com): ")
    
    # Hapus http/https kalau ada
    domain_clean = domain.replace("https://","").replace("http://","").split('/')[0]
    
    print(f"\n[+] Resolving IP for: {domain_clean}")
    print("[!] Please wait...\n")
    
    try:
        # DAPETIN IP ADDRESS
        ip_address = socket.gethostbyname(domain_clean)
        print(f"[🌐] DOMAIN : {domain_clean}")
        print(f"[📍] IP     : {ip_address}")
        print("-" * 40)
        
        # DAFTAR PORT POPULER
        ports = [21, 22, 23, 25, 80, 110, 143, 443, 465, 993, 995, 3306, 8080, 8443]
        service = {
            21:"FTP", 22:"SSH", 23:"TELNET", 25:"SMTP", 
            80:"HTTP", 443:"HTTPS", 3306:"MYSQL", 
            8080:"HTTP-PROXY", 8443:"HTTPS-ALT"
        }
        
        print("\n[📡 SCANNING PORT POPULAR...]")
        print("-" * 40)
        
        for port in ports:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(0.5)
            result = sock.connect_ex((ip_address, port))
            
            serv_name = service.get(port, "UNKNOWN")
            
            if result == 0:
                print(f"[✅] PORT {port} : OPEN | Service: {serv_name}")
            else:
                print(f"[❌] PORT {port} : CLOSED | Service: {serv_name}")
                
            sock.close()
            
        print("\n[✔️] SCANNING SELESAI BOS!")
            
    except Exception as e:
        print(f"[❌] ERROR: Gak bisa resolve domain! {str(e)}")
        
    input("\nPress Enter untuk kembali...")

# ==============================================
#               MENU TQTO
# ==============================================
def show_tqto():
    clear()
    banner()
    print("""
╔═══════════════════════════════════════════════╗
║           💀 SPECIAL THANKS TO 💀             ║
╚═══════════════════════════════════════════════╝
""")
    print("    🎖️  DEVELOPER : ILHAMGZ_OFFICIAL")
    print("")
    print("    🤝 TEAM / SQUAD :")
    print("    -----------------")
    print("    ✅ WHO4M1")
    print("    ✅ ALZZ")
    print("    ✅ D4IM")
    print("    ✅ DAYATZ")
    print("    ✅ LILIF")
    print("")
    print("    Thanks for supporting this project! 😎🤝")
    print("")
    input("    Tekan Enter untuk kembali...")

# ==============================================
#                MENU UTAMA
# ==============================================
def main():
    if not login():
        print("\n[!] Exit...")
        sys.exit()
        
    while True:
        clear()
        banner()
        
        print("[ 📂 MENU UTAMA ]")
        print("-" * 50)
        print("[1] 🚀 SCAN WEBSITE / VIRUS")
        print("[2] ℹ️  CARA PAKAI & INFO")
        print("[3] 💀 TQTO (THANKS TO)")
        print("[4] 🎣 SCAN PHISHING LINK")
        print("[5] 🌐 SCAN IP & PORT")  # <<< BARU
        print("[0] 🚪 KELUAR / EXIT")
        print("-" * 50)
        
        pil = input("\n[?] PILIH MENU: ")
        
        if pil == "1":
            print("\n[!] Contoh: https://google.com")
            target = input("[?] Masukkan URL: ")
            if target.startswith('http'):
                scan_web(target)
            else:
                print("\n[❌] Wajib pake http/https!")
            input("\n[!] Enter untuk kembali...")
            
        elif pil == "2":
            clear()
            banner()
            print("[ 📖 INFO CARA PAKAI ]")
            print("-" * 50)
            print("MENU 1: Scan virus & kerentanan web")
            print("MENU 4: Scan link penipuan / Phising")
            print("MENU 5: Cek IP Address & Buka Port")
            print("\n⚠️ GUNAIN BUAT EDUKASI DOANG!")
            input("\nPress Enter kembali...")
            
        elif pil == "3":
            show_tqto()
            
        elif pil == "4":
            print("\n[🎣] MODE SCAN PHISHING")
            target = input("[?] URL: ")
            if target.startswith('http'):
                scan_phishing(target)
            else:
                print("\n[❌] Wajib http/https Bos!")
            input("\n[!] Enter untuk kembali...")
            
        elif pil == "5":
            scan_ip_port() # Panggil fungsi baru
            
        elif pil == "0":
            print("\n[!] Thanks for using ILHAMGZ_SCANNER!")
            print("[!] See you next mission! 😎👋")
            time.sleep(1)
            break
            
        else:
            print("[!] Pilihan salah Bos! Coba lagi...")
            time.sleep(1)

if __name__ == "__main__":
    main()
