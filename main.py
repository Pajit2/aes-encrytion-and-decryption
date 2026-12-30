
import tkinter as tk
from tkinter import ttk, messagebox

from encryption import generate_key, encrypt_message, decrypt_message, validate_key_hex


class AESApplication:
    def __init__(self, root):
        self.root = root
        self.root.title("CIPHER · Encryption Studio")
        self.root.geometry("1080x760")
        self.root.minsize(900, 680)

        self.colors = {
            "canvas": "#F5F7FB",
            "surface": "#FFFFFF",
            "ink": "#162238",
            "muted": "#738198",
            "line": "#E1E7F0",
            "accent": "#536DFE",
            "accent_hover": "#4058E8",
            "soft_blue": "#EEF1FF",
            "field": "#F8FAFD",
            "success": "#18A477",
            "sidebar": "#111B2E",
            "sidebar_muted": "#9BA8BE",
        }
        self.root.configure(bg=self.colors["canvas"])
        self.configure_styles()
        self.build_interface()

    def configure_styles(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "TEntry", fieldbackground=self.colors["field"],
            foreground=self.colors["ink"], bordercolor=self.colors["line"],
            lightcolor=self.colors["line"], darkcolor=self.colors["line"],
            padding=(11, 10), font=("Segoe UI", 10),
        )
        style.map("TEntry", bordercolor=[("focus", self.colors["accent"])])
        style.configure(
            "Primary.TButton", background=self.colors["accent"],
            foreground="#FFFFFF", borderwidth=0, padding=(17, 11),
            font=("Segoe UI", 10, "bold"),
        )
        style.map("Primary.TButton", background=[("active", self.colors["accent_hover"])])
        style.configure(
            "Secondary.TButton", background="#FFFFFF", foreground=self.colors["ink"],
            borderwidth=1, bordercolor=self.colors["line"], padding=(15, 10),
            font=("Segoe UI", 10, "bold"),
        )
        style.map("Secondary.TButton", background=[("active", "#F5F7FB")])
        style.configure(
            "Quiet.TButton", background=self.colors["surface"], foreground=self.colors["muted"],
            borderwidth=0, padding=(12, 10), font=("Segoe UI", 9, "bold"),
        )
        style.map("Quiet.TButton", foreground=[("active", self.colors["accent"])])

    def build_interface(self):
        c = self.colors
        shell = tk.Frame(self.root, bg=c["canvas"])
        shell.pack(fill="both", expand=True)

        # Persistent dark navigation rail gives the application a completely
        # different silhouette from the former single-card layout.
        rail = tk.Frame(shell, bg=c["sidebar"], width=226, padx=22, pady=25)
        rail.pack(side="left", fill="y")
        rail.pack_propagate(False)
        brandline = tk.Frame(rail, bg=c["sidebar"])
        brandline.pack(fill="x")
        tk.Label(brandline, text="C", bg=c["accent"], fg="white", width=2,
                 font=("Segoe UI", 15, "bold"), pady=5).pack(side="left")
        tk.Label(brandline, text="CIPHER", bg=c["sidebar"], fg="white",
                 font=("Segoe UI", 13, "bold")).pack(side="left", padx=10)
        tk.Label(rail, text="WORKSPACE", bg=c["sidebar"], fg="#64738D",
                 font=("Segoe UI", 8, "bold")).pack(anchor="w", pady=(47, 12))
        nav = tk.Frame(rail, bg="#202D45", padx=12, pady=11)
        nav.pack(fill="x")
        tk.Label(nav, text="◈", bg="#202D45", fg="#9EACFF",
                 font=("Segoe UI", 13)).pack(side="left")
        tk.Label(nav, text="Encryption", bg="#202D45", fg="white",
                 font=("Segoe UI", 10, "bold")).pack(side="left", padx=10)
        tk.Label(rail, text="PROTOCOLE ACTIF", bg=c["sidebar"], fg="#64738D",
                 font=("Segoe UI", 8, "bold")).pack(anchor="w", pady=(35, 12))
        protocol = tk.Frame(rail, bg="#1A2740", padx=13, pady=13)
        protocol.pack(fill="x")
        tk.Label(protocol, text="AES", bg="#1A2740", fg="white",
                 font=("Segoe UI", 15, "bold")).pack(anchor="w")
        tk.Label(protocol, text="GCM mode\nAuthenticated encryption", bg="#1A2740",
                 fg=c["sidebar_muted"], justify="left", font=("Segoe UI", 9),
                 ).pack(anchor="w", pady=(5, 0))
        rail_bottom = tk.Frame(rail, bg=c["sidebar"])
        rail_bottom.pack(side="bottom", fill="x")
        tk.Frame(rail_bottom, bg="#2B3850", height=1).pack(fill="x", pady=(0, 12))
        tk.Label(rail_bottom, text="SECURITY", bg=c["sidebar"], fg="#64738D",
                 font=("Segoe UI", 8, "bold")).pack(anchor="w")
        tk.Label(rail_bottom, text="Your key stays in this session.", bg=c["sidebar"],
                 fg=c["sidebar_muted"], font=("Segoe UI", 9), wraplength=175,
                 justify="left").pack(anchor="w", pady=(6, 0))

        page = tk.Frame(shell, bg=c["canvas"], padx=30, pady=24)
        page.pack(side="left", fill="both", expand=True)
        top = tk.Frame(page, bg=c["canvas"])
        top.pack(fill="x", pady=(0, 20))
        tk.Label(top, text="CRYPTOGRAPHY TOOLS  /  AES-GCM", bg=c["canvas"],
                 fg=c["muted"], font=("Segoe UI", 9, "bold")).pack(anchor="w")
        tk.Label(top, text="Encrypt a message", bg=c["canvas"], fg=c["ink"],
                 font=("Segoe UI", 25, "bold")).pack(anchor="w", pady=(6, 2))
        tk.Label(top, text="Protect your data with a private AES key.", bg=c["canvas"],
                 fg=c["muted"], font=("Segoe UI", 10)).pack(anchor="w")

        key_card = tk.Frame(page, bg=c["surface"], padx=19, pady=15,
                            highlightbackground=c["line"], highlightthickness=1)
        key_card.pack(fill="x", pady=(0, 14))
        key_intro = tk.Frame(key_card, bg=c["surface"])
        key_intro.pack(fill="x")
        tk.Label(key_intro, text="01  ·  SECRET KEY", bg=c["surface"], fg=c["ink"],
                 font=("Segoe UI", 9, "bold")).pack(side="left")
        tk.Label(key_intro, text="Keep this key confidential", bg=c["surface"],
                 fg=c["muted"], font=("Segoe UI", 9)).pack(side="right")
        key_row = tk.Frame(key_card, bg=c["surface"])
        key_row.pack(fill="x", pady=(10, 6))
        self.key_var = tk.StringVar()
        self.key_entry = ttk.Entry(key_row, textvariable=self.key_var)
        self.key_entry.pack(side="left", fill="x", expand=True, ipady=2)
        ttk.Button(key_row, text="Generate key", style="Primary.TButton",
                   command=self.on_generate_key).pack(side="left", padx=(10, 0))
        tk.Label(key_card, text="32, 48, or 64 hexadecimal characters  ·  AES-128 / 192 / 256",
                 bg=c["surface"], fg=c["muted"], font=("Segoe UI", 9)).pack(anchor="w")

        work = tk.Frame(page, bg=c["canvas"])
        work.pack(fill="both", expand=True)
        work.grid_columnconfigure(0, weight=1, uniform="work")
        work.grid_columnconfigure(1, weight=1, uniform="work")
        work.grid_rowconfigure(0, weight=1)
        left = tk.Frame(work, bg=c["surface"], padx=18, pady=17,
                        highlightbackground=c["line"], highlightthickness=1)
        left.grid(row=0, column=0, sticky="nsew", padx=(0, 7))
        right = tk.Frame(work, bg=c["surface"], padx=18, pady=17,
                         highlightbackground=c["line"], highlightthickness=1)
        right.grid(row=0, column=1, sticky="nsew", padx=(7, 0))

        self.section_label(left, "02  ·  MESSAGE", "Input")
        self.plaintext_box = self.make_textbox(left, height=8)
        self.plaintext_box.pack(fill="both", expand=True, pady=(12, 14))
        ttk.Button(left, text="Encrypt message  →", style="Primary.TButton",
                   command=self.on_encrypt).pack(anchor="w")
        tk.Label(left, text="Ciphertext is created with a random nonce.",
                 bg=c["surface"], fg=c["muted"], font=("Segoe UI", 9),
                 wraplength=300, justify="left").pack(anchor="w", pady=(15, 0))

        self.section_label(right, "03  ·  RESULTS", "Output")
        tk.Label(right, text="CIPHERTEXT · BASE64", bg=c["surface"], fg=c["muted"],
                 font=("Segoe UI", 8, "bold")).pack(anchor="w", pady=(16, 7))
        self.ciphertext_box = self.make_textbox(right, height=5)
        self.ciphertext_box.pack(fill="x")
        ttk.Button(right, text="Decrypt with key", style="Secondary.TButton",
                   command=self.on_decrypt).pack(anchor="w", pady=(10, 14))
        tk.Frame(right, bg=c["line"], height=1).pack(fill="x", pady=(0, 13))
        tk.Label(right, text="DECRYPTED MESSAGE", bg=c["surface"], fg=c["muted"],
                 font=("Segoe UI", 8, "bold")).pack(anchor="w", pady=(0, 7))
        self.result_box = self.make_textbox(right, height=5, readonly=True, result=True)
        self.result_box.pack(fill="both", expand=True)

        status_row = tk.Frame(page, bg=c["canvas"])
        status_row.pack(fill="x", pady=(11, 0))
        self.status_dot = tk.Label(status_row, text="●", bg=c["canvas"], fg=c["muted"],
                                   font=("Segoe UI", 9))
        self.status_dot.pack(side="left", padx=(1, 7))
        self.status_var = tk.StringVar(value="Ready")
        tk.Label(status_row, textvariable=self.status_var, bg=c["canvas"], fg=c["muted"],
                 font=("Segoe UI", 9)).pack(side="left")
        ttk.Button(status_row, text="Clear fields", style="Quiet.TButton",
                   command=self.on_clear).pack(side="right")

    def section_label(self, parent, title, subtitle):
        c = self.colors
        row = tk.Frame(parent, bg=c["surface"])
        row.pack(fill="x")
        tk.Label(row, text=title, bg=c["surface"], fg=c["ink"],
                 font=("Segoe UI", 9, "bold")).pack(side="left")
        tk.Label(row, text=subtitle, bg=c["surface"], fg=c["muted"],
                 font=("Segoe UI", 9)).pack(side="right")

    def make_textbox(self, parent, height, readonly=False, result=False):
        c = self.colors
        box = tk.Text(parent, height=height, wrap="word", font=("Consolas", 10),
                      bg="#F5F7FB" if result else c["field"], fg=c["ink"],
                      insertbackground=c["accent"], selectbackground="#DCE5FF",
                      relief="flat", bd=0, padx=13, pady=11, highlightthickness=1,
                      highlightbackground=c["line"], highlightcolor=c["accent"],
                      state="disabled" if readonly else "normal")
        return box

    def set_status(self, text, success=False):
        self.status_var.set(text)
        self.status_dot.config(fg=self.colors["success"] if success else self.colors["muted"])

    def on_generate_key(self):
        key = generate_key(32)
        self.key_var.set(key.hex())
        self.set_status("A new 256-bit key was generated. Keep it private.", success=True)

    def get_key(self):
        return validate_key_hex(self.key_var.get().strip())

    def on_encrypt(self):
        plaintext = self.plaintext_box.get("1.0", "end-1c")
        if not plaintext:
            messagebox.showwarning("Missing message", "Enter a plaintext message first.")
            return
        try:
            ciphertext = encrypt_message(plaintext, self.get_key())
            self.ciphertext_box.delete("1.0", "end")
            self.ciphertext_box.insert("1.0", ciphertext)
            self.set_result("")
            self.set_status("Encryption successful. Copy and keep the ciphertext.", success=True)
        except ValueError as error:
            messagebox.showerror("Invalid key", str(error))
        except Exception as error:
            messagebox.showerror("Encryption error", str(error))

    def on_decrypt(self):
        ciphertext = self.ciphertext_box.get("1.0", "end-1c").strip()
        if not ciphertext:
            messagebox.showwarning("Missing ciphertext", "Encrypt a message or paste ciphertext first.")
            return
        try:
            plaintext = decrypt_message(ciphertext, self.get_key())
            self.set_result(plaintext)
            self.set_status("Decryption successful. The original message was recovered.", success=True)
        except ValueError as error:
            messagebox.showerror("Decryption failed", str(error))
        except Exception as error:
            messagebox.showerror("Decryption error", str(error))

    def set_result(self, text):
        self.result_box.config(state="normal")
        self.result_box.delete("1.0", "end")
        self.result_box.insert("1.0", text)
        self.result_box.config(state="disabled")

    def on_clear(self):
        self.key_var.set("")
        for widget in (self.plaintext_box, self.ciphertext_box):
            widget.delete("1.0", "end")
        self.set_result("")
        self.set_status("Fields cleared.")


if __name__ == "__main__":
    window = tk.Tk()
    app = AESApplication(window)
    window.mainloop()
