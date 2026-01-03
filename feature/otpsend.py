def send_otp():
    phone_number = phone_entry.get()
    
    if phone_number:
        message = client.messages.create(
            body=f'Your OTP is: {otp}',
            from_=twilio_phone_number,
            to=phone_number
        )
        messagebox.showinfo("OTP Sent", "OTP has been sent to your phone.")
    else:
        messagebox.showerror("Error", "Please enter a phone number.")