"""
Modern Desktop Calculator Prototype in Python.

This script uses CustomTkinter to deliver a high-fidelity, modern desktop GUI,
and includes a seamless, beautiful fallback to standard Tkinter in case the
customtkinter package is not installed.

Installation:
    To run this application with high-fidelity CustomTkinter styling, install via pip:
        pip install customtkinter
"""

import sys
import re

try:
    import customtkinter as ctk
    HAS_CTK = True
except ImportError:
    import tkinter as tk
    HAS_CTK = False

# Print helpful installation instructions if CustomTkinter is missing
if not HAS_CTK:
    print("*" * 80)
    print("Notice: 'customtkinter' is not installed in your current Python environment.")
    print("The calculator will run using standard 'tkinter' with customized modern flat styling.")
    print("To unlock the high-fidelity interface with native rounded corners and animations, run:")
    print("    pip install customtkinter")
    print("*" * 80)


class ModernCalculatorPrototype:
    """A high-fidelity modern calculator prototype supporting desktop themes and keyboard input."""

    def __init__(self) -> None:
        """Initialize the main calculator application window and layout."""
        if HAS_CTK:
            ctk.set_appearance_mode("dark")
            ctk.set_default_color_theme("blue")
            self.root = ctk.CTk()
            self.root.title("Modern Calculator Prototype")
            self.root.configure(fg_color="#1e1e2e")  # Catppuccin Mocha Base
        else:
            self.root = tk.Tk()
            self.root.title("Modern Calculator Prototype (Classic Fallback)")
            self.root.configure(bg="#1e1e2e")

        self.root.geometry("360x520")
        self.root.minsize(320, 460)

        # Calculator State
        self.current_expr = ""
        self.history_expr = ""
        self.should_clear_on_input = False

        # Build UI
        self.setup_ui()

        # Keyboard Event Binding
        self.root.bind("<KeyPress>", self.on_key_press)

    def setup_ui(self) -> None:
        """Construct the responsive grid of labels and buttons."""
        # Top Display Section (Dual-line)
        if HAS_CTK:
            display_frame = ctk.CTkFrame(self.root, fg_color="#11111b", corner_radius=12)
            display_frame.pack(fill="x", padx=16, pady=(16, 8))

            self.history_label = ctk.CTkLabel(
                display_frame,
                text="",
                font=("Segoe UI", 14),
                text_color="#a6adc8",  # Catppuccin Subtext0
                anchor="e"
            )
            self.history_label.pack(fill="x", padx=16, pady=(10, 2))

            self.display_label = ctk.CTkLabel(
                display_frame,
                text="0",
                font=("Segoe UI", 32, "bold"),
                text_color="#cdd6f4",  # Catppuccin Text
                anchor="e"
            )
            self.display_label.pack(fill="x", padx=16, pady=(2, 12))

            # Buttons Frame
            self.buttons_frame = ctk.CTkFrame(self.root, fg_color="transparent")
            self.buttons_frame.pack(fill="both", expand=True, padx=12, pady=(4, 16))
        else:
            display_frame = tk.Frame(self.root, bg="#11111b", padx=16, pady=12)
            display_frame.pack(fill="x", padx=16, pady=(16, 8))

            self.history_label = tk.Label(
                display_frame,
                text="",
                font=("Segoe UI", 14),
                bg="#11111b",
                fg="#a6adc8",
                anchor="e"
            )
            self.history_label.pack(fill="x", pady=(2, 2))

            self.display_label = tk.Label(
                display_frame,
                text="0",
                font=("Segoe UI", 30, "bold"),
                bg="#11111b",
                fg="#cdd6f4",
                anchor="e"
            )
            self.display_label.pack(fill="x", pady=(2, 2))

            # Buttons Frame
            self.buttons_frame = tk.Frame(self.root, bg="#1e1e2e")
            self.buttons_frame.pack(fill="both", expand=True, padx=12, pady=(4, 16))

        # 5x4 Grid Definition
        button_layout = [
            ("AC", 0, 0), ("+/-", 0, 1), ("⌫", 0, 2), ("÷", 0, 3),
            ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("×", 1, 3),
            ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("-", 2, 3),
            ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("+", 3, 3),
            ("0", 4, 0), (".", 4, 1), ("%", 4, 2), ("=", 4, 3)
        ]

        # Configure responsive grid sizing
        for col in range(4):
            self.buttons_frame.columnconfigure(col, weight=1)
        for row in range(5):
            self.buttons_frame.rowconfigure(row, weight=1)

        # Build buttons
        for text, row, col in button_layout:
            self.create_grid_button(text, row, col)

    def create_grid_button(self, text: str, row: int, col: int) -> None:
        """Create a styled button and attach appropriate commands.

        Args:
            text: The text to show on the button face.
            row: Grid row position.
            col: Grid column position.
        """
        # Command assignment
        if text == "AC":
            command = self.clear_all
        elif text == "⌫":
            command = self.backspace
        elif text == "+/-":
            command = self.negate
        elif text == "=":
            command = self.calculate
        else:
            command = lambda: self.append_char(text)

        # Style colors (Catppuccin theme matching)
        if text in "0123456789.":
            bg_color = "#313244"      # Surface0
            fg_color = "#cdd6f4"      # Text
            hover_color = "#45475a"   # Surface1
        elif text in ["AC", "+/-", "⌫", "%"]:
            bg_color = "#585b70"      # Overlay0
            fg_color = "#cdd6f4"      # Text
            hover_color = "#6c7086"   # Overlay1
        elif text == "=":
            bg_color = "#a6e3a1"      # Green
            fg_color = "#11111b"      # Crust
            hover_color = "#94e2d5"   # Teal
        else:  # Operators (+, -, ×, ÷)
            bg_color = "#fab387"      # Peach
            fg_color = "#11111b"      # Crust
            hover_color = "#f9e2af"   # Yellow

        if HAS_CTK:
            btn = ctk.CTkButton(
                self.buttons_frame,
                text=text,
                font=("Segoe UI", 18, "bold"),
                fg_color=bg_color,
                text_color=fg_color,
                hover_color=hover_color,
                corner_radius=10,
                command=command
            )
            btn.grid(row=row, column=col, sticky="nsew", padx=4, pady=4)
        else:
            btn = tk.Button(
                self.buttons_frame,
                text=text,
                font=("Segoe UI", 16, "bold"),
                bg=bg_color,
                fg=fg_color,
                activebackground=hover_color,
                activeforeground=fg_color if bg_color != "#fab387" and bg_color != "#a6e3a1" else "#11111b",
                bd=0,
                relief="flat",
                command=command
            )
            btn.grid(row=row, column=col, sticky="nsew", padx=4, pady=4)

            # Bind hover states manually for standard Tkinter buttons
            btn.bind("<Enter>", lambda event, b=btn, hc=hover_color: b.config(bg=hc))
            btn.bind("<Leave>", lambda event, b=btn, bc=bg_color: b.config(bg=bc))

    def append_char(self, char: str) -> None:
        """Append a number or operator symbol to the expression.

        Args:
            char: The character string to append.
        """
        # Clear error displays on new input
        if self.current_expr in ("Cannot divide by zero", "Invalid Input"):
            self.current_expr = ""
            self.should_clear_on_input = False

        if self.should_clear_on_input:
            if char in "0123456789.":
                self.current_expr = ""
                self.history_expr = ""
            else:
                self.history_expr = ""
            self.should_clear_on_input = False

        # Prevent double operators
        if char in "+-×÷" and self.current_expr and self.current_expr[-1] in "+-×÷":
            self.current_expr = self.current_expr[:-1] + char
            self.update_display()
            return

        self.current_expr += char
        self.update_display()

    def backspace(self) -> None:
        """Delete the last character from the input."""
        if self.current_expr in ("Cannot divide by zero", "Invalid Input"):
            self.current_expr = ""
        else:
            self.current_expr = self.current_expr[:-1]
        self.update_display()

    def clear_all(self) -> None:
        """Clear both active expression and calculation history."""
        self.current_expr = ""
        self.history_expr = ""
        self.update_display()

    def negate(self) -> None:
        """Flip the sign of the trailing number in the expression."""
        if self.current_expr in ("Cannot divide by zero", "Invalid Input"):
            self.current_expr = ""
            self.update_display()
            return

        if not self.current_expr:
            return

        # Regular expression matches trailing real number
        match = re.search(r"(\d+\.?\d*)$", self.current_expr)
        if match:
            num_str = match.group(1)
            start_idx = match.start(1)

            # Modify signs safely depending on the operator immediately preceding it
            if start_idx > 0 and self.current_expr[start_idx-1] == "-":
                if start_idx - 1 == 0 or self.current_expr[start_idx-2] in "+-×÷":
                    self.current_expr = self.current_expr[:start_idx-1] + num_str
                else:
                    self.current_expr = self.current_expr[:start_idx-1] + "+" + num_str
            elif start_idx > 0 and self.current_expr[start_idx-1] == "+":
                self.current_expr = self.current_expr[:start_idx-1] + "-" + num_str
            else:
                self.current_expr = self.current_expr[:start_idx] + "-" + num_str

        self.update_display()

    def calculate(self) -> None:
        """Safely evaluate the math formula and display results."""
        if not self.current_expr:
            return

        try:
            # Map visual operators to Python evaluation operators
            eval_str = self.current_expr.replace("×", "*").replace("÷", "/")
            
            # Handle percentage conversion before evaluating
            # Replace e.g., "50%" with "(50/100)"
            eval_str = re.sub(r"(\d+\.?\d*)%", r"(\1/100)", eval_str)

            # Strictly sanitize symbols for sandboxed safety
            sanitized = "".join(c for c in eval_str if c in "0123456789+-*/.%()")
            if not sanitized:
                raise ValueError("Invalid Input")

            # Evaluate arithmetic cleanly
            result = eval(sanitized, {"__builtins__": None}, {})

            # Format real numbers smoothly to fit screen beautifully
            formatted = self.format_result(float(result))

            self.history_expr = f"{self.current_expr} ="
            self.current_expr = formatted
            self.should_clear_on_input = True
        except ZeroDivisionError:
            self.history_expr = f"{self.current_expr} ="
            self.current_expr = "Cannot divide by zero"
            self.should_clear_on_input = True
        except Exception:
            self.history_expr = ""
            self.current_expr = "Invalid Input"
            self.should_clear_on_input = True

        self.update_display()

    def format_result(self, val: float) -> str:
        """Format the floating point outputs beautifully."""
        if val.is_integer():
            return str(int(val))
        # Keep up to 10 significant digits, converting to scientific notation if needed
        return f"{val:.10g}"

    def update_display(self) -> None:
        """Refresh display labels with the latest state."""
        hist_text = self.history_expr
        disp_text = self.current_expr or "0"

        if HAS_CTK:
            self.history_label.configure(text=hist_text)
            self.display_label.configure(text=disp_text)
        else:
            self.history_label.config(text=hist_text)
            self.display_label.config(text=disp_text)

    def on_key_press(self, event) -> None:
        """Handle physical keyboard presses for seamless rapid typing."""
        char = event.char
        keysym = event.keysym

        # Core math character captures
        if char in "0123456789.%":
            self.append_char(char)
        elif char == "+":
            self.append_char("+")
        elif char == "-":
            self.append_char("-")
        elif char in ["*", "x", "X"]:
            self.append_char("×")
        elif char == "/":
            self.append_char("÷")
        elif keysym in ("Return", "KP_Enter") or char == "=":
            self.calculate()
        elif keysym == "BackSpace":
            self.backspace()
        elif keysym == "Escape":
            self.clear_all()

    def run(self) -> None:
        """Start the application loop."""
        self.root.mainloop()


if __name__ == "__main__":
    app = ModernCalculatorPrototype()
    app.run()
