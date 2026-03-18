import tkinter as tk
from tkinter import messagebox

class PlayfairCipherApp:
    def __init__(self, root):
        self.root = root
        self.root.title("DOUBLE-SQUARE CIPHER PRO v12.0")
        
        # Oyna o'lchamini va minimal o'lchamini belgilaymiz
        self.root.geometry("1000x800")
        self.root.minsize(1000, 750)
        self.root.configure(bg="black")

        self.alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"
        self.grid1 = self.create_standard_grid()
        self.grid2 = [[" " for _ in range(5)] for _ in range(5)]

        self.setup_ui()

    def create_standard_grid(self):
        return [list(self.alphabet[i:i+5]) for i in range(0, 25, 5)]

    def create_key_grid(self, key):
        key = key.upper().replace("J", "I").replace(" ", "")
        res = []
        for char in key:
            if char.isalpha() and char not in res:
                res.append(char)
        for char in self.alphabet:
            if char not in res:
                res.append(char)
        return [res[i:i+5] for i in range(0, 25, 5)]

    def find_pos(self, char, grid):
        char = char.upper().replace("J", "I")
        for r in range(5):
            for c in range(5):
                if grid[r][c] == char:
                    return r, c
        return None

    def setup_ui(self):
        # 1. HEADER (Ixchamroq qilindi)
        title_frame = tk.Frame(self.root, bg="black", highlightbackground="#00f2ff", highlightthickness=1)
        title_frame.pack(pady=(15, 10), padx=50, fill="x")
        tk.Label(title_frame, text="STABLE TWO-SQUARE SYSTEM", font=('Courier New', 20, 'bold'), bg="black", fg="#00f2ff").pack(pady=10)

        # 2. INPUTS
        input_container = tk.Frame(self.root, bg="black")
        input_container.pack(fill="x", padx=50)

        # Key Input
        key_frame = tk.Frame(input_container, bg="black", highlightbackground="#1a1a2e", highlightthickness=1)
        key_frame.pack(side=tk.LEFT, expand=True, fill="both", padx=5)
        tk.Label(key_frame, text="ENTER SECRET KEY", font=('Arial', 8, 'bold'), bg="black", fg="#00f2ff").pack(anchor="w", padx=10, pady=2)
        self.key_entry = tk.Entry(key_frame, font=('Courier New', 12), bg="#0a0a0a", fg="white", insertbackground="white", borderwidth=0)
        self.key_entry.pack(padx=10, pady=5, fill="x")

        # Message Input
        msg_frame = tk.Frame(input_container, bg="black", highlightbackground="#1a1a2e", highlightthickness=1)
        msg_frame.pack(side=tk.LEFT, expand=True, fill="both", padx=5)
        tk.Label(msg_frame, text="ENTER MESSAGE", font=('Arial', 8, 'bold'), bg="black", fg="#00f2ff").pack(anchor="w", padx=10, pady=2)
        self.text_entry = tk.Entry(msg_frame, font=('Courier New', 12), bg="#0a0a0a", fg="white", insertbackground="white", borderwidth=0)
        self.text_entry.pack(padx=10, pady=5, fill="x")

        # 3. BUTTONS
        btn_container = tk.Frame(self.root, bg="black")
        btn_container.pack(pady=15)

        self.enc_btn = tk.Button(btn_container, text="[ ENCRYPT ]", command=lambda: self.process(True),
                                 bg="black", fg="#00ff41", font=('Courier New', 11, 'bold'), 
                                 bd=0, cursor="hand2", activebackground="black", activeforeground="#00ff41")
        self.enc_btn.pack(side=tk.LEFT, padx=50)

        self.dec_btn = tk.Button(btn_container, text="[ DECRYPT ]", command=lambda: self.process(False),
                                 bg="black", fg="#ff4d00", font=('Courier New', 11, 'bold'), 
                                 bd=0, cursor="hand2", activebackground="black", activeforeground="#ff4d00")
        self.dec_btn.pack(side=tk.LEFT, padx=50)

        # 4. STATUS/RESULT BOX
        status_frame = tk.Frame(self.root, bg="black", highlightbackground="#00f2ff", highlightthickness=1)
        status_frame.pack(fill="x", padx=50, pady=5)
        self.status_label = tk.Label(status_frame, text="READY", font=('Courier New', 22, 'bold'), bg="black", fg="white")
        self.status_label.pack(pady=15)

        # 5. TABLES CONTAINER
        self.grid_container = tk.Frame(self.root, bg="black")
        self.grid_container.pack(pady=10, fill="both", expand=True)
        self.draw_grids()

    def draw_grids(self):
        for widget in self.grid_container.winfo_children():
            widget.destroy()
        
        inner = tk.Frame(self.grid_container, bg="black")
        inner.pack(expand=True)

        self.display_table(inner, "TABLE 1 (ALPHABET)", self.grid1)
        self.display_table(inner, "TABLE 2 (KEY)", self.grid2)

    def display_table(self, parent, title, data):
        container = tk.Frame(parent, bg="black", padx=30)
        container.pack(side=tk.LEFT, anchor="n")
        
        tk.Label(container, text=title, font=('Courier New', 9, 'bold'), bg="black", fg="white").pack(pady=(0, 5))
        
        table_frame = tk.Frame(container, bg="#1a1a2e")
        table_frame.pack()

        for r in range(5):
            for c in range(5):
                val = data[r][c]
                display_val = "I/J" if val == "I" else val
                
                lbl = tk.Label(table_frame, text=display_val, width=5, height=2, 
                               font=('Courier New', 10, 'bold'), bg="black", fg="#00ff41",
                               highlightbackground="#1a1a2e", highlightthickness=1)
                lbl.grid(row=r, column=c)

    def process(self, is_encrypt):
        key = self.key_entry.get().strip()
        msg = self.text_entry.get().upper().replace(" ", "").replace("J", "I")
        
        if not msg:
            messagebox.showwarning("SYSTEM ERROR", "NO MESSAGE DETECTED!")
            return

        self.grid2 = self.create_key_grid(key)
        self.draw_grids()

        pairs = []
        i = 0
        while i < len(msg):
            a = msg[i]
            if i + 1 < len(msg):
                b = msg[i+1]
                if a == b:
                    pairs.append((a, "X"))
                    i += 1
                else:
                    pairs.append((a, b))
                    i += 2
            else:
                pairs.append((a, "X"))
                i += 1

        res = ""
        for a, b in pairs:
            p1 = self.find_pos(a, self.grid1)
            p2 = self.find_pos(b, self.grid2)

            if p1 and p2:
                r1, c1 = p1
                r2, c2 = p2
                if r1 == r2:
                    shift = 1 if is_encrypt else -1
                    res += self.grid1[r1][(c1 + shift) % 5] + self.grid2[r2][(c2 + shift) % 5]
                else:
                    res += self.grid1[r2][c1] + self.grid2[r1][c2]

        self.status_label.config(text=res, fg="#00f2ff")

if __name__ == "__main__":
    root = tk.Tk()
    app = PlayfairCipherApp(root)
    root.mainloop()
