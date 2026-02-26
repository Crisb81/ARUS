from cryptography.fernet import Fernet
import os, shutil, sys

MASTER_PSW = "fabioeunpiccionevolante"

if not os.path.exists("key.lama"):
    key = Fernet.generate_key()
    with open("key.lama", "wb") as f: f.write(key)
else:
    with open("key.lama", "rb") as f: key = f.read()
fnt = Fernet(key)

def core():
    if input("PASSWORD: ") != MASTER_PSW:
        print("NEGATO."); sys.exit()
    scelta = input("1.SALVA\n2.LEGGI\n> ")
    if scelta == "1":
        with open("vault.lama", "ab") as f:
            f.write(fnt.encrypt(input("Testo: ").encode()) + b"\n")
    elif scelta == "2":
        if os.path.exists("vault.lama"):
            with open("vault.lama", "rb") as f:
                for riga in f: print(f"-> {fnt.decrypt(riga.strip()).decode()}")
        else: print("VUOTO.")

if __name__ == "__main__":
    try: core()
    finally:
        if os.path.exists("__pycache__"): shutil.rmtree("__pycache__")






