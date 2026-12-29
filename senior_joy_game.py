import tkinter as tk
import random

# Cheerful, senior-friendly color palette (high contrast, warm & calming)
BG_COLOR = "#FFFDF5"       # Warm cream background (easy on eyes)
CARD_BACK = "#2B5B84"      # Calm deep blue for hidden cards
CARD_MATCHED = "#2E7D32"   # Happy green when matched
TEXT_COLOR = "#1A1A1A"

# Simple, joyful symbols (fruits & nature) that are easy to recognize
SYMBOLS = ["🍎 Apple", "🌻 Flower", "🌞 Sun", "🐦 Bird", "🍵 Tea", "🎵 Music"]

POSITIVE_MESSAGES = [
    "Wonderful job! Keep smiling! 😊",
    "You have a sharp memory! 🌟",
    "Fantastic match! You're doing great! 👏",
    "Brilliant! Take your time and enjoy! 💛"
]

class SeniorJoyGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Sunny Memory - Joyful Brain Game")
        self.root.configure(bg=BG_COLOR)
        self.root.geometry("820x680")

        self.cards = SYMBOLS * 2
        random.shuffle(self.cards)

        self.buttons = []
        self.first_card = None
        self.second_card = None
        self.matched_pairs = 0
        self.lock_board = False

        # Title Banner (Extra Large Font)
        self.title_label = tk.Label(
            root,
            text="🌞 Sunny Memory Match 🌞",
            font=("Arial", 28, "bold"),
            bg=BG_COLOR,
            fg="#D97706"
        )
        self.title_label.pack(pady=(20, 5))

        # Encouraging Message Area
        self.message_label = tk.Label(
            root,
            text="Tap any two blue cards to find a matching pair. No timer—relax & enjoy!",
            font=("Arial", 18, "bold"),
            bg=BG_COLOR,
            fg=TEXT_COLOR,
            wraplength=760
        )
        self.message_label.pack(pady=(5, 20))

        # Game Grid Frame
        self.grid_frame = tk.Frame(root, bg=BG_COLOR)
        self.grid_frame.pack(pady=10)

        # Create 3x4 Grid of Extra-Large Buttons
        for index in range(12):
            row = index // 4
            col = index % 4
            btn = tk.Button(
                self.grid_frame,
                text="Tap Me",
                font=("Arial", 20, "bold"),
                width=11,
                height=3,
                bg=CARD_BACK,
                fg="white",
                activebackground="#3B76A8",
                relief="raised",
                bd=4,
                command=lambda i=index: self.flip_card(i)
            )
            btn.grid(row=row, column=col, padx=12, pady=12)
            self.buttons.append(btn)

        # Big Restart Button at Bottom
        self.restart_btn = tk.Button(
            root,
            text="🔄 Start New Game",
            font=("Arial", 18, "bold"),
            bg="#F59E0B",
            fg="white",
            padx=25,
            pady=10,
            command=self.reset_game
        )
        self.restart_btn.pack(pady=25)

    def flip_card(self, index):
        if self.lock_board:
            return
        btn = self.buttons[index]

        # Ignore if already flipped or matched
        if btn["text"] != "Tap Me":
            return

        # Reveal card
        btn.config(text=self.cards[index], bg="#FEF3C7", fg=TEXT_COLOR)

        if self.first_card is None:
            self.first_card = index
        elif self.second_card is None:
            self.second_card = index
            self.lock_board = True
            self.root.after(900, self.check_match)  # Gentle pause so seniors can read

    def check_match(self):
        i1, i2 = self.first_card, self.second_card

        if self.cards[i1] == self.cards[i2]:
            # Match found!
            self.buttons[i1].config(bg=CARD_MATCHED, fg="white")
            self.buttons[i2].config(bg=CARD_MATCHED, fg="white")
            self.matched_pairs += 1

            if self.matched_pairs == len(SYMBOLS):
                self.message_label.config(
                    text="🎉 Hurray! You matched every single card! You're amazing! 🎉",
                    fg=CARD_MATCHED
                )
            else:
                self.message_label.config(
                    text=random.choice(POSITIVE_MESSAGES),
                    fg=CARD_MATCHED
                )
        else:
            # Flip back gently
            self.buttons[i1].config(text="Tap Me", bg=CARD_BACK, fg="white")
            self.buttons[i2].config(text="Tap Me", bg=CARD_BACK, fg="white")
            self.message_label.config(
                text="Good try! Let's try two more cards. 😊",
                fg=TEXT_COLOR
            )

        self.first_card = None
        self.second_card = None
        self.lock_board = False

    def reset_game(self):
        random.shuffle(self.cards)
        self.first_card = None
        self.second_card = None
        self.matched_pairs = 0
        self.lock_board = False
        self.message_label.config(
            text="Fresh board ready! Take your time and have fun! 🌞",
            fg=TEXT_COLOR
        )
        for btn in self.buttons:
            btn.config(text="Tap Me", bg=CARD_BACK, fg="white")

if __name__ == "__main__":
    root = tk.Tk()
    app = SeniorJoyGame(root)
    root.mainloop()
