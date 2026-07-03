"""
GUI Module for RhalenPass.

This module contains the `App` class, which is built using `customtkinter`.
It creates the main window and provides the graphical interface for the
user to configure password length, generate passwords, and copy them to the clipboard.
The design uses a dark mode with blue tones and gold accents as requested.
"""

import customtkinter as ctk
import pyperclip
from PIL import Image
import os
from .generator import PasswordGenerator

class App(ctk.CTk):
    """
    The main application window for RhalenPass.

    It inherits from `customtkinter.CTk` and constructs the modern user interface,
    handling interactions with the PasswordGenerator logic and clipboard.
    """

    def __init__(self):
        """
        Initializes the application window, sets up the theme, and creates all widgets.
        """
        super().__init__()

        # --- Theme and Styling Configuration ---
        # We use a dark appearance for a modern look.
        ctk.set_appearance_mode("dark")
        
        # We'll stick to a default color theme and override specific widget colors
        # to achieve the blue tones with gold details.
        ctk.set_default_color_theme("blue")

        # Define custom colors
        self.bg_color = "#1A202C"       # Deep blue/gray for background
        self.frame_color = "#2D3748"    # Slightly lighter blue/gray for frames
        self.gold_accent = "#D4AF37"    # Metallic gold for buttons and accents
        self.gold_hover = "#AA8C2C"     # Darker gold for hover states
        self.text_color = "#FFFFFF"     # White text for readability

        # --- Window Configuration ---
        self.title("RhalenPass")
        self.geometry("500x450")
        self.resizable(False, False)
        
        # We can configure the main window background if desired, but ctk uses frames mostly.
        self.configure(fg_color=self.bg_color)

        # Try to load icon if it exists
        import sys
        if hasattr(sys, '_MEIPASS'):
            base_path = sys._MEIPASS
        else:
            base_path = os.path.dirname(os.path.dirname(__file__))
            
        icon_path = os.path.join(base_path, "assets", "icon.ico")
        if os.path.exists(icon_path):
            self.iconbitmap(icon_path)

        # --- Layout and Widgets ---
        self._create_widgets()

    def _create_widgets(self):
        """
        Creates and places all the widgets (labels, entry, slider, buttons) within the main window.
        """
        # Main Frame to hold everything, giving it a nice rounded look and blue/grey color
        self.main_frame = ctk.CTkFrame(self, fg_color=self.frame_color, corner_radius=15)
        self.main_frame.pack(pady=20, padx=20, fill="both", expand=True)

        # Title Label
        self.title_label = ctk.CTkLabel(
            self.main_frame,
            text="RhalenPass",
            font=ctk.CTkFont(family="Helvetica", size=32, weight="bold"),
            text_color=self.gold_accent
        )
        self.title_label.pack(pady=(20, 10))

        # Subtitle Label
        self.subtitle_label = ctk.CTkLabel(
            self.main_frame,
            text="Secure Password Generator",
            font=ctk.CTkFont(family="Helvetica", size=14),
            text_color=self.text_color
        )
        self.subtitle_label.pack(pady=(0, 20))

        # Password Display Entry
        self.password_entry = ctk.CTkEntry(
            self.main_frame,
            width=350,
            height=40,
            font=ctk.CTkFont(family="Consolas", size=16),
            placeholder_text="Generated Password",
            justify="center",
            state="readonly"
        )
        self.password_entry.pack(pady=10)

        # Length Configuration Frame
        self.length_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        self.length_frame.pack(pady=15, fill="x", padx=40)

        # Length Label
        self.length_label = ctk.CTkLabel(
            self.length_frame,
            text="Length: ",
            font=ctk.CTkFont(size=14),
            text_color=self.text_color
        )
        self.length_label.pack(side="left")

        # Length Value Variable
        self.length_var = ctk.IntVar(value=16)

        # Length Entry Box
        self.length_entry = ctk.CTkEntry(
            self.length_frame,
            width=50,
            textvariable=self.length_var,
            justify="center",
            font=ctk.CTkFont(size=14)
        )
        self.length_entry.pack(side="left", padx=(0, 10))
        # Bind the entry to update the slider when user types and presses enter or leaves focus
        self.length_entry.bind("<KeyRelease>", self._on_entry_change)

        # Length Slider
        self.length_slider = ctk.CTkSlider(
            self.length_frame,
            from_=4,
            to=128,
            number_of_steps=124,
            variable=self.length_var,
            command=self._on_slider_change,
            progress_color=self.gold_accent,
            button_color=self.gold_accent,
            button_hover_color=self.gold_hover
        )
        self.length_slider.pack(side="left", fill="x", expand=True)

        # Buttons Frame
        self.buttons_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        self.buttons_frame.pack(pady=30)

        # Generate Button
        self.generate_btn = ctk.CTkButton(
            self.buttons_frame,
            text="Generate",
            font=ctk.CTkFont(size=16, weight="bold"),
            fg_color=self.gold_accent,
            hover_color=self.gold_hover,
            text_color="#000000",
            width=140,
            height=40,
            command=self.generate_password
        )
        self.generate_btn.pack(side="left", padx=10)

        # Copy Button
        self.copy_btn = ctk.CTkButton(
            self.buttons_frame,
            text="Copy",
            font=ctk.CTkFont(size=16, weight="bold"),
            fg_color=self.gold_accent,
            hover_color=self.gold_hover,
            text_color="#000000",
            width=140,
            height=40,
            command=self.copy_password
        )
        self.copy_btn.pack(side="left", padx=10)

    def _on_slider_change(self, value):
        """
        Callback for when the slider value changes. Ensures the entry box stays synchronized.

        Args:
            value (float): The current value of the slider.
        """
        # The slider passes a float, but we want an integer for length
        int_val = int(value)
        self.length_var.set(int_val)

    def _on_entry_change(self, event):
        """
        Callback for when the entry box is modified manually.
        Ensures the value is valid and updates the slider.

        Args:
            event: The Tkinter event object.
        """
        try:
            val = self.length_var.get()
            if val < 4:
                self.length_var.set(4)
                self.length_slider.set(4)
            elif val > 128:
                self.length_var.set(128)
                self.length_slider.set(128)
            else:
                self.length_slider.set(val)
        except Exception:
            # If the user typed invalid characters, don't crash, just ignore until valid
            pass

    def generate_password(self):
        """
        Handles the generate button click event.
        Reads the desired length, calls the PasswordGenerator, and updates the UI.
        """
        try:
            length = self.length_var.get()
            # Failsafe in case entry has invalid value that bypassed event handling
            if length < 4:
                length = 4
                self.length_var.set(4)
            
            generator = PasswordGenerator(length=length)
            pwd = generator.generate()

            # Enable entry temporarily to insert text
            self.password_entry.configure(state="normal")
            self.password_entry.delete(0, 'end')
            self.password_entry.insert(0, pwd)
            self.password_entry.configure(state="readonly")
        except Exception as e:
            print(f"Error generating password: {e}")

    def copy_password(self):
        """
        Handles the copy button click event.
        Copies the currently displayed password to the system clipboard.
        """
        pwd = self.password_entry.get()
        if pwd:
            pyperclip.copy(pwd)
