import tkinter as tk
from tkinter import messagebox
import random

root = tk.Tk()
root.geometry("950x600")
root.title("Cricketer Guessing Game")
root.configure(bg="#1e1e2f")

ind_players = ["sachin tendulkar", "virat kohli", "ms dhoni", "rohit sharma", "kl rahul", "hardik pandya"]
eng_players = ["joe root", "harry brook", "ben stokes", "jos buttler", "james anderson", "jonny bairstow"]
wi_players = ["chris gayle", "shimron hetmyer", "kieron pollard", "jason holder", "andre russell"]
aus_players = ["steve smith", "david warner", "pat cummins", "mitchell starc", "glenn maxwell"]
pak_players = ["babar azam", "shaheen afridi", "mohammad rizwan", "fakhar zaman", "shadab khan"]
sa_players = ["ab de villiers", "faf du plessis", "quinton de kock", "kagiso rabada", "david miller"]
nz_players = ["kane williamson", "trent boult", "tim southee", "devon conway", "glenn phillips"]

t_p = ind_players + eng_players + wi_players + aus_players + pak_players + sa_players + nz_players
computer_choice = random.choice(t_p)


def show_players(title, players):
    roota = tk.Toplevel(root)
    roota.geometry("500x400")
    roota.title(title)
    roota.configure(bg="#2b2b3c")
    tk.Label(roota, text=title, font=("Calibri", 16, "bold"), bg="#2b2b3c", fg="white").pack(pady=10)
    frame = tk.Frame(roota, bg="#2b2b3c")
    frame.pack()
    for pi in players:
        tk.Label(frame, text=pi.title(), font=("Calibri", 12), bg="#2b2b3c", fg="lightblue").pack(pady=3)

def ind_pl():
    show_players("Indian Players", ind_players)

def eng_pl():
    show_players("England Players", eng_players)

def wi_pl():
    show_players("West Indies Players", wi_players)

def aus_pl():
    show_players("Australia Players", aus_players)

def pak_pl():
    show_players("Pakistan Players", pak_players)

def sa_pl():
    show_players("South Africa Players", sa_players)

def nz_pl():
    show_players("New Zealand Players", nz_players)

def get_u_p():
    user_player = u_p.get().lower()
    if not user_player:
        messagebox.showwarning("Input Error", "Please enter a player name.")
    else:
        if computer_choice == user_player:
            messagebox.showinfo("Congratulations", "You guessed it correctly!")
        else:
            if computer_choice in ind_players:
                if user_player in ind_players:
                    messagebox.showwarning("Wrong Player", "Correct country. Try another Indian player.")
                else:
                    messagebox.showwarning("Wrong Country", "The player is from India.")
            elif computer_choice in eng_players:
                if user_player in eng_players:
                    messagebox.showwarning("Wrong Player", "Correct country. Try another England player.")
                else:
                    messagebox.showwarning("Wrong Country", "The player is from England.")
            elif computer_choice in wi_players:
                if user_player in wi_players:
                    messagebox.showwarning("Wrong Player", "Correct country. Try another West Indies player.")
                else:
                    messagebox.showwarning("Wrong Country", "The player is from West Indies.")
            elif computer_choice in aus_players:
                if user_player in aus_players:
                    messagebox.showwarning("Wrong Player", "Correct country. Try another Australia player.")
                else:
                    messagebox.showwarning("Wrong Country", "The player is from Australia.")
            elif computer_choice in pak_players:
                if user_player in pak_players:
                    messagebox.showwarning("Wrong Player", "Correct country. Try another Pakistan player.")
                else:
                    messagebox.showwarning("Wrong Country", "The player is from Pakistan.")
            elif computer_choice in sa_players:
                if user_player in sa_players:
                    messagebox.showwarning("Wrong Player", "Correct country. Try another South Africa player.")
                else:
                    messagebox.showwarning("Wrong Country", "The player is from South Africa.")
            elif computer_choice in nz_players:
                if user_player in nz_players:
                    messagebox.showwarning("Wrong Player", "Correct country. Try another New Zealand player.")
                else:
                    messagebox.showwarning("Wrong Country", "The player is from New Zealand.")

title_label = tk.Label(root, text="Cricketer Guessing Game", font=("Calibri", 24, "bold"), bg="#1e1e2f", fg="white")
title_label.pack(pady=20)

button_frame = tk.Frame(root, bg="#1e1e2f")
button_frame.pack(pady=10)

tk.Button(button_frame, text="India", width=15, font=("Calibri", 11, "bold"), command=ind_pl).grid(row=0, column=0, padx=8, pady=8)
tk.Button(button_frame, text="England", width=15, font=("Calibri", 11, "bold"), command=eng_pl).grid(row=0, column=1, padx=8, pady=8)
tk.Button(button_frame, text="West Indies", width=15, font=("Calibri", 11, "bold"), command=wi_pl).grid(row=0, column=2, padx=8, pady=8)
tk.Button(button_frame, text="Australia", width=15, font=("Calibri", 11, "bold"), command=aus_pl).grid(row=0, column=3, padx=8, pady=8)
tk.Button(button_frame, text="Pakistan", width=15, font=("Calibri", 11, "bold"), command=pak_pl).grid(row=1, column=0, padx=8, pady=8)
tk.Button(button_frame, text="South Africa", width=15, font=("Calibri", 11, "bold"), command=sa_pl).grid(row=1, column=1, padx=8, pady=8)
tk.Button(button_frame, text="New Zealand", width=15, font=("Calibri", 11, "bold"), command=nz_pl).grid(row=1, column=2, padx=8, pady=8)

entry_label = tk.Label(root, text="Enter Player Name:", font=("Calibri", 16), bg="#1e1e2f", fg="white")
entry_label.pack(pady=20)

u_p = tk.Entry(root, width=40, font=("Times New Roman", 16, "bold"), justify="center")
u_p.pack(pady=10)

s_b = tk.Button(root, text="Submit Guess", width=20, bg="#4CAF50", fg="white", font=("Calibri", 14, "bold"), command=get_u_p)
s_b.pack(pady=20)

root.mainloop()