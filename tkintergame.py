import tkinter
from tkinter import messagebox
import random

window = tkinter.Tk()
window.title("Guess the Number")
window.minsize(width= 400, height= 275)
window.config()

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100]
number = random.choice(numbers)

tries = 10

def try_number():
    global tries
    try:
        answer = int(input.get())
        if tries > 1:
            if answer == number:
                answer_label.config(text = "You're right")
                tries_label.config(text="YOU WIN!!!", fg="green")
                button.config(state="disabled")
            elif answer > number:
                answer_label.config(text = "Too high!")
                tries -= 1
                tries_label.config(text=f"Remaining Tries: {tries}")
            elif answer < number:
                answer_label.config(text = "Too low!")
                tries -= 1
                tries_label.config(text=f"Remaining Tries: {tries}")
        else:
            answer_label.config(text = f"The mystery number was: {number}")
            tries_label.config(text="GAME OVER!!!", fg="red")
            button.config(state="disabled")
    except ValueError:
        answer_label.config(text="Your guess must be a number!")
        

input = tkinter.Entry(width=40)
input.focus()
input.insert(index=0, string=0)
input.grid(column=1, row=2)

game_label = tkinter.Label(text="Number guessing", font=("Calibri", 20))
game_label.grid(column=1, row=0)

game_label_two = tkinter.Label(text="I think of a number from 1 to 100", font=("Calibri", 15))
game_label_two.grid(column=1, row=1)

number_label = tkinter.Label(text="Your Guess:", font=("Calibri", 12))
number_label.grid(column=0, row=2)

answer_label = tkinter.Label(text= "-", font=("Calibri", 20))
answer_label.grid(column=1, row=4)

tries_label = tkinter.Label(text=f"Remaining Tries: {tries}", font=("Calibri", 15))
tries_label.grid(column=1, row=5)

button = tkinter.Button(text="Guess", command= try_number)
button.grid(column=1, row=3)

window.withdraw()

def difficulty():
    level = messagebox.askquestion(title="difficulty", message="Do you want a harder mode?")
    window.deiconify()
    if level == "yes":
        input.focus()
        return 5 
    else:
        input.focus()
        return 10
tries = difficulty()
tries_label.config(text=f"Remaining Tries: {tries}")

input.focus()
    
window.mainloop()
