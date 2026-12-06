"""Graphical client for the SE239 smart-home server."""
import socket
import threading
import queue
import tkinter as tk
from tkinter import ttk

HOST = "127.0.0.1"
PORT = 5000


class SmartHomeClient:
    def __init__(self, root):
        self.root = root
        self.connection = None
        self.reader = None
        self.connected = False
        self.busy = False
        self.results = queue.Queue()
        self.controls = []
        self.states = {}
        root.title("Smart-Home Control")
        root.geometry("440x570")
        root.minsize(400, 540)
        frame = ttk.Frame(root, padding=18)
        frame.pack(fill="both", expand=True)
        ttk.Label(frame, text="Smart-Home Control", font=("Arial", 21, "bold")).pack(pady=(0, 12))
        login = ttk.Frame(frame)
        login.pack(fill="x")
        ttk.Label(login, text="Username:").pack(side="left")
        self.username = ttk.Entry(login, width=17)
        self.username.pack(side="left", padx=6, fill="x", expand=True)
        self.connect_button = ttk.Button(login, text="Connect", command=self.login)
        self.connect_button.pack(side="right")
        self.status = ttk.Label(frame, text="Disconnected")
        self.status.pack(pady=8)
        for device, title, values in [("light", "Light", ("ON", "OFF")),
                                      ("fan", "Fan", ("ON", "OFF")),
                                      ("lock", "Door lock", ("LOCKED", "UNLOCKED"))]:
            row = ttk.LabelFrame(frame, text=title, padding=8)
            row.pack(fill="x", pady=4)
            self.states[device] = ttk.Label(row, text="Unknown", width=12)
            self.states[device].pack(side="left")
            for value in values:
                label = {"LOCKED": "Lock", "UNLOCKED": "Unlock"}.get(value, value)
                button = ttk.Button(row, text=label, command=lambda d=device, v=value: self.send_command(f"SET {d} {v}"))
                button.pack(side="left", padx=3, expand=True, fill="x")
                self.controls.append(button)
        refresh = ttk.Button(frame, text="Refresh device status", command=lambda: self.send_command("LIST"))
        refresh.pack(fill="x", pady=6)
        self.controls.append(refresh)
        # A manual command field also lets us test invalid server input.
        manual = ttk.Frame(frame)
        manual.pack(fill="x", pady=4)
        self.command = ttk.Entry(manual)
        self.command.pack(side="left", fill="x", expand=True)
        send = ttk.Button(manual, text="Send command", command=self.manual_command)
        send.pack(side="right", padx=(6, 0))
        self.controls.extend([self.command, send])
        ttk.Label(frame, text="Server messages").pack(anchor="w")
        self.log = tk.Text(frame, height=6, wrap="word", state="disabled", font=("Arial", 11))
        self.log.pack(fill="both", expand=True)
        disconnect = ttk.Button(frame, text="Disconnect", command=lambda: self.send_command("QUIT"))
        disconnect.pack(fill="x", pady=(8, 0))
        self.controls.append(disconnect)
        self.update_buttons()
        root.protocol("WM_DELETE_WINDOW", self.close_window)
        root.after(50, self.check_results)

    def update_buttons(self):
        for button in self.controls:
            button.configure(state="normal" if self.connected and not self.busy else "disabled")
        state = "normal" if not self.connected and not self.busy else "disabled"
        self.connect_button.configure(state=state)
        self.username.configure(state=state)

    def show_message(self, message):
        self.log.configure(state="normal")
        self.log.insert("end", message + "\n")
        self.log.see("end")
        self.log.configure(state="disabled")

    def receive_line(self):
        reply = self.reader.readline()
        if not reply:
            raise ConnectionError("Server closed the connection.")
        return reply.strip()

    def exchange(self, command):
        self.connection.sendall((command + "\n").encode("utf-8"))
        return self.receive_line()

    def login(self):
        username = self.username.get().strip()
        if not username or any(c.isspace() for c in username):
            self.show_message("Enter a one-word username.")
            return
        self.start_task("login", username)

    def manual_command(self):
        command = self.command.get().strip()
        if command:
            self.send_command(command)

    def send_command(self, command):
        if self.connected and not self.busy:
            self.start_task("command", command)

    def start_task(self, action, value):
        # Only one request runs at a time, away from the GUI thread.
        self.busy = True
        self.update_buttons()
        threading.Thread(target=self.network_task, args=(action, value), daemon=True).start()

    def network_task(self, action, value):
        messages = []
        connected = self.connected
        try:
            if action == "login":
                self.connection = socket.create_connection((HOST, PORT), timeout=5)
                self.reader = self.connection.makefile("r", encoding="utf-8")
                messages.append(self.receive_line())
                reply = self.exchange("LOGIN " + value)
                messages.append(reply)
                connected = reply.startswith("OK LOGIN ")
                if connected:
                    messages.append(self.exchange("LIST"))
            else:
                reply = self.exchange(value)
                messages.append(reply)
                if reply == "OK BYE":
                    connected = False
                elif value.upper().startswith("SET ") and reply.startswith("OK "):
                    messages.append(self.exchange("LIST"))
        except (OSError, UnicodeError) as error:
            messages.append("Connection error: " + str(error))
            connected = False
        if not connected:
            self.close_connection()
        self.results.put((connected, messages))

    def check_results(self):
        # Tkinter widgets are updated only by the main GUI thread.
        try:
            connected, messages = self.results.get_nowait()
        except queue.Empty:
            pass
        else:
            self.connected = connected
            self.busy = False
            for message in messages:
                self.show_message(message)
                if message.startswith("DEVICES "):
                    for item in message.split()[1:]:
                        device, _, value = item.partition(":")
                        if device in self.states:
                            self.states[device].configure(text=value)
            self.status.configure(text="Connected as " + self.username.get().strip() if connected else "Disconnected")
            if not connected:
                for label in self.states.values():
                    label.configure(text="Unknown")
            self.update_buttons()
        self.root.after(50, self.check_results)

    def close_connection(self):
        if self.reader is not None:
            self.reader.close()
            self.reader = None
        if self.connection is not None:
            self.connection.close()
            self.connection = None

    def close_window(self):
        # Closing the window ends this client; Disconnect sends QUIT normally.
        self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    SmartHomeClient(root)
    root.mainloop()
