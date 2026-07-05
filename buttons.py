# https://onecompiler.com/tkinter#draft-6tpt

import tkinter as tk

def check_row_score_entry(button_name):
    print(f"Button clicked: {button_name}")

root = tk.Tk()
root.title("Kniffel Buttons")

button_names_store = {}

for i in range(1, 14):
    for j in range(1, 5):
        button_name = f'button_kniffel_{i}_{j}'

        btn = tk.Button(
            root,
            bg="orange",
            height=1,
            width=12,
            command=lambda b_name=button_name: check_row_score_entry(b_name)
        )

        button_names_store[button_name] = btn

        btn.grid(row=i, column=j)

button_names_store['button_kniffel_1_1'].config(text="Click me")

root.mainloop()
