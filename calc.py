import tkinter as tk

# ── Palette ──────────────────────────────────────────────
BG        = "#1a1a2e"
DISPLAY_BG= "#16213e"
DISPLAY_FG= "#e0e0e0"
BTN_NUM   = "#0f3460"
BTN_OP    = "#533483"
BTN_EQ    = "#e94560"
BTN_CLR   = "#2d4263"
BTN_HOVER_NUM = "#1a5276"
BTN_HOVER_OP  = "#7d52c9"
BTN_HOVER_EQ  = "#ff6b6b"
BTN_HOVER_CLR = "#3d5a85"
FG        = "#ffffff"
FONT_DISP = ("Courier New", 32, "bold")
FONT_EXPR = ("Courier New", 13)
FONT_BTN  = ("Courier New", 16, "bold")

class Calculator(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Calculator")
        self.resizable(False, False)
        self.configure(bg=BG)

        self._expression = ""   # full expression string
        self._build_display()
        self._build_buttons()
        self._bind_keys()

    # ── Display ──────────────────────────────────────────
    def _build_display(self):
        frame = tk.Frame(self, bg=DISPLAY_BG, padx=16, pady=12)
        frame.pack(fill="x", padx=12, pady=(12, 4))

        self._expr_var = tk.StringVar(value="")
        expr_lbl = tk.Label(frame, textvariable=self._expr_var,
                            font=FONT_EXPR, bg=DISPLAY_BG, fg="#888",
                            anchor="e")
        expr_lbl.pack(fill="x")

        self._result_var = tk.StringVar(value="0")
        result_lbl = tk.Label(frame, textvariable=self._result_var,
                              font=FONT_DISP, bg=DISPLAY_BG, fg=DISPLAY_FG,
                              anchor="e")
        result_lbl.pack(fill="x")

    # ── Buttons ──────────────────────────────────────────
    def _build_buttons(self):
        pad = dict(padx=6, pady=6)
        grid = tk.Frame(self, bg=BG)
        grid.pack(padx=12, pady=(4, 12))

        layout = [
            [("C",   BTN_CLR, BTN_HOVER_CLR),
             ("⌫",   BTN_CLR, BTN_HOVER_CLR),
             ("%",   BTN_OP,  BTN_HOVER_OP),
             ("÷",   BTN_OP,  BTN_HOVER_OP)],
            [("7",   BTN_NUM, BTN_HOVER_NUM),
             ("8",   BTN_NUM, BTN_HOVER_NUM),
             ("9",   BTN_NUM, BTN_HOVER_NUM),
             ("×",   BTN_OP,  BTN_HOVER_OP)],
            [("4",   BTN_NUM, BTN_HOVER_NUM),
             ("5",   BTN_NUM, BTN_HOVER_NUM),
             ("6",   BTN_NUM, BTN_HOVER_NUM),
             ("−",   BTN_OP,  BTN_HOVER_OP)],
            [("1",   BTN_NUM, BTN_HOVER_NUM),
             ("2",   BTN_NUM, BTN_HOVER_NUM),
             ("3",   BTN_NUM, BTN_HOVER_NUM),
             ("+",   BTN_OP,  BTN_HOVER_OP)],
            [("±",   BTN_NUM, BTN_HOVER_NUM),
             ("0",   BTN_NUM, BTN_HOVER_NUM),
             (".",   BTN_NUM, BTN_HOVER_NUM),
             ("=",   BTN_EQ,  BTN_HOVER_EQ)],
        ]

        for r, row in enumerate(layout):
            for c, (label, bg, hover) in enumerate(row):
                btn = tk.Button(
                    grid, text=label, font=FONT_BTN,
                    bg=bg, fg=FG, activebackground=hover,
                    activeforeground=FG, relief="flat",
                    width=4, height=2, cursor="hand2",
                    takefocus=False,
                    command=lambda l=label: self._on_press(l)
                )
                btn.grid(row=r, column=c, **pad)
                # hover effect
                btn.bind("<Enter>", lambda e, b=btn, h=hover: b.config(bg=h))
                btn.bind("<Leave>", lambda e, b=btn, n=bg:   b.config(bg=n))

    # ── Key bindings ─────────────────────────────────────
    def _bind_keys(self):
        # One handler for all keypresses — avoids per-key bind edge cases
        self.bind("<KeyPress>", self._on_key)

    def _on_key(self, event):
        keysym = event.keysym   # e.g. "Return", "BackSpace", "minus", "5" …
        char   = event.char     # actual character typed, may be ""

        # Explicit keysym table (takes priority)
        keysym_map = {
            "Return":    "=",
            "KP_Enter":  "=",
            "BackSpace": "⌫",
            "Escape":    "C",
            "minus":     "−",
            "KP_Subtract": "−",
            "plus":      "+",
            "KP_Add":    "+",
            "asterisk":  "×",
            "KP_Multiply": "×",
            "slash":     "÷",
            "KP_Divide": "÷",
            "period":    ".",
            "KP_Decimal": ".",
            "percent":   "%",
        }
        if keysym in keysym_map:
            self._on_press(keysym_map[keysym])
            return

        # Digits 0-9 (keyboard row and numpad)
        if keysym in {str(n) for n in range(10)} | {f"KP_{n}" for n in range(10)}:
            digit = keysym[-1]   # works for both "5" and "KP_5"
            self._on_press(digit)
            return

        # Fallthrough: ignore everything else (Tab, Alt, Shift, arrows…)

    # ── Logic ─────────────────────────────────────────────
    def _on_press(self, label: str):
        if label == "C":
            self._expression = ""
            self._expr_var.set("")
            self._result_var.set("0")

        elif label == "⌫":
            self._expression = self._expression[:-1]
            self._result_var.set(self._expression or "0")

        elif label == "=":
            self._evaluate()

        elif label == "±":
            # negate the current number being entered
            if self._expression:
                try:
                    val = float(self._expression)
                    val = -val
                    self._expression = (
                        str(int(val)) if val == int(val) else str(val)
                    )
                    self._result_var.set(self._expression)
                except ValueError:
                    pass

        elif label == "%":
            try:
                val = float(self._expression)
                val /= 100
                self._expression = (
                    str(int(val)) if val == int(val) else str(val)
                )
                self._result_var.set(self._expression)
            except ValueError:
                pass

        else:
            # map display symbols back to Python operators
            py_op = {"×":"*", "÷":"/", "−":"-"}.get(label, label)
            self._expression += py_op
            self._result_var.set(self._expression)

    def _evaluate(self):
        if not self._expression:
            return
        try:
            result = eval(self._expression)          # safe: only digits & ops
            # Tidy up float display
            if isinstance(result, float):
                if result == int(result):
                    result = int(result)
                else:
                    result = round(result, 10)
            self._expr_var.set(self._expression + " =")
            self._expression = str(result)
            self._result_var.set(self._expression)
        except ZeroDivisionError:
            self._expr_var.set(self._expression)
            self._result_var.set("Error: ÷ 0")
            self._expression = ""
        except Exception:
            self._expr_var.set(self._expression)
            self._result_var.set("Error")
            self._expression = ""


if __name__ == "__main__":
    app = Calculator()
    app.mainloop()