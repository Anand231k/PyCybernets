import bcrypt
import json
import os

class AuthSystem:
    def __init__(self, file="data/users.json"):  
        self.file = file
        
        if not os.path.exists(self.file):
            with open(self.file, "w") as f:
                json.dump({}, f)

    def _load_users(self):
        """Safely load users.json, return empty dict if file is empty/corrupted."""
        try:
            with open(self.file, "r") as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return {}

    def _save_users(self, users):
        with open(self.file, "w") as f:
            json.dump(users, f)

    def register(self, username, password):
        users = self._load_users()
        

        hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()
        users[username] = hashed

        self._save_users(users)
        return "Registration successful"

    def login(self, username, password):
        users = self._load_users()
        

        if username not in users:
            return "User not found"

        stored_hash = users[username].encode()
        if bcrypt.checkpw(password.encode(), stored_hash):
            return "Login successful"
        else:
            return "Wrong password"
        



   