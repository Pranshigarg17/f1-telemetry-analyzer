import customtkinter as ctk
import fastf1
from fastf1 import plotting
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
import os

# --- OFFICIAL TEAM COLORS ---
COLORS = {
    'VER': '#3671C6', 'NOR': '#FF8000', 'HAM': '#27F4D2', 
    'LEC': '#E80020', 'ALO': '#229971', 'PIA': '#FF8000',
    'RUS': '#27F4D2', 'SAI': '#E80020', 'PER': '#3671C6'
}

# Setup FastF1 Cache
cache_dir = 'f1_cache'
if not os.path.exists(cache_dir): os.makedirs(cache_dir)
fastf1.Cache.enable_cache(cache_dir)

class F1ProAnalyzer(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("F1 STRATEGY ENGINE v3.0")
        self.geometry("1400x900")
        ctk.set_appearance_mode("dark")

        # Sidebar
        self.sidebar = ctk.CTkFrame(self, width=240, fg_color="#1a1a1a")
        self.sidebar.pack(side="left", fill="y", padx=0, pady=0)

        ctk.CTkLabel(self.sidebar, text="PADDOCK CONTROL", font=("Impact", 24), text_color="#e10600").pack(pady=20)

        # Controls
        self.d1_menu = self.create_label_menu("REFERENCE DRIVER", list(COLORS.keys()), "VER")
        self.d2_menu = self.create_label_menu("COMPARISON DRIVER", list(COLORS.keys()), "NOR")

        self.btn_run = ctk.CTkButton(self.sidebar, text="SYNC DATA", fg_color="#e10600", hover_color="#b00500", 
                                     font=("Arial", 14, "bold"), command=self.update_dashboard)
        self.btn_run.pack(pady=40, padx=20)

        # Main Dashboard Area
        self.main_area = ctk.CTkFrame(self, fg_color="#0f0f0f")
        self.main_area.pack(side="right", fill="both", expand=True, padx=10, pady=10)
        self.canvas_frame = None

    def create_label_menu(self, label, values, default):
        ctk.CTkLabel(self.sidebar, text=label, font=("Arial", 11, "bold")).pack(pady=(15, 0))
        menu = ctk.CTkOptionMenu(self.sidebar, values=values, fg_color="#333333", button_color="#444444")
        menu.set(default)
        menu.pack(pady=5, padx=20)
        return menu

    def update_dashboard(self):
        if self.canvas_frame: self.canvas_frame.destroy()
        
        # Load Data
        session = fastf1.get_session(2024, 'Austria', 'Q')
        session.load()
        
        d1, d2 = self.d1_menu.get(), self.d2_menu.get()
        l1 = session.laps.pick_driver(d1).pick_fastest()
        l2 = session.laps.pick_driver(d2).pick_fastest()
        
        t1 = l1.get_telemetry().add_distance()
        t2 = l2.get_telemetry().add_distance()
        
        # Calculate Time Delta
        delta_time, ref_tel, target_tel = fastf1.utils.delta_time(l1, l2)

        # Create Complex Layout (3 Rows for Telemetry, 1 Column for Map)
        fig = plt.figure(figsize=(12, 10), facecolor='#0f0f0f')
        gs = fig.add_gridspec(3, 2, width_ratios=[3, 1], height_ratios=[3, 1, 1])
        
        # 1. SPEED PLOT
        ax_speed = fig.add_subplot(gs[0, 0])
        ax_speed.plot(t1['Distance'], t1['Speed'], color=COLORS[d1], label=d1, linewidth=2)
        ax_speed.plot(t2['Distance'], t2['Speed'], color=COLORS[d2], label=d2, linewidth=2)
        self.style_axis(ax_speed, "SPEED (KM/H)")
        ax_speed.legend(loc='lower right')

        # 2. THROTTLE PLOT
        ax_throttle = fig.add_subplot(gs[1, 0], sharex=ax_speed)
        ax_throttle.plot(t1['Distance'], t1['Throttle'], color=COLORS[d1], alpha=0.7)
        ax_throttle.plot(t2['Distance'], t2['Throttle'], color=COLORS[d2], alpha=0.7)
        self.style_axis(ax_throttle, "THROTTLE %")

        # 3. DELTA PLOT
        ax_delta = fig.add_subplot(gs[2, 0], sharex=ax_speed)
        ax_delta.plot(ref_tel['Distance'], delta_time, color='white', linewidth=1.5)
        ax_delta.axhline(0, color='red', linestyle='--', alpha=0.5)
        self.style_axis(ax_delta, "TIME DELTA (S)")
        ax_delta.set_xlabel("DISTANCE (M)", color='white')

        # 4. CIRCUIT MAP (The Cool Part!)
        ax_map = fig.add_subplot(gs[:, 1])
        ax_map.plot(t1['X'], t1['Y'], color='#333333', linewidth=5) # Track shape
        ax_map.plot(t1['X'], t1['Y'], color='white', linewidth=1, alpha=0.5)
        ax_map.set_facecolor('#0f0f0f')
        ax_map.axis('off')
        ax_map.set_title("CIRCUIT MAP", color='white', pad=20)

        # Show in UI
        plt.tight_layout()
        self.canvas_frame = ctk.CTkFrame(self.main_area)
        self.canvas_frame.pack(fill="both", expand=True)
        canvas = FigureCanvasTkAgg(fig, master=self.canvas_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)

    def style_axis(self, ax, ylabel):
        ax.set_facecolor('#0f0f0f')
        ax.set_ylabel(ylabel, color='white', fontsize=9, fontweight='bold')
        ax.tick_params(colors='white', labelsize=8)
        ax.grid(True, color='#222222', linestyle='--')
        for spine in ax.spines.values(): spine.set_color('#444444')

if __name__ == "__main__":
    app = F1ProAnalyzer()
    app.mainloop()