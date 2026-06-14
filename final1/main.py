from tkinter import *
from voice_input import listen
from billing import get_price

number_words = {
    "one":1,
    "two":2,
    "three":3,
    "four":4,
    "five":5
}

def generate_bill():

    speech = listen()

    words = speech.split()

    result_box.delete("1.0", END)

    grand_total = 0

    i = 0

    while i < len(words):

        qty = 1

        if words[i] in number_words:

            qty = number_words[words[i]]

            item = words[i+1]

            i += 2

        else:

            item = words[i]

            i += 1

        price = get_price(item)

        if price:

            total = qty * price

            grand_total += total

            result_box.insert(
                END,
                f"{item} x {qty} = Rs {total}\n"
            )

    result_box.insert(
        END,
        "\n-----------------\n"
    )

    result_box.insert(
        END,
        f"TOTAL = Rs {grand_total}"
    )

root = Tk()

root.title("Voice Billing")

root.geometry("500x400")

Label(
    root,
    text="VOICE BASED BILLING SYSTEM",
    font=("Arial",16,"bold")
).pack(pady=10)

Button(
    root,
    text="🎤 Speak",
    command=generate_bill,
    font=("Arial",12)
).pack(pady=10)

result_box = Text(
    root,
    width=50,
    height=15
)

result_box.pack()

root.mainloop()