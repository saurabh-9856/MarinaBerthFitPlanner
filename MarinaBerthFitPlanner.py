import tkinter as tk

class MarinaBerthFitPlanner(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Marina Berth Fit Planner [Python Tkinter]")
        self.geometry("840x520")
        self.configure(bg="#F0F4F8")
        self.resizable(False, False)

        # Dock Slots (Max Capacity in meters) and Boats to dock (Lengths)
        self.dock_slots = [
            {"id": "Slot A", "max_len": 35, "assigned": None},
            {"id": "Slot B", "max_len": 25, "assigned": None},
            {"id": "Slot C", "max_len": 45, "assigned": None}
        ]
        self.available_boats = [20, 30, 40]
        self.selected_boat = None

        self._build_ui()
        self._refresh_board()

    def _build_ui(self):
        header = tk.Frame(self, bg="#F0F4F8")
        header.pack(fill=tk.X, padx=24, pady=(20, 10))

        tk.Label(header, text="Marina Berth Fit Planner Lab", font=("Segoe UI", 16, "bold"), fg="#1E293B", bg="#F0F4F8").pack(anchor="w")
        tk.Label(header, text="Assign boats to compatible pier dock slots based on vessel lengths.", font=("Segoe UI", 10), fg="#64748B", bg="#F0F4F8").pack(anchor="w")

        workspace = tk.Frame(self, bg="#F0F4F8")
        workspace.pack(fill=tk.BOTH, expand=True, padx=24, pady=(0, 10))

        panel = tk.Frame(workspace, bg="white", relief=tk.SOLID, bd=1, padx=20, pady=20)
        panel.pack(fill=tk.BOTH, expand=True)

        self.boat_frame = tk.Frame(panel, bg="white")
        self.boat_frame.pack(anchor="w", pady=10)

        self.slot_frame = tk.Frame(panel, bg="white")
        self.slot_frame.pack(anchor="w", pady=10)

        self.status_lbl = tk.Label(panel, text="Status: Select a boat, then click a compatible dock slot.", font=("Segoe UI", 10, "bold"), fg="#3B82F6", bg="white")
        self.status_lbl.pack(anchor="w", pady=(20, 0))

        tk.Button(panel, text="Reset Berths", command=self._reset_planner, bg="#64748B", fg="white", font=("Segoe UI", 9, "bold"), relief=tk.FLAT, pady=6, padx=12, cursor="hand2").pack(anchor="w", pady=10)

    def _refresh_board(self):
        for w in self.boat_frame.winfo_children(): w.destroy()
        for w in self.slot_frame.winfo_children(): w.destroy()

        tk.Label(self.boat_frame, text="Unassigned Boats (Length):", font=("Segoe UI", 10, "bold"), fg="#1E293B", bg="white").pack(anchor="w", pady=(0, 5))
        boat_row = tk.Frame(self.boat_frame, bg="white")
        boat_row.pack(anchor="w")

        for i, b_len in enumerate(self.available_boats):
            bg = "#DBEAFE" if self.selected_boat == b_len else "#F8FAFC"
            btn = tk.Button(boat_row, text=f"⛵ {b_len}m Boat", font=("Segoe UI", 9, "bold"), bg=bg, fg="#1E293B", padx=10, pady=8, relief=tk.SOLID, bd=1, cursor="hand2", command=lambda l=b_len: self._select_boat(l))
            btn.pack(side=tk.LEFT, padx=6)

        tk.Label(self.slot_frame, text="Pier Dock Slots:", font=("Segoe UI", 10, "bold"), fg="#1E293B", bg="white").pack(anchor="w", pady=(10, 5))
        slot_row = tk.Frame(self.slot_frame, bg="white")
        slot_row.pack(anchor="w")

        for i, slot in enumerate(self.dock_slots):
            txt = f"{slot['id']} (Max {slot['max_len']}m)\n" + (f"Occupied: {slot['assigned']}m" if slot['assigned'] else "Empty Berth")
            bg = "#D1FAE5" if slot['assigned'] else "#F1F5F9"
            btn = tk.Button(slot_row, text=txt, font=("Segoe UI", 9, "bold"), bg=bg, fg="#1E293B", width=16, pady=10, relief=tk.SOLID, bd=1, cursor="hand2", command=lambda idx=i: self._assign_slot(idx))
            btn.pack(side=tk.LEFT, padx=8)

        if all(s['assigned'] is not None for s in self.dock_slots):
            self.status_lbl.config(text="🎉 All vessels successfully berthed within slot limits!", fg="#10B981")

    def _select_boat(self, b_len):
        self.selected_boat = b_len
        self.status_lbl.config(text=f"Selected {b_len}m boat. Choose a dock slot.", fg="#3B82F6")
        self._refresh_board()

    def _assign_slot(self, idx):
        if self.selected_boat is None:
            self.status_lbl.config(text="⚠️ Select a boat first!", fg="#EF4444")
            return
        slot = self.dock_slots[idx]
        if self.selected_boat <= slot['max_len']:
            slot['assigned'] = self.selected_boat
            self.available_boats.remove(self.selected_boat)
            self.selected_boat = None
            self.status_lbl.config(text="Boat berthed successfully.", fg="#1E293B")
        else:
            self.status_lbl.config(text=f"⚠️ Fit Warning! Boat ({self.selected_boat}m) exceeds slot limit ({slot['max_len']}m).", fg="#EF4444")
        self._refresh_board()

    def _reset_planner(self):
        for s in self.dock_slots: s['assigned'] = None
        self.available_boats = [20, 30, 40]
        self.selected_boat = None
        self.status_lbl.config(text="Status: Reset.", fg="#3B82F6")
        self._refresh_board()

if __name__ == "__main__":
    MarinaBerthFitPlanner().mainloop()
