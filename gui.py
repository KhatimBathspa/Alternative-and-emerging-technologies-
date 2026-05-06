import tkinter as tk
import customtkinter as ctk
import threading
import time
import os

from backend import get_response

# Configure CustomTkinter
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

# Theme Colors (Professional, HighStakes)
DEEP_BLACK   = "#121212"
GYM_BUBBLE   = "#1F1F1F"
USER_BUBBLE  = "#BC0000"
ACCENT_RED   = "#FF0000"
HOVER_RED    = "#CC0000"
WHITE        = "#FFFFFF"
GRAY_LIGHT   = "#A1A1AA"
GRAY_MID     = "#27272A"

# Mapping to components
BG_MAIN      = DEEP_BLACK
BG_PANEL     = DEEP_BLACK
BG_INPUT     = DEEP_BLACK
BG_HEADER    = DEEP_BLACK

class SouthpawApp:
    def __init__(self):
        self.root = ctk.CTk()
        # Branding Updated
        self.root.title("SOUTHPAW  |  Southpaw Boxing Gym")
        
        #  FIXED DIMENSIONS (WIDER) 
        self.root.geometry("480x800")
        self.root.resizable(False, False)
        self.root.configure(fg_color=BG_MAIN)

        try:
            icon_path = os.path.join(os.path.dirname(__file__), "icon.ico")
            self.root.iconbitmap(icon_path)
        except Exception:
            pass

        #  NEW MASTER CONTAINER FOR COMPLETE BORDER 
        # Wraps the entire app in a perfect continuous red border
        self.app_frame = ctk.CTkFrame(
            self.root, 
            fg_color=BG_MAIN, 
            corner_radius=0, 
            border_width=3, 
            border_color=ACCENT_RED
        )
        self.app_frame.pack(fill=tk.BOTH, expand=True)

        self.state = {}
        self._request_id = 0

        self._build_fonts()

        self._build_header()
        self._build_input_area()
        self._build_quick_actions()
        self._build_chat_area()

        self.root.bind("<Return>",  self._on_send)
        self.root.bind("<KP_Enter>",self._on_send)
        
        self.root.after(100, lambda: self.input_field.focus_set())
        self.root.after(400, self._send_greeting)

    def _build_fonts(self):
        base_font = "Segoe UI"
        
        self.font_header_title  = ctk.CTkFont(family=base_font, size=22, weight="bold")
        self.font_header_sub    = ctk.CTkFont(family=base_font, size=11, weight="normal")
        self.font_chat_body     = ctk.CTkFont(family=base_font, size=14, weight="normal")
        self.font_label_bold    = ctk.CTkFont(family=base_font, size=12, weight="bold")
        self.font_timestamp     = ctk.CTkFont(family=base_font, size=11, weight="normal")
        self.font_input         = ctk.CTkFont(family=base_font, size=14, weight="normal")
        self.font_btn           = ctk.CTkFont(family=base_font, size=12, weight="bold")
        self.font_hint          = ctk.CTkFont(family=base_font, size=12, weight="bold")

    def _build_header(self):
        # Attached to self.app_frame
        header_frame = ctk.CTkFrame(self.app_frame, fg_color=BG_HEADER, corner_radius=0, height=80)
        header_frame.pack(fill=tk.X, side=tk.TOP)
        header_frame.pack_propagate(False)

        logo_lbl = ctk.CTkLabel(
            header_frame, text="🥊",
            text_color=ACCENT_RED,
            font=ctk.CTkFont(size=34)
        )
        logo_lbl.pack(side=tk.LEFT, padx=(16, 10))

        text_frame = ctk.CTkFrame(header_frame, fg_color=BG_HEADER)
        text_frame.pack(side=tk.LEFT, fill=tk.Y, pady=16)

        ctk.CTkLabel(
            text_frame, text="SOUTHPAW",
            text_color=WHITE,
            font=self.font_header_title
        ).pack(anchor="w", pady=(0, 2))

        ctk.CTkLabel(
            text_frame, text="Virtual Assistant",
            text_color=GRAY_LIGHT,
            font=self.font_header_sub
        ).pack(anchor="w")

        clear_btn = ctk.CTkButton(
            header_frame, text="🗑 CLEAR",
            fg_color=ACCENT_RED, hover_color=HOVER_RED, text_color=WHITE,
            font=self.font_btn, corner_radius=6, cursor="hand2",
            width=90, height=36,
            command=self._clear_chat
        )
        clear_btn.pack(side=tk.RIGHT, padx=15, pady=20)

        # The clean horizontal separator connecting flawlessly to the outer borders
        sep = ctk.CTkFrame(self.app_frame, fg_color=ACCENT_RED, corner_radius=0, height=2)
        sep.pack(fill=tk.X, side=tk.TOP)

    def _build_input_area(self):
        input_container = ctk.CTkFrame(self.app_frame, fg_color=BG_INPUT, corner_radius=0)
        input_container.pack(fill=tk.X, side=tk.BOTTOM)

        row = ctk.CTkFrame(input_container, fg_color=BG_INPUT)
        row.pack(fill=tk.X, padx=14, pady=16)

        self.input_field = ctk.CTkEntry(
            row,
            placeholder_text="Message...",
            fg_color=BG_MAIN,
            text_color=WHITE,
            placeholder_text_color=GRAY_LIGHT,
            font=self.font_input,
            border_width=1,
            border_color=GRAY_MID,
            corner_radius=8,
            height=48
        )
        self.input_field.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))

        self.send_btn = ctk.CTkButton(
            row,
            text="SEND ▶",
            command=self._on_send,
            fg_color=ACCENT_RED,
            hover_color=HOVER_RED,
            text_color=WHITE,
            font=self.font_btn,
            corner_radius=8,
            width=90, height=48,
            cursor="hand2",
        )
        self.send_btn.pack(side=tk.RIGHT)

    def _build_quick_actions(self):
        action_container = ctk.CTkFrame(self.app_frame, fg_color=BG_MAIN, corner_radius=0)
        action_container.pack(fill=tk.X, side=tk.BOTTOM)
        
        center_frame = ctk.CTkFrame(action_container, fg_color=BG_MAIN)
        center_frame.pack(anchor="center", pady=14)
        
        row1 = ctk.CTkFrame(center_frame, fg_color=BG_MAIN)
        row1.pack(pady=(0, 6))
        row2 = ctk.CTkFrame(center_frame, fg_color=BG_MAIN)
        row2.pack()
        
        prompts_r1 = ["Daily Workout", "Boxing Trivia", "BMR Calculator"]
        prompts_r2 = ["Gym Pricing", "Book a Class", "Basic Punches"]
        
        for p in prompts_r1:
            btn = ctk.CTkButton(
                row1, text=p, fg_color=GRAY_MID, hover_color=ACCENT_RED,
                text_color=WHITE, font=self.font_hint, corner_radius=16,
                height=32, cursor="hand2", command=lambda text=p: self._on_send_quick(text)
            )
            btn.pack(side=tk.LEFT, padx=4)

        for p in prompts_r2:
            btn = ctk.CTkButton(
                row2, text=p, fg_color=GRAY_MID, hover_color=ACCENT_RED,
                text_color=WHITE, font=self.font_hint, corner_radius=16,
                height=32, cursor="hand2", command=lambda text=p: self._on_send_quick(text)
            )
            btn.pack(side=tk.LEFT, padx=4)
            
        sep = ctk.CTkFrame(self.app_frame, fg_color=GRAY_MID, corner_radius=0, height=1)
        sep.pack(fill=tk.X, side=tk.BOTTOM)

    def _build_chat_area(self):
        self.chat_scroll = ctk.CTkScrollableFrame(
            self.app_frame,
            fg_color=BG_PANEL,
            corner_radius=0
        )
        self.chat_scroll.pack(fill=tk.BOTH, expand=True, padx=0, pady=0)

    def _scroll_to_bottom(self):
        self.chat_scroll.update_idletasks()
        self.chat_scroll._parent_canvas.yview_moveto(1.0)

    def _add_bubble(self, message: str, is_user: bool):
        container = ctk.CTkFrame(self.chat_scroll, fg_color="transparent")
        container.pack(fill=tk.X, padx=15, pady=8)

        inner = ctk.CTkFrame(container, fg_color="transparent")
        inner.pack(side=tk.RIGHT if is_user else tk.LEFT)

        name = "You" if is_user else "Southpaw Assistant"
        ts = self._get_timestamp()
        
        meta_frame = ctk.CTkFrame(inner, fg_color="transparent")
        meta_frame.pack(fill=tk.X, pady=(0, 4))
        
        if is_user:
            ts_lbl = ctk.CTkLabel(meta_frame, text=ts, text_color=GRAY_LIGHT, font=self.font_timestamp)
            ts_lbl.pack(side=tk.LEFT, padx=(0, 8))
            name_lbl = ctk.CTkLabel(meta_frame, text=name, text_color=GRAY_LIGHT, font=self.font_label_bold)
            name_lbl.pack(side=tk.LEFT)
        else:
            name_lbl = ctk.CTkLabel(meta_frame, text=name, text_color=ACCENT_RED, font=self.font_label_bold)
            name_lbl.pack(side=tk.LEFT)
            ts_lbl = ctk.CTkLabel(meta_frame, text=ts, text_color=GRAY_LIGHT, font=self.font_timestamp)
            ts_lbl.pack(side=tk.LEFT, padx=(8, 0))

        bubble_color = USER_BUBBLE if is_user else GYM_BUBBLE
        bubble = ctk.CTkFrame(inner, fg_color=bubble_color, corner_radius=12)
        bubble.pack(anchor="e" if is_user else "w")

        lbl = ctk.CTkLabel(
            bubble, text=message, text_color=WHITE,
            font=self.font_chat_body, justify="left",
            wraplength=330 
        )
        lbl.pack(padx=16, pady=12, anchor="w")

        self._scroll_to_bottom()

    def _display_bot_message(self, message: str):
        self._add_bubble(message, is_user=False)

    def _display_user_message(self, message: str):
        self._add_bubble(message, is_user=True)

    def _show_thinking(self):
        self.thinking_container = ctk.CTkFrame(self.chat_scroll, fg_color="transparent")
        self.thinking_container.pack(fill=tk.X, padx=15, pady=8)
        
        lbl = ctk.CTkLabel(
            self.thinking_container, text="Thinking...", 
            text_color=GRAY_LIGHT, 
            font=ctk.CTkFont(family="Segoe UI", size=13, slant="italic")
        )
        lbl.pack(side=tk.LEFT, padx=16)
        self._scroll_to_bottom()

    def _remove_thinking(self):
        if hasattr(self, 'thinking_container') and self.thinking_container is not None:
            self.thinking_container.destroy()
            self.thinking_container = None

    def _clear_chat(self):
        self._request_id += 1
        for widget in self.chat_scroll.winfo_children():
            widget.destroy()
        self.state = {}
        if hasattr(self, 'thinking_container'):
            self.thinking_container = None
        self._send_greeting()

    def _send_greeting(self):
        reply, self.state = get_response("hello", self.state)
        self._display_bot_message(reply)

    def _on_send_quick(self, text):
        self._display_user_message(text)
        self._trigger_backend(text)

    def _on_send(self, event=None):
        user_text = self.input_field.get().strip()
        if not user_text:
            return

        self.input_field.delete(0, "end")
        self._display_user_message(user_text)
        self._trigger_backend(user_text)

    def _trigger_backend(self, text):
        self.send_btn.configure(state="disabled", fg_color=GRAY_MID, text="...")
        self._show_thinking()
        
        self._request_id += 1
        req_id = self._request_id

        thread = threading.Thread(
            target=self._process_response,
            args=(text, req_id),
            daemon=True
        )
        thread.start()

    def _process_response(self, user_text: str, req_id: int):
        try:
            reply, new_state = get_response(user_text, self.state)
        except Exception as e:
            reply     = f"⚠️  Unexpected error:\n{str(e)}"
            new_state = self.state

        self.root.after(0, self._on_response_ready, reply, new_state, req_id)

    def _on_response_ready(self, reply: str, new_state: dict, req_id: int):
        if req_id != self._request_id:
            return

        self.state = new_state
        self._remove_thinking()
        self._display_bot_message(reply)

        self.send_btn.configure(state="normal", fg_color=ACCENT_RED, text="SEND ▶")
        self.input_field.focus_set()

    def _get_timestamp(self) -> str:
        import datetime
        return datetime.datetime.now().strftime("%I:%M %p")

    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = SouthpawApp()
    app.run()