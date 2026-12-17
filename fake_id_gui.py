import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from faker import Faker
import threading


class FakeIDGenerator:
    def __init__(self, root):
        self.root = root
        self.root.title("Fake ID Generator")
        self.root.geometry("700x800")
        self.root.resizable(True, True)
        self.root.minsize(600, 600)

        self.bg_color = "#1e1e2e"
        self.card_bg = "#282a36"
        self.accent_color = "#bd93f9"
        self.accent_hover = "#c9a9fa"
        self.text_color = "#f8f8f2"
        self.text_muted = "#6272a4"
        self.success_color = "#50fa7b"
        self.error_color = "#ff5555"
        self.warning_color = "#f1fa8c"
        self.border_color = "#44475a"

        self.root.configure(bg=self.bg_color)

        self.fake = Faker()
        self.locales = [
            "en_US", "fa_IR", "ar_SA", "de_DE", "fr_FR", "es_ES", "it_IT", "pt_BR",
            "ru_RU", "zh_CN", "ja_JP", "ko_KR", "hi_IN", "tr_TR", "pl_PL", "nl_NL",
            "sv_SE", "no_NO", "da_DK", "fi_FI", "cs_CZ", "hu_HU", "ro_RO", "bg_BG",
            "hr_HR", "sk_SK", "sl_SI", "et_EE", "lv_LV", "lt_LT", "uk_UA", "be_BY",
            "ka_GE", "hy_AM", "az_AZ", "kk_KZ", "ky_KG", "uz_UZ", "mn_MN"
        ]
        self.current_locale = "en_US"
        self.is_generating = False

        self.style = ttk.Style()
        self.setup_styles()
        self.setup_ui()

    def setup_styles(self):
        self.style.theme_use("clam")

        self.style.configure("TFrame", background=self.bg_color)
        self.style.configure("Card.TFrame", background=self.card_bg, relief="flat", borderwidth=1)
        self.style.configure("TLabel", background=self.bg_color, foreground=self.text_color, font=("Segoe UI", 10))
        self.style.configure("Title.TLabel", background=self.bg_color, foreground=self.accent_color, font=("Segoe UI", 20, "bold"))
        self.style.configure("Subtitle.TLabel", background=self.bg_color, foreground=self.text_muted, font=("Segoe UI", 10))
        self.style.configure("CardTitle.TLabel", background=self.card_bg, foreground=self.accent_color, font=("Segoe UI", 11, "bold"))
        self.style.configure("FieldLabel.TLabel", background=self.card_bg, foreground=self.text_muted, font=("Segoe UI", 9))
        self.style.configure("FieldValue.TLabel", background=self.card_bg, foreground=self.text_color, font=("Segoe UI", 10))

        self.style.configure("Accent.TButton",
            background=self.accent_color, foreground="#1e1e2e",
            font=("Segoe UI", 10, "bold"), padding=(20, 10), borderwidth=0, focuscolor="none")
        self.style.map("Accent.TButton",
            background=[("active", self.accent_hover), ("disabled", "#44475a")],
            foreground=[("disabled", "#6272a4")])

        self.style.configure("Secondary.TButton",
            background="#44475a", foreground=self.text_color,
            font=("Segoe UI", 10), padding=(15, 8), borderwidth=0, focuscolor="none")
        self.style.map("Secondary.TButton",
            background=[("active", "#5a5e7a")],
            foreground=[("disabled", "#6272a4")])

        self.style.configure("Ghost.TButton",
            background="transparent", foreground=self.accent_color,
            font=("Segoe UI", 10), padding=(15, 8), borderwidth=0, focuscolor="none")
        self.style.map("Ghost.TButton",
            background=[("active", "#bd93f922")],
            foreground=[("disabled", "#6272a4")])

        self.style.configure("TCombobox",
            fieldbackground=self.card_bg, background=self.card_bg,
            foreground=self.text_color, bordercolor=self.border_color,
            arrowcolor=self.accent_color, font=("Segoe UI", 10))
        self.style.map("TCombobox",
            fieldbackground=[("readonly", self.card_bg)],
            foreground=[("readonly", self.text_color)],
            bordercolor=[("focus", self.accent_color)])

        self.style.configure("Horizontal.TProgressbar",
            background=self.accent_color, troughcolor=self.card_bg,
            borderwidth=0, lightcolor=self.accent_color, darkcolor=self.accent_color)

    def setup_ui(self):
        main_container = tk.Frame(self.root, bg=self.bg_color)
        main_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        header_frame = tk.Frame(main_container, bg=self.bg_color)
        header_frame.pack(fill=tk.X, pady=(0, 20))

        title_label = ttk.Label(header_frame, text="Fake ID Generator", style="Title.TLabel")
        title_label.pack(anchor=tk.W)

        subtitle_label = ttk.Label(header_frame, text="Generate realistic fake identities for testing", style="Subtitle.TLabel")
        subtitle_label.pack(anchor=tk.W, pady=(4, 0))

        card_frame = tk.Frame(main_container, bg=self.card_bg, highlightbackground=self.border_color, highlightthickness=1)
        card_frame.pack(fill=tk.X, pady=(0, 16))

        card_inner = tk.Frame(card_frame, bg=self.card_bg)
        card_inner.pack(fill=tk.X, padx=20, pady=16)

        locale_row = tk.Frame(card_inner, bg=self.card_bg)
        locale_row.pack(fill=tk.X)

        locale_label = ttk.Label(locale_row, text="Locale", style="CardTitle.TLabel")
        locale_label.pack(side=tk.LEFT)

        self.locale_var = tk.StringVar(value=self.current_locale)
        self.locale_combo = ttk.Combobox(locale_row, textvariable=self.locale_var, values=self.locales,
                                         state="readonly", width=18, font=("Segoe UI", 10))
        self.locale_combo.pack(side=tk.LEFT, padx=(12, 0))
        self.locale_combo.bind("<<ComboboxSelected>>", self.on_locale_change)

        locale_desc = ttk.Label(locale_row, text="Select language/region for generated data", style="FieldLabel.TLabel")
        locale_desc.pack(side=tk.LEFT, padx=(16, 0))

        btn_card = tk.Frame(main_container, bg=self.card_bg, highlightbackground=self.border_color, highlightthickness=1)
        btn_card.pack(fill=tk.X, pady=(0, 16))

        btn_inner = tk.Frame(btn_card, bg=self.card_bg)
        btn_inner.pack(fill=tk.X, padx=20, pady=16)

        self.generate_btn = ttk.Button(btn_inner, text="✨ Generate Fake ID", style="Accent.TButton",
                                       command=self.generate_fake_id)
        self.generate_btn.pack(side=tk.LEFT, padx=(0, 10))

        self.clear_btn = ttk.Button(btn_inner, text="🗑 Clear", style="Secondary.TButton",
                                    command=self.clear_output)
        self.clear_btn.pack(side=tk.LEFT, padx=5)

        self.copy_btn = ttk.Button(btn_inner, text="📋 Copy All", style="Secondary.TButton",
                                   command=self.copy_output)
        self.copy_btn.pack(side=tk.LEFT, padx=5)

        self.progress = ttk.Progressbar(btn_inner, style="Horizontal.TProgressbar", mode="indeterminate", length=100)
        self.progress.pack(side=tk.LEFT, padx=(16, 0), fill=tk.X, expand=True)

        output_card = tk.Frame(main_container, bg=self.card_bg, highlightbackground=self.border_color, highlightthickness=1)
        output_card.pack(fill=tk.BOTH, expand=True, pady=(0, 16))

        output_header = tk.Frame(output_card, bg=self.card_bg)
        output_header.pack(fill=tk.X, padx=16, pady=(16, 8))

        output_title = ttk.Label(output_header, text="Generated Identity", style="CardTitle.TLabel")
        output_title.pack(side=tk.LEFT)

        self.locale_indicator = ttk.Label(output_header, text="en_US", style="FieldLabel.TLabel")
        self.locale_indicator.pack(side=tk.RIGHT)

        self.output_text = scrolledtext.ScrolledText(
            output_card,
            wrap=tk.WORD,
            font=("JetBrains Mono", 10),
            bg="#1e1e2e",
            fg=self.text_color,
            insertbackground=self.accent_color,
            selectbackground="#bd93f9",
            selectforeground=self.text_color,
            borderwidth=0,
            highlightthickness=0,
            padx=16,
            pady=12
        )
        self.output_text.pack(fill=tk.BOTH, expand=True, padx=16, pady=(0, 16))

        self.output_text.tag_config("label", foreground="#8be9fd", font=("JetBrains Mono", 10, "bold"))
        self.output_text.tag_config("value", foreground=self.text_color, font=("JetBrains Mono", 10))
        self.output_text.tag_config("separator", foreground=self.text_muted)
        self.output_text.tag_config("title", foreground=self.accent_color, font=("JetBrains Mono", 13, "bold"))
        self.output_text.tag_config("subtitle", foreground=self.warning_color, font=("JetBrains Mono", 11, "bold"))
        self.output_text.tag_config("powered", foreground=self.success_color, font=("JetBrains Mono", 10))
        self.output_text.tag_config("error", foreground=self.error_color, font=("JetBrains Mono", 10))

        status_frame = tk.Frame(main_container, bg=self.bg_color)
        status_frame.pack(fill=tk.X)

        self.status_label = ttk.Label(status_frame, text="Ready", style="Subtitle.TLabel")
        self.status_label.pack(side=tk.LEFT)

        version_label = ttk.Label(status_frame, text="v1.0.0  •  by Zetaking125", style="Subtitle.TLabel")
        version_label.pack(side=tk.RIGHT)

        self.show_welcome()

    def show_welcome(self):
        self.output_text.delete(1.0, tk.END)
        ascii_art = [
            "    …....…$……………………………………..$…………",
            "    ………..…$$…………………………………..$$…………",
            "    …………....$$s………………………………s$$…………..",
            "    …………….....$$$$……………………….$$$$…………….",
            "    …….…………³$$$$..¶¶¶¶¶¶¶¶..$$$$³………………",
            "    ………………..³$$$$..¶¶¶¶¶¶..$$$$³………………..",
            "    ………………¶..$$$$$..¶¶¶¶..$$$$$..¶………………",
            "    ………………¶..$$$$$..¶¶¶¶..$$$$$..¶………………",
            "    ……………¶¶¶..$$$..¶¶¶¶¶¶..$$$..¶¶………………",
            "    ……………¶¶¶….¶¶¶¶¶¶¶¶¶¶….¶¶¶¶………………",
            "    ……………¶¶¶¶¶¶¶¶¶¶¶¶¶¶¶¶¶¶¶¶¶………………",
            "    ………………..¶¶¶¶¶¶¶¶¶¶¶¶¶¶¶¶¶¶………………..",
            "    ………………..¶¶……..¶¶¶¶……….¶……………………",
            "    ………………..¶¶……..¶¶¶¶……….¶¶………………….",
            "    ………………..¶¶¶¶¶¶¶¶..¶¶¶¶¶¶¶¶………………….",
            "    ………………….¶¶¶¶¶¶……¶¶¶¶¶¶¶………………….",
            "    ………………………¶¶¶¶¶¶¶¶¶…………………………",
            "    ………………………¶..¶..¶..¶.…………………………",
            "    ………….…………..¶…………..¶…………...…………..",
        ]
        for line in ascii_art:
            self.output_text.insert(tk.END, line + "\n", "separator")
        
        self.output_text.insert(tk.END, "\n")
        self.output_text.insert(tk.END, "    ╔══════════════════════════════════════╗\n", "separator")
        self.output_text.insert(tk.END, "    ║       FAKE ID GENERATOR            ║\n", "title")
        self.output_text.insert(tk.END, "    ╚══════════════════════════════════════╝\n\n", "separator")
        self.output_text.insert(tk.END, "    ✨ Click \"Generate Fake ID\" to create\n", "value")
        self.output_text.insert(tk.END, "       a new identity with realistic data\n\n", "value")
        self.output_text.insert(tk.END, "    🌍 Select a locale for localized names,\n", "value")
        self.output_text.insert(tk.END, "       addresses, and phone numbers\n\n", "value")
        self.output_text.insert(tk.END, "    💳 Includes credit card test numbers\n\n", "value")
        self.output_text.insert(tk.END, "    Powered by Zetaking125\n", "powered")

    def on_locale_change(self, event=None):
        new_locale = self.locale_var.get()
        if new_locale != self.current_locale:
            self.current_locale = new_locale
            self.fake = Faker(new_locale)
            self.locale_indicator.config(text=new_locale)
            self.clear_output()
            self.output_text.insert(tk.END, "\n")
            self.output_text.insert(tk.END, f"    🌍 Locale changed to: {new_locale}\n\n", "title")
            self.output_text.insert(tk.END, "    Click \"Generate Fake ID\" to continue\n", "value")
            self.set_status(f"Locale: {new_locale}")

    def set_status(self, text):
        self.status_label.config(text=text)

    def generate_fake_id(self):
        if self.is_generating:
            return
        self.is_generating = True
        self.generate_btn.config(state=tk.DISABLED, text="⏳ Generating...")
        self.progress.start(10)
        self.set_status("Generating identity...")
        self.output_text.delete(1.0, tk.END)

        def generate():
            try:
                self.root.after(0, lambda: self.output_text.insert(tk.END, "\n"))
                self.root.after(0, lambda: self.output_text.insert(tk.END, "    ══════════════════════════════════════\n", "separator"))
                self.root.after(0, lambda: self.output_text.insert(tk.END, "         GENERATED IDENTITY\n", "title"))
                self.root.after(0, lambda: self.output_text.insert(tk.END, "    ══════════════════════════════════════\n\n", "separator"))

                fields = [
                    ("👤  Name", self.fake.name()),
                    ("🎂  Birth Date", f"{int(self.fake.day_of_month()):02d}/{int(self.fake.month()):02d}/{self.fake.year()}"),
                    ("📞  Phone", f"{self.fake.country_calling_code()} {self.fake.phone_number()}"),
                    ("📧  Email", self.fake.email()),
                    ("🌍  Country", self.fake.country()),
                    ("🏙  City", self.fake.city()),
                    ("🏠  Address", self.fake.address().replace('\n', ', ')),
                    ("👤  Username", f"@{self.fake.user_name()}"),
                    ("💼  Job", self.fake.job()),
                    ("📮  Post Code", self.fake.postcode()),
                ]

                for i, (label, value) in enumerate(fields):
                    self.root.after(0, lambda l=label, v=value: self.append_field(l, v, i == len(fields) - 1))

                self.root.after(0, lambda: self.output_text.insert(tk.END, "\n"))
                self.root.after(0, lambda: self.output_text.insert(tk.END, "    💳 Credit Card Info\n", "subtitle"))
                self.root.after(0, lambda: self.output_text.insert(tk.END, "    ─────────────────────────────────────\n", "separator"))

                cc_fields = [
                    ("📅  Expire", self.fake.credit_card_expire(start='now', end='+10y', date_format='%m/%y')),
                    ("💳  Full", self.fake.credit_card_full(card_type=None)),
                    ("🔢  Number", self.fake.credit_card_number(card_type=None)),
                    ("🏦  Provider", self.fake.credit_card_provider(card_type=None)),
                    ("🔐  CVV", self.fake.credit_card_security_code(card_type=None)),
                ]

                for i, (label, value) in enumerate(cc_fields):
                    self.root.after(0, lambda l=label, v=value: self.append_field(l, v, i == len(cc_fields) - 1))

                self.root.after(0, lambda: self.output_text.insert(tk.END, "\n"))
                self.root.after(0, lambda: self.output_text.insert(tk.END, "    ═══════════════════════════════════════\n", "separator"))
                self.root.after(0, lambda: self.output_text.insert(tk.END, "         ✓ Done!\n\n", "error"))

            except Exception as e:
                err_msg = str(e)
                self.root.after(0, lambda msg=err_msg: self.output_text.insert(tk.END, f"\n    Error: {msg}\n", "error"))
            finally:
                self.root.after(0, self.on_generate_complete)

        threading.Thread(target=generate, daemon=True).start()

    def append_field(self, label, value, is_last=False):
        self.output_text.insert(tk.END, f"    {label}: ", "label")
        self.output_text.insert(tk.END, f"{value}\n", "value")
        if not is_last:
            self.output_text.insert(tk.END, "    ─────────────────────────────────────\n", "separator")
        self.output_text.see(tk.END)

    def on_generate_complete(self):
        self.is_generating = False
        self.generate_btn.config(state=tk.NORMAL, text="✨ Generate Fake ID")
        self.progress.stop()
        self.set_status("Ready • Identity generated")

    def clear_output(self):
        self.output_text.delete(1.0, tk.END)
        self.show_welcome()
        self.set_status("Ready")

    def copy_output(self):
        content = self.output_text.get(1.0, tk.END).strip()
        if content and "Click \"Generate Fake ID\"" not in content:
            self.root.clipboard_clear()
            self.root.clipboard_append(content)
            self.set_status("Copied to clipboard!")
            self.root.after(2000, lambda: self.set_status("Ready"))
        else:
            messagebox.showwarning("Nothing to Copy", "Generate an ID first.")


def main():
    root = tk.Tk()
    try:
        root.iconbitmap(default="")
    except:
        pass
    app = FakeIDGenerator(root)
    root.mainloop()


if __name__ == "__main__":
    main()