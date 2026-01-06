import tkinter as tk
from twilio.rest import Client
from tkinter import messagebox
import random
from feature.otpsend import send_otp
from feature.otpverify import verify_otp
from cred import account_sid, auth_token, twilio_phone_number
# Generate random OTP
otp = str(random.randint(1000, 9999))

# Initialize Twilio client
client = Client(account_sid, auth_token)





# GUI setup
root = tk.Tk()
root.title("OTP Verification")

# Label and Entry for phone number
phone_label = tk.Label(root, text="Enter Phone Number:")
phone_label.pack(pady=10)

phone_entry = tk.Entry(root)
phone_entry.pack(pady=10)

# Button to send OTP
send_otp_button = tk.Button(root, text="Send OTP", command=send_otp)
send_otp_button.pack(pady=10)
otp_label = tk.Label(root, text="Enter OTP:")
otp_label.pack(pady=10)

otp_entry = tk.Entry(root, show="*")
otp_entry.pack(pady=10)
verify_otp_button = tk.Button(root, text="Verify OTP", command=verify_otp )
verify_otp_button.pack(pady=10)
root.mainloop()
