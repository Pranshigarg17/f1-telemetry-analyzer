import tkinter as tk
from tkinter import filedialog, messagebox
import pandas as pd
import matplotlib.pyplot as plt


class F1TelemetryApp:
    def __init__(self, root):
        self.root = root
        self.root.title("F1 Telemetry Analysis Tool")
        self.root.geometry("500x400")

        self.data = None

        title = tk.Label(root, text="F1 Telemetry Analysis Tool", font=("Arial", 16, "bold"))
        title.pack(pady=10)

        load_btn = tk.Button(root, text="Load CSV File", command=self.load_file, width=20)
        load_btn.pack(pady=10)

        plot_speed_btn = tk.Button(root, text="Plot Speed", command=self.plot_speed, width=20)
        plot_speed_btn.pack(pady=5)

        plot_inputs_btn = tk.Button(root, text="Plot Throttle & Brake", command=self.plot_inputs, width=20)
        plot_inputs_btn.pack(pady=5)

        analyze_btn = tk.Button(root, text="Analyze Data", command=self.analyze, width=20)
        analyze_btn.pack(pady=10)

        self.result_label = tk.Label(root, text="", justify="left")
        self.result_label.pack(pady=10)

    def load_file(self):
        file_path = filedialog.askopenfilename(filetypes=[("CSV files", "*.csv")])
        if file_path:
            try:
                self.data = pd.read_csv(file_path)
                messagebox.showinfo("Success", "File loaded successfully!")
            except Exception as e:
                messagebox.showerror("Error", str(e))

    def plot_speed(self):
        if self.data is None:
            messagebox.showwarning("Warning", "Load a file first!")
            return

        if "Speed" not in self.data.columns:
            messagebox.showerror("Error", "CSV must contain 'Speed' column")
            return

        plt.figure()
        plt.plot(self.data["Speed"])
        plt.title("Speed Over Time")
        plt.xlabel("Time Index")
        plt.ylabel("Speed")
        plt.show()

    def plot_inputs(self):
        if self.data is None:
            messagebox.showwarning("Warning", "Load a file first!")
            return

        if not all(col in self.data.columns for col in ["Throttle", "Brake"]):
            messagebox.showerror("Error", "CSV must contain 'Throttle' and 'Brake'")
            return

        plt.figure()
        plt.plot(self.data["Throttle"], label="Throttle")
        plt.plot(self.data["Brake"], label="Brake")
        plt.legend()
        plt.title("Driver Inputs")
        plt.xlabel("Time Index")
        plt.ylabel("Value")
        plt.show()

    def analyze(self):
        if self.data is None:
            messagebox.showwarning("Warning", "Load a file first!")
            return

        if "Speed" not in self.data.columns:
            messagebox.showerror("Error", "CSV must contain 'Speed'")
            return

        max_speed = self.data["Speed"].max()
        avg_speed = self.data["Speed"].mean()

        braking_points = 0
        if "Brake" in self.data.columns:
            braking_points = (self.data["Brake"] > 0.5).sum()

        result = f"""
Max Speed: {max_speed:.2f}
Average Speed: {avg_speed:.2f}
Braking Points: {braking_points}
        """

        self.result_label.config(text=result)


if __name__ == "__main__":
    root = tk.Tk()
    app = F1TelemetryApp(root)
    root.mainloop()