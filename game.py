import random
import tkinter as tk
from tkinter import messagebox

# My slot machine game with a simple UI
class SlotMachineApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Slot Machine Game")
        self.symbols = ['🍒', '🍋', '🍊', '🍇', '💎']
        self.money = 100

        # Labels and stuff
        self.balance_label = tk.Label(root, text=f"Balance: ${self.money}")
        self.balance_label.pack()

        self.bet_label = tk.Label(root, text="Enter bet:")
        self.bet_label.pack()
        self.bet_entry = tk.Entry(root)
        self.bet_entry.pack()

        self.spin_button = tk.Button(root, text="Spin!", command=self.spin)
        self.spin_button.pack()

        self.reels_label = tk.Label(root, text="Reels: ? | ? | ?", font=("Arial", 20))
        self.reels_label.pack()

        self.result_label = tk.Label(root, text="")
        self.result_label.pack()

    def spin(self):
        try:
            bet = int(self.bet_entry.get())
        except ValueError:
            messagebox.showerror("Error", "Enter a valid number for bet!")
            return

        if bet < 1 or bet > self.money:
            messagebox.showerror("Error", f"Bet must be between 1 and {self.money}")
            return

        # Spin reels
        reel1 = random.choice(self.symbols)
        reel2 = random.choice(self.symbols)
        reel3 = random.choice(self.symbols)

        self.reels_label.config(text=f"Reels: {reel1} | {reel2} | {reel3}")

        # Check for wins
        if reel1 == reel2 == reel3:
            win = bet * 10
            self.result_label.config(text=f"Jackpot! You win ${win}")
            self.money += win
        elif reel1 == reel2 or reel2 == reel3 or reel1 == reel3:
            win = bet * 2
            self.result_label.config(text=f"Match! You win ${win}")
            self.money += win
        else:
            self.result_label.config(text=f"No match. You lose ${bet}")
            self.money -= bet

        self.balance_label.config(text=f"Balance: ${self.money}")

        if self.money <= 0:
            messagebox.showinfo("Game Over", "You're out of money!")
            self.spin_button.config(state=tk.DISABLED)

# Run the app
root = tk.Tk()
app = SlotMachineApp(root)
root.mainloop()
