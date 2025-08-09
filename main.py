from tkinter import *
import pandas as pd
import random
import timer

BACKGROUND_COLOR = "#B1DDC6"
to_learn = {}
current_card = {}

try:
    data = pd.read_csv("./data/words_to_learn.csv")
except FileNotFoundError:
    original_data = pd.read_csv("./data/french_words.csv")
    to_learn = original_data.to_dict(orient="records")
else:
    to_learn = data.to_dict(orient="records")


def next_card():
    global current_card, flip_timer
    window.after_cancel(flip_timer)
    current_card = random.choice(to_learn)
    canvas_green.itemconfig(card_title, text="French", fill="black")
    canvas_green.itemconfig(card_text, text=current_card["French"], fill="black")
    canvas_green.itemconfig(card_background, image=image_front)
    flip_timer = window.after(3000, func=flip_card)


def flip_card():
    canvas_green.itemconfig(card_title, text="English", fill="white")
    canvas_green.itemconfig(card_text, text=current_card["English"], fill="white")
    canvas_green.itemconfig(card_background, image=image_back)

def is_known():
    to_learn.remove(current_card)
    dt = pd.DataFrame(to_learn)
    dt.to_csv("./data/words_to_learn.csv", index=False)
    next_card()


window = Tk()
window.title("Flashy")
window.config(padx=50, pady=50, bg=BACKGROUND_COLOR)

flip_timer = window.after(3000, func=flip_card)



canvas_green = Canvas(width=800, height=526, highlightthickness=0, bg=BACKGROUND_COLOR)
image_front = PhotoImage(file="./images/card_front.png")
image_back = PhotoImage(file="./images/card_back.png")
card_background = canvas_green.create_image(400, 263, image=image_front)



# canvas_green.config(highlightthickness=0)
card_title = canvas_green.create_text(400, 150, text="", fill="black", font=("Ariel", 40, "italic"))
card_text = canvas_green.create_text(400, 263, text="", fill="black", font=("Ariel", 60, "bold"))
canvas_green.grid(column=0, row=0, columnspan=2)

# canvas_white = Canvas(width=800, height=526, highlightthickness=0, bg=BACKGROUND_COLOR)
#
# canvas_white.create_image(400, 263, image=image_back)
# # canvas_green.config(highlightthickness=0)
# card_title = canvas_white.create_text(400, 150, text="", fill="white", font=("Ariel", 40, "italic"))
# card_text = canvas_white.create_text(400, 263, text="", fill="white", font=("Ariel", 60, "bold"))
# canvas_white.grid(column=0, row=0, columnspan=2)

# canvas_wrong = Canvas(width=100, height=100, highlightthickness=0, bg=BACKGROUND_COLOR)
image_wrong = PhotoImage(file="./images/wrong.png")
wrong_button = Button(image=image_wrong,highlightthickness=0, command=next_card)
# canvas_wrong.create_image(50, 50, image=image_wrong)
wrong_button.grid(column=0, row=1)

# canvas_right = Canvas(width=100, height=100, highlightthickness=0, bg=BACKGROUND_COLOR)
image_right = PhotoImage(file="./images/right.png")
right_button = Button(image=image_right, highlightthickness=0, command=is_known)
# canvas_wrong.create_image(50, 50, image=image_wrong)
right_button.grid(column=1, row=1)

next_card()



window.mainloop()