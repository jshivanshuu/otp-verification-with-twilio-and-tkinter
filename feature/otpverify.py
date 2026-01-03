def verify_otp():
    user_otp = otp_entry.get()
    if user_otp == otp:
        messagebox.showinfo("Success", "OTP Verified Successfully!")
        root.destroy()
    else:
        messagebox.showerror("Error", "Invalid OTP. Please try again.")