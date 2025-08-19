import bcrypt
import json

class BruteForceSimulator:
    def __init__(self, file="data/users.json"):
        self.file = file

    def load_users(self):
        with open(self.file, "r") as f:
            return json.load(f)
        

    def simulate_attack(self, target_username, wordlist):
        users = self.load_users()

        if target_username not in users:
            return f"User '{target_username}' not found!"

        stored_hash = users[target_username].encode("utf-8")  
        attempts=0

        for password in wordlist:
            attempts += 1
           
            if bcrypt.checkpw(password.encode("utf-8"), stored_hash):
                return f"Password for {target_username} cracked in {attempts} attempts → {password}"

        return f"Password not found in wordlist after {attempts} attempts."
    