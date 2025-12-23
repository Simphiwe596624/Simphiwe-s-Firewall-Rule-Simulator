import tkinter as tk
from tkinter import messagebox
import random


def generate_random_ip():
    return f"192.168.1.{random.randint(0, 20)}"

def check_firewall_rules(ip, rules):
    return rules.get(ip, "allow")


class FirewallApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🔥 Simphiwe Firewall Rule Simulator")
        self.root.geometry("550x420")

        self.firewall_rules = {
            "192.168.1.1": "block",
            "192.168.1.4": "block",
            "192.168.1.9": "block",
            "192.168.1.13": "block",
            "192.168.1.16": "block",
            "192.168.1.19": "block"
        }

        self.create_widgets()

    def create_widgets(self):
        title = tk.Label(
            self.root,
            text="🔐 Firewall Monitoring System",
            font=("Arial", 18, "bold")
        )
        title.pack(pady=10)

        self.log = tk.Text(self.root, height=15, width=60)
        self.log.pack(pady=10)
        self.log.config(state="disabled")

        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=10)

        generate_btn = tk.Button(
            btn_frame,
            text="🌐 Generate IP",
            command=self.generate_ip,
            width=15
        )
        generate_btn.grid(row=0, column=0, padx=5)

        simulate_btn = tk.Button(
            btn_frame,
            text="⚡ Simulate x10",
            command=lambda: self.simulate_ips(10),
            width=15
        )
        simulate_btn.grid(row=0, column=1, padx=5)

        clear_btn = tk.Button(
            btn_frame,
            text="🧹 Clear Log",
            command=self.clear_log,
            width=15
        )
        clear_btn.grid(row=0, column=2, padx=5)

    def log_message(self, message, color):
        self.log.config(state="normal")
        self.log.insert(tk.END, message + "\n", color)
        self.log.tag_config(color, foreground=color)
        self.log.config(state="disabled")
        self.log.see(tk.END)

    def generate_ip(self):
        ip = generate_random_ip()
        action = check_firewall_rules(ip, self.firewall_rules)
        random_number = random.randint(8, 9999)

        if action == "block":
            self.log_message(
                f"❌ BLOCKED | IP: {ip} | Code: {random_number}",
                "red"
            )
        else:
            self.log_message(
                f"✅ ALLOWED | IP: {ip} | Code: {random_number}",
                "green"
            )

    def simulate_ips(self, count):
        for _ in range(count):
            self.generate_ip()

    def clear_log(self):
        self.log.config(state="normal")
        self.log.delete(1.0, tk.END)
        self.log.config(state="disabled")


if __name__ == "__main__":
    root = tk.Tk()
    app = FirewallApp(root)
    root.mainloop()
