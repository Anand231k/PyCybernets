import re
import hashlib
import requests

class PasswordChecker:
    def check_strength(self, password):
        strength = 0
        remarks = ""

        # Check length
        if len(password) >= 8:
            strength += 1
        else:
            remarks += "Password too short. "

        # Check for uppercase
        if re.search(r"[A-Z]", password):
            strength += 1
        else:
            remarks += "Add at least one uppercase letter. "

        # for lowercase
        if re.search(r"[a-z]", password):
            strength += 1
        else:
            remarks += "Add at least one lowercase letter. "

        #  for numbers
        if re.search(r"[0-9]", password):
            strength += 1
        else:
            remarks += "Add at least one number. "

        # Check for special characters
        if re.search(r"[@$!%*?&]", password):
            strength += 1
        else:
            remarks += "Add at least one special character (@$!%*?&). "

        # Finally For Check password strenth
        if strength == 5:
            remarks = "Strong Password "
        elif 3 <= strength < 5:
            remarks = "Medium Password  - " + remarks
        else:
            remarks = "Weak Password  - " + remarks

        return remarks

    def check_pwned(self, password):
        """
        Check if password appears in HaveIBeenPwned leaked database
        """
        # Convert to SHA1 hash
        sha1_password = hashlib.sha1(password.encode("utf-8")).hexdigest().upper()
        prefix = sha1_password[:5]
        suffix = sha1_password[5:]

        # Url for Api Call
        url = f"https://api.pwnedpasswords.com/range/{prefix}"
        response = requests.get(url)

        if response.status_code != 200:
            return "Error connecting to HIBP API"

        
        hashes = (line.split(":") for line in response.text.splitlines())
        for h, count in hashes:
            if h == suffix:
                return f" This password has been seen {count} times in data breaches!"
        return " This password has not been found in leaks."