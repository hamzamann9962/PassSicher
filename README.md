PassSicher: Secured Password Manager
## Table of Contents
- [Introduction](#introduction)
- [Features](#features)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [How to Run](#how-to-run)
- [Application Usage](#application-usage)
- [File Structure](#file-structure)
- [Security Mechanisms](#security-mechanisms)
- [Customization](#customization)
- [Contributing](#contributing)
- [License](#license)


##Introduction

The Secured Password Manager is a desktop application built using PyQt6 and Cryptography libraries. It provides a secure way to store, encrypt, and manage your passwords. The tool allows users to add, view, and delete passwords while keeping them encrypted using a master password.

This project helps ensure that sensitive data like passwords are securely managed and protected with encryption. It is cross-platform, working on Windows, macOS, and Linux systems.


##Features

Secure Storage: Passwords are encrypted using a key derived from the user's master password.

Password Generation: Generate strong random passwords for new accounts.

Master Password Protection: The application is protected by a master password, which is hashed and stored securely.

Password Encryption: Passwords are stored in an encrypted file using the Fernet encryption scheme.

User-Friendly GUI: The interface is simple, intuitive, and styled with a modern dark theme.

Cross-Platform: It runs on any platform supported by Python, including Windows, Linux, and macOS.


##Prerequisites

To run the Secured Password Manager, you need to have the following installed on your system:

Python 3.7+

pip (Python's package manager)

PyQt6 for the GUI

Cryptography for encryption

OpenCV for QR code scanning (if you use TOTP for 2FA)

pyotp for One-Time Password generation (TOTP)

pyzbar for QR code scanning functionality

pyperclip for clipboard access


##Installation

Follow these steps to get the Secured Password Manager up and running on your machine.

Step 1: Clone or Download the Repository

You can clone the repository using Git or download it directly.

Using Git (Recommended)
git clone https://github.com/your-username/PassSicher.git
cd PassSicher

Downloading as ZIP

Go to the GitHub page and download the repository as a ZIP file.

Extract the ZIP file to a folder on your computer.

Step 2: Set Up a Virtual Environment

Open the command line (CMD/Terminal) and navigate to your project folder:

cd path/to/PassSicher


Create a virtual environment:

python -m venv venv


Activate the virtual environment:

Windows:

.\venv\Scripts\activate


macOS/Linux:

source venv/bin/activate

Step 3: Install Required Python Packages

With the virtual environment activated, install all required dependencies from the requirements.txt file:

pip install -r requirements.txt

requirements.txt includes:
PyQt6==6.10.0
cryptography==46.0.3
pyotp==2.9.0
pyzbar==0.1.9
pyperclip==1.11.0
opencv-python-headless==4.6.0.66


If you encounter any issues with missing libraries, you can install them individually using:

pip install <library-name>

Step 4: Configuration Files

The application will automatically create a config.json file and an encrypted data file (data.enc) the first time you run it. These files store the master password hash, salt, and encrypted password data.

Step 5: Update Your requirements.txt

Ensure your requirements.txt file contains all the dependencies necessary for the project:

PyQt6==6.10.0
cryptography==46.0.3
pyotp==2.9.0
pyzbar==0.1.9
pyperclip==1.11.0
opencv-python-headless==4.6.0.66

How to Run

Running the Application:
After installing the dependencies, you can run the application by executing the following command:

python main.py


Setting Up Master Password:

On the first run, you will be prompted to enter a master password. This password will be hashed and securely stored in the configuration file. Make sure to remember this password as it will be required for all future access.

The master password is used to encrypt and decrypt the stored password data.

Login:

Upon starting the application, you'll be prompted to input your master password to unlock and decrypt your stored passwords.

Adding/Viewing Passwords:

You can add, view, and delete passwords by navigating through the tabs in the application.

Application Usage
Main Features:

Add Password:

Navigate to the "Add Password" tab.

Enter the website, username, and password (or generate a new password using the "Generate Password" button).

Click "Add Password" to store it securely.

View Passwords:

Navigate to the "View Passwords" tab.

Select an entry from the list and click "View Password" to see the stored password details.

Delete Password:

In the "View Passwords" tab, select a password entry and click "Delete Password" to remove it from the list.

GUI Elements:

QTabWidget: The application uses a tab-based interface, allowing users to switch between adding passwords and viewing stored passwords.

QTreeWidget: Password entries are displayed in a tree structure, with each entry showing the website and username.

ModernStyle: The custom dark-themed style is applied to the entire application for a consistent and sleek look.

##File Structure

The main files of the project include:

main.py: The primary Python script containing the application logic and GUI.

config.json: A configuration file where the master password hash and salt are stored.

passwords.enc: A file that stores the encrypted passwords.

requirements.txt: Contains the list of required Python packages.

##Security Mechanisms

Master Password: The master password is hashed using SHA-256 and stored in a configuration file. The hash is used to verify the password on future logins.

Encryption Key Derivation: The encryption key is derived from the master password using PBKDF2 (Password-Based Key Derivation Function) with SHA-256, a secure cryptographic algorithm. A unique salt is used to prevent dictionary attacks.

Fernet Encryption: Passwords are encrypted and decrypted using the Fernet symmetric encryption from the cryptography library.

Encrypted File: Passwords are stored in the passwords.enc file, which is encrypted using the Fernet encryption algorithm.

Customization

Styling: The look and feel of the application can be customized by modifying the ModernStyle.set_style() method. You can adjust the colors, borders, and styles of various widgets.

Password Generation: The password generation logic uses Python’s secrets.token_urlsafe() method, which can be customized for different password lengths or character sets.



##License

This project is licensed under the MIT License - see the LICENSE
 file for details.

##Conclusion

With these steps, you should be able to install, run, and use the Secured Password Manager without any errors. The guide also includes all the necessary details to help new users get started with the project from scratch.