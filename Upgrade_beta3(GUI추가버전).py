import random
import tkinter as tk
from tkinter import ttk

def generate_password():
    ch_letters = int(char_entry.get())
    nu_numbers = int(num_entry.get())
    sp_specials = int(special_entry.get())

    use_uppercase = uppercase_var.get()
    use_numbers = numbers_var.get()
    use_specials = specials_var.get()

    letter = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
    number = '0123456789'
    special = '!@#$%^&*()_+'

    password_list = []

    for char in range(ch_letters):
        password_list.append(random.choice(letter + (letter.upper() if use_uppercase else '')))

    for num in range(nu_numbers):
        password_list.append(random.choice(number) if use_numbers else '')

    for spe in range(sp_specials):
        password_list.append(random.choice(special) if use_specials else '')

    random.shuffle(password_list)
    password = "".join(password_list)
    
    result_label.config(text=f"생성된 비밀번호: {password}")

# GUI 생성
root = tk.Tk()
root.title("비밀번호 생성기")

# 라벨 및 입력 위젯 추가
char_label = tk.Label(root, text="문자 개수:")
char_label.grid(row=0, column=0, padx=10, pady=10)
char_entry = ttk.Entry(root)
char_entry.grid(row=0, column=1, padx=10, pady=10)

num_label = tk.Label(root, text="숫자 개수:")
num_label.grid(row=1, column=0, padx=10, pady=10)
num_entry = ttk.Entry(root)
num_entry.grid(row=1, column=1, padx=10, pady=10)

special_label = tk.Label(root, text="기호 개수:")
special_label.grid(row=2, column=0, padx=10, pady=10)
special_entry = ttk.Entry(root)
special_entry.grid(row=2, column=1, padx=10, pady=10)

uppercase_var = tk.BooleanVar()
uppercase_check = ttk.Checkbutton(root, text="대문자 포함", variable=uppercase_var)
uppercase_check.grid(row=3, column=0, columnspan=2, padx=10, pady=10, sticky="w")

numbers_var = tk.BooleanVar()
numbers_check = ttk.Checkbutton(root, text="숫자 포함", variable=numbers_var)
numbers_check.grid(row=4, column=0, columnspan=2, padx=10, pady=10, sticky="w")

specials_var = tk.BooleanVar()
specials_check = ttk.Checkbutton(root, text="특수문자 포함", variable=specials_var)
specials_check.grid(row=5, column=0, columnspan=2, padx=10, pady=10, sticky="w")

generate_button = ttk.Button(root, text="비밀번호 생성", command=generate_password)
generate_button.grid(row=6, column=0, columnspan=2, pady=10)

result_label = ttk.Label(root, text="")
result_label.grid(row=7, column=0, columnspan=2, pady=10)

# GUI 시작
root.mainloop()
