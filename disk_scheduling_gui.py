# Disk Scheduling GUI - Complete beginner-friendly frontend
# Connects to `disk_scheduling_algorithms.py` (fcfs, sstf, scan, cscan, look, clook)

import tkinter as tk
from tkinter import ttk, messagebox
from typing import List, Tuple


def try_import_algorithms():
	"""Try to import algorithm functions from the backend module.

	Returns a dict mapping algorithm short names to callables. If the
	import fails, values will be None so the GUI can show a helpful error.
	"""
	try:
		from disk_scheduling_algorithms import fcfs, sstf, scan, cscan, look, clook

		return {
			"FCFS": fcfs,
			"SSTF": sstf,
			"SCAN": scan,
			"CSCAN": cscan,
			"LOOK": look,
			"CLOOK": clook,
		}
	except Exception:
		# Return mapping with None values so we can detect missing backend
		return {name: None for name in ["FCFS", "SSTF", "SCAN", "CSCAN", "LOOK", "CLOOK"]}


ALGO_FUNCS = try_import_algorithms()


class DiskSchedulingGUI(tk.Tk):
	"""Main application window.

	Builds a simple, beginner-friendly UI for entering disk requests and
	visualising scheduling algorithms. Uses matplotlib for plotting.
	"""

	def __init__(self):
		super().__init__()
		self.title("Disk Scheduling GUI")
		# Fixed size keeps layout simple for beginners
		self.geometry("700x480")
		self.resizable(False, False)

		# Modern palette and fonts
		bg = "#f7f9fc"  # very light gray / off-white
		card_bg = "#ffffff"  # white card
		muted = "#5b6b82"  # soft gray-blue for labels
		accent = "#2b8bd3"  # soft blue for buttons
		accent_hover = "#1f6fa8"
		self.configure(bg=bg)

		default_font = ("Segoe UI", 11)
		head_font = ("Segoe UI", 20, "bold")

		# Container to center content
		container = tk.Frame(self, bg=bg)
		container.pack(expand=True, fill=tk.BOTH)

		# Card-style frame for inputs
		card = tk.Frame(container, bg=card_bg, bd=0, relief="flat")
		card.place(relx=0.5, rely=0.5, anchor=tk.CENTER, width=620, height=380)

		# Header label inside card
		header = tk.Label(card, text="Disk Scheduling GUI", font=head_font, bg=card_bg, fg=muted)
		header.pack(pady=(14, 6))

		# Frame to hold form controls (with spacing)
		form = tk.Frame(card, bg=card_bg)
		form.pack(padx=18, pady=6, fill=tk.X)

		# Algorithm label + combobox
		lbl_alg = tk.Label(form, text="Algorithm:", font=default_font, bg=card_bg, fg=muted)
		lbl_alg.grid(row=0, column=0, sticky="w")
		self.alg_var = tk.StringVar(value="FCFS")
		algs = list(ALGO_FUNCS.keys())
		# Style combobox font via ttk
		style = ttk.Style(self)
		style.configure("TCombobox", font=default_font)
		self.alg_combo = ttk.Combobox(form, values=algs, textvariable=self.alg_var, state="readonly", width=18)
		self.alg_combo.grid(row=0, column=1, sticky="w", padx=(8, 0))

		# Request sequence input
		lbl_seq = tk.Label(form, text="Request sequence (space or comma separated):", font=default_font, bg=card_bg, fg=muted)
		lbl_seq.grid(row=1, column=0, columnspan=2, sticky="w", pady=(10, 0))
		self.seq_entry = tk.Entry(form, width=60, state=tk.NORMAL, font=default_font, bd=1, relief="solid")
		self.seq_entry.grid(row=2, column=0, columnspan=2, sticky="we", pady=(6, 0))
		self.seq_entry.insert(0, "10 40 30 70")  # helpful example default

		lbl_head = tk.Label(form, text="Current R/W head position:", font=default_font, bg=card_bg, fg=muted)
		lbl_head.grid(row=3, column=0, sticky="w", pady=(12, 0))
		self.head_entry = tk.Entry(form, width=12, state=tk.NORMAL, font=default_font, bd=1, relief="solid")
		self.head_entry.grid(row=3, column=1, sticky="w", padx=(8, 0), pady=(12, 0))
		self.head_entry.insert(0, "50")

		# Buttons with modern flat styling
		btn_frame = tk.Frame(card, bg=card_bg)
		btn_frame.pack(pady=(12, 6))

		# Helper to style tk.Buttons and add hover behavior
		def make_button(text, cmd, bg_color=accent):
			btn = tk.Button(btn_frame, text=text, command=cmd, bg=bg_color, fg="white",
				activebackground=accent_hover, relief="flat", bd=0, padx=12, pady=6, font=("Segoe UI", 11, "bold"))
			# hover
			def on_enter(e):
				btn.config(bg=accent_hover)
			def on_leave(e):
				btn.config(bg=bg_color)
			btn.bind('<Enter>', on_enter)
			btn.bind('<Leave>', on_leave)
			return btn

		vis_btn = make_button("Visualise", self.on_visualise)
		vis_btn.pack(side=tk.LEFT, padx=8)

		graph_btn = make_button("Graph", self.on_compare_graph)
		graph_btn.pack(side=tk.LEFT, padx=8)

		# Result area (cleaner look)
		out_frame = tk.Frame(card, bg=card_bg)
		out_frame.pack(padx=18, pady=(8, 12), fill=tk.BOTH, expand=True)
		lbl_res = tk.Label(out_frame, text="Result:", font=("Segoe UI", 12, "bold"), bg=card_bg, fg=muted)
		lbl_res.pack(anchor="w")
		# Make the output Text read-only but not focusable so it doesn't steal keyboard input
		self.out_text = tk.Text(out_frame, height=6, wrap=tk.WORD, state=tk.DISABLED, takefocus=0, bg="#fbfdff", bd=1, relief="solid", font=("Segoe UI", 10))
		self.out_text.pack(fill=tk.BOTH, expand=True, pady=(6, 0))

		# Ensure keyboard focus starts on the request sequence entry (after initialization)
		self.after(0, self.seq_entry.focus_set)

	# ---------------------- Input parsing & validation ----------------------
	def parse_sequence(self, text: str) -> List[int]:
		"""Parse request sequence from user text.

		Accepts space or comma separated integers, returns a list of ints.
		Raises ValueError on invalid input.
		"""
		if not text:
			raise ValueError("Request sequence is empty")
		# Normalize commas to spaces, then split on whitespace
		norm = text.replace(",", " ")
		parts = [p for p in norm.split() if p]
		try:
			return [int(p) for p in parts]
		except ValueError:
			raise ValueError("Request sequence must contain integers only")

	def parse_head(self, text: str) -> int:
		"""Parse head position (must be an integer)."""
		if text.strip() == "":
			raise ValueError("Current head position is required")
		try:
			return int(text.strip())
		except ValueError:
			raise ValueError("Head position must be an integer")

	# ---------------------- Backend call & result display -------------------
	def run_algorithm(self, name: str, requests: List[int], head: int) -> Tuple[int, List[int]]:
		"""Call the selected algorithm from the backend.

		Returns (total_movement, sequence). Raises RuntimeError if backend
		implementation is missing.
		"""
		func = ALGO_FUNCS.get(name)
		if func is None:
			raise RuntimeError("Algorithm implementation not found. Ensure disk_scheduling_algorithms.py is present and contains the functions.")
		return func(requests, head)

	def show_text(self, text: str) -> None:
		self.out_text.config(state=tk.NORMAL)
		self.out_text.delete("1.0", tk.END)
		self.out_text.insert(tk.END, text)
		self.out_text.config(state=tk.DISABLED)

	# ---------------------- Visualisation (single algorithm) ----------------
	def on_visualise(self) -> None:
		"""Handler for the Visualise button: parse input, run selected algorithm,
		show textual result and plot head movement as a zig-zag (tracks on X,
		operation order on Y).
		"""
		try:
			seq_text = self.seq_entry.get()
			head_text = self.head_entry.get()
			requests = self.parse_sequence(seq_text)
			head = self.parse_head(head_text)
			algo_name = self.alg_var.get()
			total, movement_seq = self.run_algorithm(algo_name, requests, head)
		except Exception as exc:
			messagebox.showerror("Input / Backend error", str(exc))
			return

		# Display textual output for beginners
		self.show_text(f"Algorithm: {algo_name}\nTotal head movement: {total}\nSequence: {movement_seq}")

		# Plot using matplotlib (import locally to allow running without it)
		try:
			import matplotlib.pyplot as plt
		except Exception:
			messagebox.showerror("Missing dependency", "matplotlib is required for plotting. Install it with: pip install matplotlib")
			return

		# X-axis: disk track numbers (movement_seq), Y-axis: operation order (0..n)
		steps = list(range(len(movement_seq)))

		# Prepare figure and axes
		plt.figure(figsize=(7, 4))
		ax = plt.gca()

		# Determine stable axis limits so the animation doesn't rescale
		x_min = min(movement_seq) - 5
		x_max = max(movement_seq) + 5
		y_min = -1
		y_max = len(movement_seq)
		ax.set_xlim(x_min, x_max)
		ax.set_ylim(y_max, y_min)  # inverted so first operation appears at top

		ax.set_title(f"{algo_name} - Head movement (total={total})")
		ax.set_xlabel("Disk track (cylinder)")
		ax.set_ylabel("Operation order")
		ax.grid(True)

		# Draw the first point
		x_prev = movement_seq[0]
		y_prev = steps[0]
		ax.plot([x_prev], [y_prev], marker="o", color="tab:blue")
		plt.pause(0.5)

		# Draw each segment one-by-one with a brief pause to animate
		for i in range(1, len(movement_seq)):
			x_curr = movement_seq[i]
			y_curr = steps[i]
			ax.plot([x_prev, x_curr], [y_prev, y_curr], marker="o", color="tab:blue")
			plt.pause(0.5)  # pause (0.4-0.7s recommended)
			x_prev, y_prev = x_curr, y_curr

		plt.tight_layout()
		plt.show()

	# ---------------------- Comparison graph (all algorithms) ---------------
	def on_compare_graph(self) -> None:
		"""Run all algorithms on the same input and show a bar chart comparing
		total head movements.
		"""
		try:
			seq_text = self.seq_entry.get()
			head_text = self.head_entry.get()
			requests = self.parse_sequence(seq_text)
			head = self.parse_head(head_text)
		except Exception as exc:
			messagebox.showerror("Input error", str(exc))
			return

		results = {}
		missing = []
		for name, func in ALGO_FUNCS.items():
			if func is None:
				missing.append(name)
				continue
			try:
				total, _ = func(requests, head)
				results[name] = total
			except Exception as e:
				# Catch errors from backend algorithms to avoid crashing the GUI
				results[name] = None
				print(f"Error running {name}: {e}")

		if not results:
			messagebox.showerror("Backend missing", "No algorithm implementations found in disk_scheduling_algorithms.py")
			return

		# Inform if some algorithms are missing
		if missing:
			messagebox.showwarning("Partial backend", f"Some algorithms are missing and will be skipped: {', '.join(missing)}")

		# Prepare data for bar chart: ignore None values
		names = [n for n, t in results.items() if t is not None]
		totals = [results[n] for n in names]

		if not names:
			messagebox.showerror("No results", "No algorithms produced results.")
			return

		try:
			import matplotlib.pyplot as plt
		except Exception:
			messagebox.showerror("Missing dependency", "matplotlib is required for plotting. Install it with: pip install matplotlib")
			return

		plt.figure(figsize=(8, 4))
		bars = plt.bar(names, totals, color="tab:green")
		plt.title("Total Head Movement Comparison")
		plt.xlabel("Algorithm")
		plt.ylabel("Total head movement")
		plt.grid(axis="y", linestyle="--", alpha=0.6)

		# Add labels on top of bars with values
		for bar, val in zip(bars, totals):
			plt.text(bar.get_x() + bar.get_width() / 2, val, str(val), ha="center", va="bottom")

		plt.tight_layout()
		plt.show()


def main() -> None:
	app = DiskSchedulingGUI()
	app.mainloop()


if __name__ == "__main__":
	main()


