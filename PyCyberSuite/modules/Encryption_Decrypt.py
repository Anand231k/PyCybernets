from cryptography.fernet import Fernet

class EncryptionTool:
    def __init__(self, key_file="data/secret.key"):
        self.key_file = key_file
        self.key = self.load_key()

    def generate_key(self):
        key = Fernet.generate_key()
        with open(self.key_file, "wb") as f:
            f.write(key)
        return key

    def load_key(self):
        try:
            with open(self.key_file, "rb") as f:
             return f.read()
        except FileNotFoundError:
            return self.generate_key()

    def encrypt_message(self, message):
        f = Fernet(self.key)
        return f.encrypt(message.encode()).decode()

    def decrypt_message(self, encrypted_message):
        f = Fernet(self.key)
        try:
            return f.decrypt(encrypted_message.encode()).decode()
        except:
            return "Invalid or Corrupted Data"