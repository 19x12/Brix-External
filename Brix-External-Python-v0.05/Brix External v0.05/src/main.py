import tkinter as tk
from tkinter import scrolledtext
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'api'))
import api

class SimpleEditor:
    def __init__(self):
        self.win = tk.Tk()
        self.win.title("Brix External - v0.05 Control Panel")
        self.win.geometry("700x560")
        self.win.resizable(False, False)
        self.win.configure(bg="#1e1e1e")
        
        self.pm = None
        self.funcs = None
        
        control_frame = tk.Frame(self.win, bg="#1e1e1e")
        control_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        btn_style = {
            "bg": "#2d2d2d",
            "fg": "#cccccc",
            "font": ("Consolas", 10),
            "relief": "flat",
            "width": 18,
            "height": 2
        }
        
        # Grid met functies + nieuwe Fling & Double Jump knoppen
        tk.Button(control_frame, text="Fullbright", command=self.run_fullbright, **btn_style).grid(row=0, column=0, padx=5, pady=5)
        tk.Button(control_frame, text="Noclip ON", command=lambda: self.run_noclip(True), **btn_style).grid(row=0, column=1, padx=5, pady=5)
        tk.Button(control_frame, text="Noclip OFF", command=lambda: self.run_noclip(False), **btn_style).grid(row=0, column=2, padx=5, pady=5)
        
        tk.Button(control_frame, text="Get Health", command=self.run_gethealth, **btn_style).grid(row=1, column=0, padx=5, pady=5)
        tk.Button(control_frame, text="Get Position", command=self.run_getpos, **btn_style).grid(row=1, column=1, padx=5, pady=5)
        tk.Button(control_frame, text="User ID", command=self.run_userid, **btn_style).grid(row=1, column=2, padx=5, pady=5)
        
        tk.Button(control_frame, text="Account Age", command=self.run_accountage, **btn_style).grid(row=2, column=0, padx=5, pady=5)
        tk.Button(control_frame, text="Fling - patched", command=self.run_fling, bg="#4a2e18", fg="#ffcc99", font=("Consolas", 10), relief="flat", width=18, height=2).grid(row=2, column=1, padx=5, pady=5)
        tk.Button(control_frame, text="Clear Console", command=self.clear_console, **btn_style).grid(row=2, column=2, padx=5, pady=5)

        tk.Button(control_frame, text="Bunny Jump ON", command=lambda: self.run_double_jump(True), **btn_style).grid(row=3, column=0, padx=5, pady=5)
        tk.Button(control_frame, text="Bunny Jump OFF", command=lambda: self.run_double_jump(False), **btn_style).grid(row=3, column=1, padx=5, pady=5)
        tk.Button(control_frame, text="Kill Roblox", command=self.kill_roblox, bg="#3d1e1e", fg="#ff8888", font=("Consolas", 10), relief="flat", width=18, height=2).grid(row=3, column=2, padx=5, pady=5)

        # Invoer velden frame (Speed, FOV, Gravity)
        input_frame = tk.Frame(self.win, bg="#1e1e1e")
        input_frame.pack(fill="x", padx=10, pady=5)

        entry_style = {"bg": "#2d2d2d", "fg": "#ffffff", "insertbackground": "#ffffff", "font": ("Consolas", 10), "relief": "flat"}
        
        # Speed
        tk.Label(input_frame, text="Speed:", bg="#1e1e1e", fg="#cccccc", font=("Consolas", 10)).grid(row=0, column=0, sticky="w", padx=5)
        self.speed_entry = tk.Entry(input_frame, width=10, **entry_style)
        self.speed_entry.grid(row=0, column=1, padx=5)
        self.speed_entry.insert(0, "16")
        tk.Button(input_frame, text="Set Speed", command=self.run_speed, bg="#2d2d2d", fg="#cccccc", font=("Consolas", 9), relief="flat").grid(row=0, column=2, padx=5)

        # FOV
        tk.Label(input_frame, text="FOV:", bg="#1e1e1e", fg="#cccccc", font=("Consolas", 10)).grid(row=1, column=0, sticky="w", padx=5, pady=5)
        self.fov_entry = tk.Entry(input_frame, width=10, **entry_style)
        self.fov_entry.grid(row=1, column=1, padx=5, pady=5)
        self.fov_entry.insert(0, "70")
        tk.Button(input_frame, text="Set FOV", command=self.run_fov, bg="#2d2d2d", fg="#cccccc", font=("Consolas", 9), relief="flat").grid(row=1, column=2, padx=5, pady=5)

        # Gravity
        tk.Label(input_frame, text="Gravity:", bg="#1e1e1e", fg="#cccccc", font=("Consolas", 10)).grid(row=2, column=0, sticky="w", padx=5)
        self.gravity_entry = tk.Entry(input_frame, width=10, **entry_style)
        self.gravity_entry.grid(row=2, column=1, padx=5)
        self.gravity_entry.insert(0, "196.2")
        tk.Button(input_frame, text="Set Gravity", command=self.run_gravity, bg="#2d2d2d", fg="#cccccc", font=("Consolas", 9), relief="flat").grid(row=2, column=2, padx=5)

        # Console onderaan
        self.console = tk.Text(
            self.win,
            height=5,
            bg="#2d2d2d",
            fg="#888888",
            font=("Consolas", 9),
            relief="flat",
            padx=5,
            pady=5,
            state='disabled'
        )
        self.console.pack(fill="x", padx=10, pady=(5, 10))
        
        self.console.tag_configure("normal", foreground="#888888")
        self.console.tag_configure("error", foreground="#ff4444")
        self.console.tag_configure("success", foreground="#4ec9b0")
        
        self.attach()
    
    def log(self, msg, msg_type="normal"):
        self.console.config(state='normal')
        self.console.insert(tk.END, msg + "\n", msg_type)
        self.console.see(tk.END)
        self.console.config(state='disabled')
    
    def attach(self):
        try:
            self.pm = api.attach_to_roblox()
            self.funcs = api.MemFunctions(self.pm)
            self.log(f"Attached to Roblox (Base: 0x{self.pm.base_address:X})", "success")
            self.win.title("Brix External v0.05 - Attached")
        except Exception as e:
            self.log(f"Not attached: {str(e)}", "error")
    
    def run_fullbright(self):
        if self.funcs: self.funcs.fullbright()
        
    def run_noclip(self, state):
        if self.funcs: self.funcs.noclip(state)
        
    def run_gethealth(self):
        if self.funcs: self.funcs.gethealth()
        
    def run_getpos(self):
        if self.funcs: self.funcs.getpos()
        
    def run_userid(self):
        if self.funcs: self.funcs.userid()
        
    def run_accountage(self):
        if self.funcs: self.funcs.accountage()

    def run_fling(self):
        if self.funcs: self.funcs.fling()

    def run_double_jump(self, state):
        if self.funcs: self.funcs.double_jump(state)
        
    def run_speed(self):
        try:
            val = float(self.speed_entry.get())
            self.funcs.speed(val)
        except Exception as e:
            self.log(f"Speed error: {str(e)}", "error")
        
    def run_fov(self):
        try:
            val = float(self.fov_entry.get())
            self.funcs.fov(val)
        except Exception as e:
            self.log(f"FOV error: {str(e)}", "error")
        
    def run_gravity(self):
        try:
            val = float(self.gravity_entry.get())
            self.funcs.gravity(val)
        except Exception as e:
            self.log(f"Gravity error: {str(e)}", "error")

    def kill_roblox(self):
        try:
            import subprocess
            subprocess.run(["taskkill", "/F", "/IM", "RobloxPlayerBeta.exe"], capture_output=True)
            self.log("Killed Roblox", "normal")
            self.win.title("Brix External v0.05 - Not Attached")
            self.pm = None
            self.funcs = None
        except Exception as e:
            self.log(f"Kill error: {str(e)}", "error")
    
    def clear_console(self):
        self.console.config(state='normal')
        self.console.delete("1.0", tk.END)
        self.console.config(state='disabled')
    
    def start(self):
        self.win.mainloop()

if __name__ == "__main__":
    app = SimpleEditor()
    app.start()