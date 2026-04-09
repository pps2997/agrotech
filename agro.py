# ================================
# 1. MODULES
# ================================
import tkinter as tk
from tkinter import messagebox


# ================================
# 2. DATABASE
# ================================
farmers_db = {
    "2025214043": {"name": "Akshith", "village": "Nellore",  "land_acres": 5.0, "soil": "Loamy"},
    "2025214044": {"name": "Ravi",    "village": "Guntur",   "land_acres": 3.5, "soil": "Clay"},
    "2025214045": {"name": "Suresh",  "village": "Warangal", "land_acres": 7.2, "soil": "Sandy"},
    "2025214046": {"name": "Anitha",  "village": "Kurnool",  "land_acres": 4.0, "soil": "Clay"},
}


# ================================
# 3. CLASS
# ================================
class AgroTechGUI:

    def __init__(self, root):
        self.root = root
        self.root.title("AgroTech System")
        self.root.geometry("420x420")

        # UI ELEMENTS
        tk.Label(root, text="Enter Farmer ID (Roll No):", font=("Arial", 12)).pack(pady=10)

        self.entry = tk.Entry(root)
        self.entry.pack(pady=5)

        tk.Button(root, text="Get Crop Recommendation", command=self.get_recommendation).pack(pady=5)
        tk.Button(root, text="Calculate Yield", command=self.calculate_yield).pack(pady=5)
        tk.Button(root, text="View Action Plan", command=self.view_action_plan).pack(pady=5)

        tk.Label(root, text="Water Availability % (0-100):", font=("Arial", 11)).pack(pady=5)

        self.water_entry = tk.Entry(root)
        self.water_entry.pack(pady=5)


    # ================================
    # FUNCTION 1: GET FARMER DETAILS
    # ================================
    def get_farmer(self):
        fid = self.entry.get().strip()

        if fid in farmers_db:
            return fid, farmers_db[fid]

        messagebox.showerror("Error", "Invalid Farmer ID!")
        return None, None


    # ================================
    # FUNCTION 2: CROP RECOMMENDATION
    # ================================
    def get_recommendation(self):
        fid, farmer = self.get_farmer()

        if not farmer:
            return

        water_str = self.water_entry.get().strip()

        if not water_str.isdigit():
            messagebox.showerror("Error", "Enter a valid water %!")
            return

        water = int(water_str)

        if water < 0 or water > 100:
            messagebox.showerror("Error", "Water must be between 0 and 100!")
            return

        soil = farmer["soil"].lower()

        if soil == "loamy" and water > 70:
            crop = "Rice"
        elif soil == "sandy" and water < 30:
            crop = "Millet"
        elif soil == "clay" and water >= 50:
            crop = "Wheat"
        else:
            crop = "General Vegetables"

        messagebox.showinfo(
            "Crop Recommendation",
            f"Farmer: {farmer['name']} | Village: {farmer['village']}\n"
            f"Soil: {farmer['soil']} | Water: {water}%\n"
            f"Recommended Crop: {crop}"
        )


    # ================================
    # FUNCTION 3: YIELD CALCULATION
    # ================================
    def calculate_yield(self):
        fid, farmer = self.get_farmer()

        if not farmer:
            return

        total = farmer["land_acres"] * 1.2

        messagebox.showinfo(
            "Yield Estimate",
            f"Farmer: {farmer['name']}\n"
            f"Land: {farmer['land_acres']} acres\n"
            f"Estimated Yield: {total:.2f} tons"
        )


    # ================================
    # FUNCTION 4: ACTION PLAN
    # ================================
    def view_action_plan(self):
        fid, farmer = self.get_farmer()

        if not farmer:
            return

        tips = "1. Crop Rotation\n2. Soil Testing\n3. Mulching"

        messagebox.showinfo(
            "Action Plan",
            f"Farmer: {farmer['name']}\n\nRecommended Practices:\n{tips}"
        )


# ================================
# 4. MAIN
# ================================
if __name__ == "__main__":
    root = tk.Tk()

    # Ensure window visibility (important fix)
    root.withdraw()
    root.update_idletasks()
    root.deiconify()
    root.lift()
    root.attributes('-topmost', True)
    root.focus_force()
    root.after(100, lambda: root.attributes('-topmost', False))

    app = AgroTechGUI(root)
    root.mainloop()