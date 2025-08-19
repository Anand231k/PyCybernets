import tkinter as tk
from tkinter import simpledialog, messagebox
from modules.auth import AuthSystem
from modules.Network_scan import NetworkScanner
from modules.Password_Checker import PasswordChecker
from modules.Subdomain_Finder import SubdomainFinder
from modules.Bruteforce import BruteForceSimulator
from modules.Encryption_Decrypt import EncryptionTool  # Here all the modules and import


is_logged_in= False

auth = AuthSystem()    
scanner = NetworkScanner()
passcheck= PasswordChecker()
enumerator = SubdomainFinder()     # Here are Objects
bruteforce = BruteForceSimulator()
encryption_tool = EncryptionTool()

def login_window():             # this for login 
    global is_logged_in
    username = simpledialog.askstring("Login", "Enter username:")
    password = simpledialog.askstring("Login", "Enter password:", show="*")
    result = auth.login(username, password)   
    messagebox.showinfo("Login", result)
    if result == "Login successful":
        is_logged_in=True


def register_window():    # this for register
    username = simpledialog.askstring("Register", "Choose username:")
    password = simpledialog.askstring("Register", "Choose password:", show="*")
    result = auth.register(username, password)   
    messagebox.showinfo("Register", result)

def scanner_window():                  # This is Network Sacnner
    if not is_logged_in:
        messagebox.showwarning("Access Denied", "Suprathan Login Kijia :)")
        return
    host = simpledialog.askstring("Network Scanner", "Enter Host : ")
    if host:
        open_ports= scanner.scan_ports(host)
    if open_ports: 
        messagebox.showinfo("Scan Result", f"There is no OPen ports on this {host}")

def password_Check_Window():     # Password Checker
    if not is_logged_in:
        messagebox.showwarning("Access Denied", "Login kar le Ladle Bodmasi Nahi :)")
        return
    password=simpledialog.askstring("Password Checker", "Bhidu Apna Password Dall ke Ckeck kar to ek bar: ", show="*")
    if password:
        strength = passcheck.check_strength(password)
        breach= passcheck.check_pwned(password)
        messagebox.showinfo("Password Check", f"{strength}\n \n Breach Check: {breach} ")

def subdomain_window():           # Subdomain Finder
    if not  is_logged_in:
        messagebox.showwarning("Acces Denied", "Kya Bhidu Fir Bina Login Ke AA Gya, Jake Login KAr")
        return
    domain= simpledialog.askstring("SubdomainFinder", "Chal Bhai Domain(Website Dal) Example dekh (Asdacademy.com) : ")
    if domain:
        results = enumerator.enumarates(domain)
        if results:
            messagebox.showinfo("Subdomains Found", "\n".join(results))
        else:
            messagebox.showinfo("Subdomain ", "No Subdomain Found")

def brute_force_window():        # BruteForce
    if not  is_logged_in:
        messagebox.showwarning("Acces Denied", "Kya Laddle Fir Bina Login Ke AA Gya, Sharam Nhi Atti")
        return
    username = simpledialog.askstring("Brute Force", "Enter target username:")
    wordlist = ["Anand", "Asdacademy"]  

    simulator = BruteForceSimulator()
    result = simulator.simulate_attack(username, wordlist)
    messagebox.showinfo("Brute Force Simulator", result)

def encryption_window():      # And Here Encryption and Decryption
    if not  is_logged_in:
        messagebox.showwarning("Acces Denied", "Nikal Ja Bina Login Ka Admi")
        return
    message = simpledialog.askstring("Encrypt", "Enter text to encrypt:")
    if message:
        encrypted = encryption_tool.encrypt_message(message)
        messagebox.showinfo("Encrypted Text", encrypted)

        decrypted = encryption_tool.decrypt_message(encrypted)
        messagebox.showinfo("Decrypted Back", decrypted)



root = tk.Tk()
root.title("PyCyberSuite")
root.geometry("400x300")

tk.Label(root, text="Welcome to PyCyberSuite", font=("Arial", 14)).pack(pady=20)
tk.Button(root, text="Login", command=login_window).pack(pady=10)
tk.Button(root, text="Register", command=register_window).pack(pady=10)
tk.Button(root, text="Nework Scanner", command=scanner_window).pack(pady=10)
tk.Button(root, text="Password Checker", command=password_Check_Window).pack(pady=10)
tk.Button(root, text="SubdomainFinder", command=subdomain_window).pack(pady=10)
tk.Button(root, text="Brute Force Attack", command=brute_force_window).pack(pady=10)
tk.Button(root, text="Encryption/Decryption", command=encryption_window).pack(pady=10)
root.mainloop()





#Now Here i add some Login Rules means if you want to use my code you should login first let me show you

# in Brute force i used my own json file here anand is  from my json they check the hash also here