from tkinter import *

window = Tk()
window.title('BMI CALCULATOR')
window.minsize(250, 250)
window.config(padx=10, pady=10)

# Weight input
label_1 = Label(window, text="Enter your weight (kg):")
label_1.pack()
weight_entry = Entry(width=20)
weight_entry.pack()

# Height input
label_2 = Label(window, text="Enter your height (cm):")
label_2.pack()
height_entry = Entry(width=20)
height_entry.pack()

# Result label
result_label = Label(window, text="", fg="blue")
result_label.pack(pady=10)

# Calculate function
def calculate_button():
    weight_text = weight_entry.get().strip()
    height_text = height_entry.get().strip()

    if weight_text == "" or height_text == "":
        result_label.config(text="Please fill in both fields!", fg="red")
        return

    try:
        weight = float(weight_entry.get())
        height_cm = float(height_entry.get())
        height_m = height_cm / 100

        bmi = weight / (height_m ** 2)

        if bmi <= 18.4:
            result = f"Your BMI is {bmi:.2f}. You are underweight."
        elif 18.5 <= bmi <= 24.9:
            result = f"Your BMI is {bmi:.2f}. You are normal weight."
        elif 25.0 <= bmi <= 39.9:
            result = f"Your BMI is {bmi:.2f}. You are overweight."
        else:  # bmi >= 40
            result = f"Your BMI is {bmi:.2f}. You are obese."

        result_label.config(text=result)

    except ValueError:
        result_label.config(text="Please enter valid numbers!")

# Button
calculate_btn = Button(text="Calculate BMI", command=calculate_button)
calculate_btn.pack()

window.mainloop()
