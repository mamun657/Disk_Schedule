import tkinter as tk
from tkinter import ttk, messagebox
from typing import List, Tuple

# backend import
from disk_scheduling_algorithms import fcfs, sstf, scan, cscan, look, clook


class DiskSchedulingGUI(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Disk Scheduling GUI")
        self.geometry("760x650")
        self.resizable(False, False)

        # ---------- COLORS & FONTS ----------
        BG = "#f4f7fb"
        CARD = "#ffffff"
        TEXT = "#4a5a73"
        ACCENT = "#2EE6C5"
        ACCENT_HOVER = "#1BC9A8"

        self.configure(bg=BG)

        FONT = ("Segoe UI", 11)
        HEADER = ("Segoe UI", 22, "bold")

        # ---------- MAIN CONTAINER ----------
        container = tk.Frame(self, bg=BG)
        container.pack(expand=True, fill=tk.BOTH)

        card = tk.Frame(container, bg=CARD)
        card.place(relx=0.5, rely=0.5, anchor=tk.CENTER, width=660, height=550)

        # ---------- HEADER ----------
        tk.Label(
            card,
            text="Disk Scheduling GUI",
            font=("Segoe UI", 28, "bold"),
            bg=CARD,
            fg="#1E3D3A"
        ).pack(pady=(18, 10))

        form = tk.Frame(card, bg=CARD)
        form.pack(padx=24, pady=6, fill=tk.X)

        # ---------- ALGORITHM ----------
        tk.Label(form, text="Algorithm:", font=("Segoe UI", 11, "bold"), bg=CARD, fg="#5FAFB0")\
            .grid(row=0, column=0, sticky="w")

        self.alg_var = tk.StringVar(value="")
        ttk.Combobox(
            form,
            textvariable=self.alg_var,
            values=["FCFS", "SSTF", "SCAN", "CSCAN", "LOOK", "CLOOK"],
            state="readonly",
            width=18
        ).grid(row=0, column=1, sticky="w", padx=8)

        # ---------- REQUEST SEQUENCE ----------
        tk.Label(
            form,
            text="Request sequence (space / comma separated):",
            font=("Segoe UI", 11, "bold"),
            bg=CARD,
            fg="#5FAFB0"
        ).grid(row=1, column=0, columnspan=2, sticky="w", pady=(12, 0))

        self.seq_entry = tk.Entry(form, width=56, font=FONT, bd=1, relief="solid")
        self.seq_entry.grid(row=2, column=0, columnspan=2, pady=(6, 0))
        self.seq_entry.insert(0, "e.g., 10 40 30 70 44 77 22 77")
        self.seq_entry.config(fg="#999999")
        
        def on_seq_focus_in(event):
            if self.seq_entry.get().startswith("e.g.,"):
                self.seq_entry.delete(0, tk.END)
                self.seq_entry.config(fg=TEXT)
        
        def on_seq_focus_out(event):
            if self.seq_entry.get() == "":
                self.seq_entry.insert(0, "e.g., 10 40 30 70 44 77 22 77")
                self.seq_entry.config(fg="#999999")
        
        self.seq_entry.bind("<FocusIn>", on_seq_focus_in)
        self.seq_entry.bind("<FocusOut>", on_seq_focus_out)

        # ---------- HEAD POSITION ----------
        tk.Label(form, text="Current R/W head position:", font=("Segoe UI", 11, "bold"), bg=CARD, fg="#5FAFB0")\
            .grid(row=3, column=0, sticky="w", pady=(12, 0))

        self.head_entry = tk.Entry(form, width=12, font=FONT, bd=1, relief="solid")
        self.head_entry.grid(row=3, column=1, sticky="w", padx=8, pady=(12, 0))
        self.head_entry.insert(0, "e.g., 77")
        self.head_entry.config(fg="#999999")
        
        def on_head_focus_in(event):
            if self.head_entry.get().startswith("e.g.,"):
                self.head_entry.delete(0, tk.END)
                self.head_entry.config(fg=TEXT)
        
        def on_head_focus_out(event):
            if self.head_entry.get() == "":
                self.head_entry.insert(0, "e.g., 77")
                self.head_entry.config(fg="#999999")
        
        self.head_entry.bind("<FocusIn>", on_head_focus_in)
        self.head_entry.bind("<FocusOut>", on_head_focus_out)

        # ---------- DIRECTION (NEW FEATURE) ----------
        tk.Label(form, text="Initial Direction:", font=("Segoe UI", 11, "bold"), bg=CARD, fg="#5FAFB0")\
            .grid(row=4, column=0, sticky="w", pady=(12, 0))

        self.dir_var = tk.StringVar(value="right")
        dir_frame = tk.Frame(form, bg=CARD)
        dir_frame.grid(row=4, column=1, sticky="w", pady=(12, 0))

        for txt, val in [("Right →", "right"), ("← Left", "left")]:
            tk.Radiobutton(
                dir_frame,
                text=txt,
                value=val,
                variable=self.dir_var,
                bg=CARD,
                fg=TEXT,
                font=FONT,
                selectcolor=CARD
            ).pack(side=tk.LEFT, padx=6)

        # ---------- ANIMATION SPEED ----------
        tk.Label(form, text="Animation Speed:", font=("Segoe UI", 11, "bold"), bg=CARD, fg="#5FAFB0")\
            .grid(row=5, column=0, sticky="w", pady=(12, 0))

        self.animation_speed_var = tk.DoubleVar(value=0.4)
        speed_frame = tk.Frame(form, bg=CARD)
        speed_frame.grid(row=5, column=1, sticky="ew", pady=(12, 0))

        tk.Scale(
            speed_frame,
            from_=0.1,
            to=1.0,
            resolution=0.1,
            orient=tk.HORIZONTAL,
            variable=self.animation_speed_var,
            bg=CARD,
            fg=TEXT,
            highlightthickness=0,
            troughcolor="#e8eef7",
            length=200
        ).pack(side=tk.LEFT, fill=tk.X, expand=True)

        # ---------- BUTTONS ----------
        btn_frame = tk.Frame(card, bg=CARD)
        btn_frame.pack(pady=14)

        def styled_btn(text, cmd):
            b = tk.Button(
                btn_frame,
                text=text,
                command=cmd,
                bg=ACCENT,
                fg="white",
                font=("Segoe UI", 11, "bold"),
                bd=0,
                padx=14,
                pady=6
            )
            b.bind("<Enter>", lambda e: b.config(bg=ACCENT_HOVER))
            b.bind("<Leave>", lambda e: b.config(bg=ACCENT))
            return b

        def yellow_btn(text, cmd):
            b = tk.Button(
                btn_frame,
                text=text,
                command=cmd,
                bg="#FFD43B",
                fg="#1E3D3A",
                font=("Segoe UI", 11, "bold"),
                bd=0,
                padx=14,
                pady=6
            )
            b.bind("<Enter>", lambda e: b.config(bg="#F4C430"))
            b.bind("<Leave>", lambda e: b.config(bg="#FFD43B"))
            return b

        yellow_btn("Visualise", self.on_visualise).pack(side=tk.LEFT, padx=10)
        yellow_btn("Graph", self.on_compare).pack(side=tk.LEFT, padx=10)

        # ---------- OUTPUT ----------
        out_frame = tk.Frame(card, bg=CARD)
        out_frame.pack(padx=24, pady=(10, 14), fill=tk.BOTH, expand=True)

        tk.Label(out_frame, text="Result:", font=("Segoe UI", 13, "bold"),
                 bg=CARD, fg="#1E3D3A").pack(anchor="w")

        self.output = tk.Text(
            out_frame,
            height=9,
            font=("Segoe UI", 10),
            bg="#fbfdff",
            bd=1,
            relief="solid",
            state=tk.DISABLED
        )
        self.output.pack(fill=tk.BOTH, expand=True, pady=(6, 0))

    # ---------- LOGIC ----------
    def parse_seq(self) -> List[int]:
        text = self.seq_entry.get().replace(",", " ")
        return [int(x) for x in text.split()]

    def run_algo(self, name, req, head):
        if name == "FCFS":
            return fcfs(req, head)
        if name == "SSTF":
            return sstf(req, head)
        if name == "SCAN":
            return scan(req, head, self.dir_var.get())
        if name == "CSCAN":
            return cscan(req, head)
        if name == "LOOK":
            return look(req, head, self.dir_var.get())
        if name == "CLOOK":
            return clook(req, head)

    def on_visualise(self):
        try:
            req = self.parse_seq()
            head = int(self.head_entry.get())
            algo = self.alg_var.get()

            total, seq = self.run_algo(algo, req, head)

        except Exception as e:
            messagebox.showerror("Error", str(e))
            return

        self.output.config(state=tk.NORMAL)
        self.output.delete("1.0", tk.END)
        self.output.insert(
            tk.END,
            f"Algorithm: {algo}\n"
            f"Direction: {self.dir_var.get()}\n"
            f"Animation Speed: {self.animation_speed_var.get():.1f}s\n"
            f"Total head movement: {total}\n"
            f"Sequence: {seq}"
        )
        self.output.config(state=tk.DISABLED)

        import matplotlib.pyplot as plt
        
        fig, ax = plt.subplots(figsize=(12, 5))
        
        ax.set_xlabel('Disk Track (Cylinder)', fontsize=12, fontweight='bold')
        ax.set_title(f'{algo} Disk Scheduling Timeline', fontsize=14, fontweight='bold')
        
        ax.xaxis.set_ticks_position('top')
        ax.xaxis.set_label_position('top')
        ax.spines['top'].set_visible(True)
        ax.spines['bottom'].set_visible(False)
        ax.spines['left'].set_visible(False)
        ax.spines['right'].set_visible(False)
        
        ax.set_yticks([])
        
        ax.set_xlim(min(seq) - 5, max(seq) + 5)
        ax.set_ylim(-len(seq), 1)
        
        ax.axhline(y=0, color='black', linewidth=1)
        ax.grid(True, axis='x', alpha=0.3, linestyle='--')
        
        prev_x, prev_y = seq[0], 0
        ax.plot(prev_x, prev_y, marker='o', markersize=10, color='tab:blue', zorder=3)
        plt.pause(self.animation_speed_var.get())
        
        for i in range(1, len(seq)):
            curr_x, curr_y = seq[i], -i
            ax.plot([prev_x, curr_x], [prev_y, curr_y], linewidth=2, color='tab:blue', zorder=2)
            ax.plot(curr_x, curr_y, marker='o', markersize=8, color='tab:blue', zorder=3)
            prev_x, prev_y = curr_x, curr_y
            plt.pause(self.animation_speed_var.get())
        
        plt.tight_layout()
        plt.show()

    def on_compare(self):
        try:
            req = self.parse_seq()
            head = int(self.head_entry.get())
        except Exception as e:
            messagebox.showerror("Error", str(e))
            return

        import matplotlib.pyplot as plt
        
        algorithms = ["FCFS", "SSTF", "SCAN", "CSCAN", "LOOK", "CLOOK"]
        movements = []
        
        for algo in algorithms:
            if algo == "FCFS":
                total, _ = fcfs(req, head)
            elif algo == "SSTF":
                total, _ = sstf(req, head)
            elif algo == "SCAN":
                total, _ = scan(req, head, self.dir_var.get())
            elif algo == "CSCAN":
                total, _ = cscan(req, head)
            elif algo == "LOOK":
                total, _ = look(req, head, self.dir_var.get())
            elif algo == "CLOOK":
                total, _ = clook(req, head)
            
            movements.append(total)
        
        fig, ax = plt.subplots(figsize=(10, 6))
        
        bars = ax.bar(algorithms, movements, color='#2EE6C5', edgecolor='#1BC9A8', linewidth=1.5)
        
        ax.set_xlabel('Algorithm', fontsize=12, fontweight='bold')
        ax.set_ylabel('Total Head Movement', fontsize=12, fontweight='bold')
        ax.set_title('Disk Scheduling Algorithms Comparison', fontsize=14, fontweight='bold')
        ax.grid(True, axis='y', alpha=0.3)
        
        for bar, movement in zip(bars, movements):
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                    f'{int(movement)}',
                    ha='center', va='bottom', fontweight='bold', fontsize=10)
        
        plt.tight_layout()
        plt.show()

        min_movement = min(movements)
        best_algo = algorithms[movements.index(min_movement)]
        
        self.output.config(state=tk.NORMAL)
        self.output.insert(
            tk.END,
            f"\n--------------------------------\n"
            f"Best Algorithm: {best_algo}\n"
            f"Reason: Lowest total head movement ({int(min_movement)})\n"
            f"--------------------------------"
        )
        self.output.config(state=tk.DISABLED)


def main():
    DiskSchedulingGUI().mainloop()


if __name__ == "__main__":
    main()