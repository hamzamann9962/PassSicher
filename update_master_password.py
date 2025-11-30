import hashlib
import os
import base64
import json
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes  
from cryptography.fernet import Fernet

class SecuredPasswordManager:
    def __init__(self):
        self.master_password_hash = None
        self.encryption_key = None
        self.salt = None
        self.config_file = "config.json"
        self.data_file = "data.enc"
        self.passwords = []  
        self.totp_accounts = []  

    def derive_key(self, master_password, salt=None):
        """Derives a key from the master password using PBKDF2 and a salt."""
        use_salt = salt if salt else self.salt
        if use_salt is None:
            print("Error: Salt is missing for key derivation.")
            return None
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,
            salt=use_salt,
            iterations=100000,
            backend=None  
        )
        return base64.urlsafe_b64encode(kdf.derive(master_password.encode()))

    def update_master_password(self, new_password):
        """Update the master password without knowing the old one."""
        # Generate a new salt and hash the new password
        new_salt = os.urandom(16)
        new_hash = hashlib.sha256(new_password.encode()).hexdigest()

        # Derive the new encryption key from the new password
        new_key = self.derive_key(new_password, salt=new_salt)
        if not new_key:
            raise Exception("Failed to derive new encryption key.")

        # Set the new values
        self.encryption_key = new_key
        self.salt = new_salt
        self.master_password_hash = new_hash  # Update the stored hash

        # Save the new config (hash and salt)
        self.save_config()

        # Re-encrypt the data (passwords and totp accounts)
        self.encrypt_data()

    def encrypt_data(self):
        """Encrypt the current data using the new encryption key"""
        if not self.encryption_key:
            raise Exception("Cannot encrypt data without encryption key.")
            
        data_to_encrypt = {
            "passwords": self.passwords,
            "totp_accounts": self.totp_accounts
        }

        f = Fernet(self.encryption_key)
        encrypted_data = f.encrypt(json.dumps(data_to_encrypt).encode())
        
        # Write to the standard data file
        try:
            with open(self.data_file, "wb") as file:
                file.write(encrypted_data)
        except Exception as e:
            raise IOError(f"Failed to write encrypted data to {self.data_file}: {e}")

    def save_config(self):
        """Save new hash and salt in the config file"""
        config = {
            "master_password_hash": self.master_password_hash,
            "salt": base64.b64encode(self.salt).decode()
        }
        with open(self.config_file, "w") as file:
            json.dump(config, file)

# Example: Update the password
new_password = "medo"  # Enter the new master password here

# Initialize the password manager and update the password
password_manager = SecuredPasswordManager()
password_manager.update_master_password(new_password)

print("Master password updated successfully!")
