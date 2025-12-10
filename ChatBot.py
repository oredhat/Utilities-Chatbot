import tkinter as tk
from tkinter import scrolledtext
import subprocess
import os

class ChatbotApp:
    def __init__(self, root):
        self.root = root
        self.root.title("COBRA: Chatbuddy")
        self.root.geometry("700x600")
        self.root.config(bg="#1a1a1a")

        # Full paths to your apps (with quotes to handle spaces)
        self.apps = {
            'packet tracer': r'"C:\Program Files\Cisco Packet Tracer 8.2.2\bin\PacketTracer.exe"',
            'wireshark': r'"C:\Program Files\Wireshark\Wireshark.exe"',
            'powershell': r'"C:\Users\ORedHat\AppData\Roaming\Microsoft\Windows\Start Menu\Programs\Windows PowerShell\Windows PowerShell.lnk"',
            'virtualbox': r'"C:\Program Files\Oracle\VirtualBox\VirtualBox.exe"',
            'snipping': 'SnippingTool.exe',
            'settings': 'start ms-settings:',
            'taskmanager': 'taskmgr.exe'
        }

        # Friendly names shown to the user
        self.display_names = {
            'packet tracer': 'Cisco Packet Tracer',
            'wireshark': 'Wireshark',
            'powershell': 'Windows PowerShell',
            'virtualbox': 'Oracle VirtualBox',
            'snipping': 'Snipping Tool',
            'settings': 'Windows Settings',
            'taskmanager': 'Task Manager'
        }

        self.create_interface()
        self.show_welcome()

    def create_interface(self):
        # Header
        header = tk.Frame(self.root, bg="#1a1a1a")
        header.pack(fill=tk.X, pady=(20, 10))
        title = tk.Label(header, text="COBRA: Chatbuddy", font=("Aptos", 22, "bold"), bg="#1a1a1a", fg="white")
        title.pack()
        subtitle = tk.Label(header, text="Your friendly Windows assistant", font=("Aptos", 10), bg="#1a1a1a", fg="#888888")
        subtitle.pack()

        # Chat area
        chat_frame = tk.Frame(self.root, bg="#1a1a1a")
        chat_frame.pack(padx=30, pady=20, fill=tk.BOTH, expand=True)
        self.conversation_box = scrolledtext.ScrolledText(
            chat_frame, wrap=tk.WORD, width=75, height=20, state=tk.DISABLED,
            font=("Aptos", 11), bg="#2b2b2b", fg="white", relief=tk.FLAT, padx=15, pady=15,
            insertbackground="white"
        )
        self.conversation_box.pack(fill=tk.BOTH, expand=True)

        # Input area
        bottom_section = tk.Frame(self.root, bg="#1a1a1a")
        bottom_section.pack(padx=30, pady=(0, 30), fill=tk.X)

        # Fixed color: #2b2b2b2 → #2b2b2b
        input_container = tk.Frame(bottom_section, bg="#2b2b2b")
        input_container.pack(fill=tk.X)

        self.message_box = tk.Entry(
            input_container, font=("Aptos", 12), bg="#2b2b2b", fg="white",
            relief=tk.FLAT, insertbackground="white", borderwidth=0
        )
        self.message_box.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=15, pady=12)
        self.message_box.bind("<Return>", self.handle_enter_key)

        send_btn = tk.Button(
            input_container, text="Send", command=self.handle_send,
            bg="#ff3b3b", fg="white", font=("Aptos", 11, "bold"), width=10,
            relief=tk.FLAT, cursor="hand2", borderwidth=0,
            activebackground="#e63333", activeforeground="white"
        )
        send_btn.pack(side=tk.RIGHT, padx=10, pady=8)

        self.message_box.focus()

    def show_welcome(self):
        greeting = """Hey there!

I'm your App Launcher Buddy! I can quickly open:

• Cisco Packet Tracer
• Wireshark
• Windows PowerShell
• Oracle VirtualBox
• Snipping Tool
• Windows Settings
• Task Manager

Just type something like:
"open packet tracer" | "launch wireshark" | "start powershell" | "open virtualbox"

You can also use shortcuts: pt, vb, ps, etc.

Type 'bye' or 'exit' when you want to close me.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""
        self.write_message(greeting, "buddy")

    def write_message(self, text, sender=""):
        self.conversation_box.config(state=tk.NORMAL)
        if sender == "buddy":
            self.conversation_box.insert(tk.END, text + "\n", "buddy")
        elif sender == "user":
            self.conversation_box.insert(tk.END, "You: " + text + "\n\n", "user")
        else:
            self.conversation_box.insert(tk.END, text + "\n")
        self.conversation_box.tag_config("buddy", foreground="#ffffff")
        self.conversation_box.tag_config("user", foreground="#aaaaaa")
        self.conversation_box.see(tk.END)
        self.conversation_box.config(state=tk.DISABLED)

    def handle_enter_key(self, event):
        self.handle_send()

    def handle_send(self):
        user_message = self.message_box.get().strip()
        if not user_message:
            return
        self.write_message(user_message, "user")
        self.message_box.delete(0, tk.END)
        self.understand_message(user_message)

    def understand_message(self, message):
        msg = message.lower()

        if msg in ['quit', 'exit', 'bye', 'goodbye', 'close']:
            self.write_message("Buddy: See ya later! Have a great day!", "buddy")
            self.root.after(1500, self.close_app)
            return

        if self.check_for_launch_words(msg):
            self.try_opening_app(msg)
        elif self.check_for_greeting(msg):
            self.write_message("Buddy: Hey! What would you like to open?", "buddy")
        elif 'help' in msg or 'what' in msg:
            apps = ', '.join(self.display_names.values())
            self.write_message(f"Buddy: I can open:\n{apps}\n\nJust say the name!", "buddy")
        else:
            self.write_message("Buddy: Hmm, not sure what you mean. Try 'open wireshark' or 'launch packet tracer' :)", "buddy")

    def check_for_launch_words(self, text):
        triggers = ['open', 'launch', 'start', 'run', 'load', 'show', 'packet', 'wireshark', 'powershell', 'virtualbox', 'snipping', 'settings', 'task']
        return any(word in text for word in triggers)

    def check_for_greeting(self, text):
        return any(g in text for g in ['hi', 'hello', 'hey', 'sup', 'yo'])

    def try_opening_app(self, message):
        words = message.split()
        found = False

        for word in words:
            w = word.strip(',.!?').lower()

            # Direct matches
            if w in self.apps:
                self.open_application(w)
                found = True
                break

            # Friendly aliases
            if w in ['pt', 'cisco', 'tracer', 'packettracer']:
                self.open_application('packet tracer')
                found = True
                break
            if w in ['vb', 'virtualbox', 'virtual']:
                self.open_application('virtualbox')
                found = True
                break
            if w in ['ps', 'powershell', 'power']:
                self.open_application('powershell')
                found = True
                break

        if not found:
            apps = ', '.join(self.display_names.values())
            self.write_message(f"Buddy: Didn't catch that! I know:\n{apps}", "buddy")

    def open_application(self, key):
        try:
            cmd = self.apps[key]
            # Prevents console window flash + works with .lnk shortcuts
            startupinfo = subprocess.STARTUPINFO()
            startupinfo.dwFlags |= subprocess.STARTF_USESHOWWINDOW
            subprocess.Popen(cmd, shell=True, startupinfo=startupinfo)

            nice_name = self.display_names.get(key, key.title())
            self.write_message(f"Buddy: Opening {nice_name} right now!", "buddy")
        except Exception as e:
            self.write_message(f"Buddy: Oops! Couldn't open {key}: {str(e)}", "buddy")

    def close_app(self):
        self.root.destroy()


if __name__ == "__main__":
    window = tk.Tk()
    app = ChatbotApp(window)
    window.mainloop()