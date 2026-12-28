
import tkinter as tk
from tkinter import ttk
import tkinter.font as tkFont

class ParametersApp:
    def __init__(self, root):#, experiment
        self.root = root

        self.font_style = tkFont.Font(family="Helvetica", size=13)
        self._build_scrollable_content()
###################################################################

        self.start_trial_display_option = tk.StringVar(value='1')  # Default to 1

        # Radiobuttons frame
        self.start_trial_radiobuttons_frame = tk.Frame(self.content)
        self.start_trial_radiobuttons_frame.pack(anchor=tk.W, padx=10, pady=10)
        self.start_trial_custom_input_label = tk.Label(self.start_trial_radiobuttons_frame, text="Start trial:", font=self.font_style)
        self.start_trial_custom_input_label.pack(anchor=tk.W)
        # Radiobuttons with command to trigger display of entry field
        tk.Radiobutton(self.start_trial_radiobuttons_frame, text="Immediately", variable=self.start_trial_display_option, value='1',
                       font=self.font_style, command=self.start_trial_show_entry_field).pack(anchor=tk.W)

        # Radiobutton with associated entry field
        self.start_trial_bin_size_frame = tk.Frame(self.start_trial_radiobuttons_frame)
        self.start_trial_bin_size_radiobutton = tk.Radiobutton(self.start_trial_bin_size_frame, text="By time",
                                                   variable=self.start_trial_display_option, value='2',
                                                   font=self.font_style, command=self.start_trial_show_entry_field)
        self.start_trial_bin_size_radiobutton.pack(side=tk.LEFT)

        # Entry field for custom bin size (initially hidden)
        self.start_trial_bin_size_entry = tk.Entry(self.start_trial_bin_size_frame, font=self.font_style, width=5)
        self.start_trial_bin_size_entry.pack(side=tk.LEFT, padx=5)
        self.start_trial_bin_size_entry.pack_forget()  # Hide initially
        self.start_trial_bin_size_frame.pack(anchor=tk.W)

####################################################################

        # Entry field for custom bin size (initially hidden)
        self.num_licks_frame = tk.Frame(self.content)
        self.num_licks_label = tk.Label(self.num_licks_frame, text="num of licks as response:", font=self.font_style)
        self.num_licks_label.pack(side=tk.LEFT)
        self.licks_entry = tk.Entry(self.num_licks_frame, font=self.font_style, width=5)
        self.licks_entry.insert(0,"2")
        self.licks_entry.pack(side=tk.LEFT, padx=10)
        self.num_licks_frame.pack(anchor=tk.W, padx=10, pady=10)

#####################################################################
        
        self.time_licks_frame = tk.Frame(self.content)
        self.time_licks_label = tk.Label(self.time_licks_frame, text="time to count licks after the stimulus (sec):", font=self.font_style)
        self.time_licks_label.pack(side=tk.LEFT)
        self.time_licks_entry = tk.Entry(self.time_licks_frame, font=self.font_style, width=5)
        self.time_licks_entry.insert(0,"2")
        self.time_licks_entry.pack(side=tk.LEFT, padx=10)
        self.time_licks_frame.pack(anchor=tk.W, padx=10, pady=10)
        
#####################################################################
        
        self.time_open_valve_frame = tk.Frame(self.content)
        self.time_open_valve_label = tk.Label(self.time_open_valve_frame, text="open valve (reward) duration (sec):", font=self.font_style)
        self.time_open_valve_label.pack(side=tk.LEFT)
        self.time_open_valve_entry = tk.Entry(self.time_open_valve_frame, font=self.font_style, width=5)
        self.time_open_valve_entry.insert(0,"0.015")
        self.time_open_valve_entry.pack(side=tk.LEFT, padx=10)
        self.time_open_valve_frame.pack(anchor=tk.W, padx=10, pady=10)

#####################################################################
        
        self.time_open_odor_frame = tk.Frame(self.content)
        self.time_open_odor_label = tk.Label(self.time_open_odor_frame, text="open odor (stimulus) duration (sec):", font=self.font_style)
        self.time_open_odor_label.pack(side=tk.LEFT)
        self.time_open_odor_entry = tk.Entry(self.time_open_odor_frame, font=self.font_style, width=5)
        self.time_open_odor_entry.insert(0,"0.5")
        self.time_open_odor_entry.pack(side=tk.LEFT, padx=10)
        self.time_open_odor_frame.pack(anchor=tk.W, padx=10, pady=10)

#####################################################################
        
        self.load_odor_duration_frame = tk.Frame(self.content)
        self.load_odor_duration_label = tk.Label(self.load_odor_duration_frame, text="load odor duration (sec):", font=self.font_style)
        self.load_odor_duration_label.pack(side=tk.LEFT)
        self.load_odor_duration_entry = tk.Entry(self.load_odor_duration_frame, font=self.font_style, width=5)
        self.load_odor_duration_entry.insert(0,"0")
        self.load_odor_duration_entry.pack(side=tk.LEFT, padx=10)
        self.load_odor_duration_frame.pack(anchor=tk.W, padx=10, pady=10)

#####################################################################
        
        self.timeout_punishment_frame = tk.Frame(self.content)
        self.timeout_punishment_label = tk.Label(self.timeout_punishment_frame, text="timeout (punishment) duration (sec):", font=self.font_style)
        self.timeout_punishment_label.pack(side=tk.LEFT)
        self.timeout_punishment_entry = tk.Entry(self.timeout_punishment_frame, font=self.font_style, width=5)
        self.timeout_punishment_entry.insert(0,"5")
        self.timeout_punishment_entry.pack(side=tk.LEFT, padx=10)
        self.timeout_punishment_frame.pack(anchor=tk.W, padx=10, pady=10)

##################################################################### maybe remove this block after sesitivity curve experiment

        self.system_response_probability_frame = tk.Frame(self.content)
        self.system_response_probability_label = tk.Label(self.system_response_probability_frame, text="system response probability (%):", font=self.font_style)
        self.system_response_probability_label.pack(side=tk.LEFT)
        self.system_response_probability_entry = tk.Entry(self.system_response_probability_frame, font=self.font_style, width=5)
        self.system_response_probability_entry.insert(0, "80")
        self.system_response_probability_entry.pack(side=tk.LEFT, padx=10)
        self.system_response_probability_frame.pack(anchor=tk.W, padx=10, pady=10)

#####################################################################
        self.ITI_display_option = tk.StringVar(value='1')  # Default to 1

        # Radiobuttons frame
        self.ITI_radiobuttons_frame = tk.Frame(self.content)
        self.ITI_radiobuttons_frame.pack(anchor=tk.W, padx=10, pady=10)
        self.ITI_custom_input_label = tk.Label(self.ITI_radiobuttons_frame, text="ITI:", font=self.font_style)
        self.ITI_custom_input_label.pack(anchor=tk.W)
        # Radiobuttons with command to trigger display of entry field
        tk.Radiobutton(self.ITI_radiobuttons_frame, text="exit and enter", variable=self.ITI_display_option, value='1',
                       font=self.font_style, command=self.ITI_show_entry_field).pack(anchor=tk.W)

        # Radiobutton with associated entry field
        self.ITI_bin_size_frame = tk.Frame(self.ITI_radiobuttons_frame)
        self.ITI_bin_size_radiobutton = tk.Radiobutton(self.ITI_bin_size_frame, text="By time",
                                                   variable=self.ITI_display_option, value='2',
                                                   font=self.font_style, command=self.ITI_show_entry_field)
        self.ITI_bin_size_radiobutton.pack(side=tk.LEFT)

        # Entry field for custom bin size (initially hidden)
        self.ITI_bin_size_entry = tk.Entry(self.ITI_bin_size_frame, font=self.font_style, width=5)
        self.ITI_bin_size_entry.pack(side=tk.LEFT, padx=5)
        self.ITI_bin_size_entry.pack_forget()  # Hide initially
        self.ITI_bin_size_frame.pack(anchor=tk.W)

#####################################################################
        tk.Label(
            self.content,
            text="RD parameters",
            font=("Helvetica", 14, "bold"),
        ).pack(anchor=tk.W, padx=10, pady=(16, 4))

        self.pre_rd_extra_lick_entry = self._add_rd_entry(
            "extra lick time after stimulus (sec):",
            "0.1",
            padx=10,
        )
        self.rd_lick_threshold_entry = self._add_rd_entry(
            "RD lick threshold:",
            "1",
            padx=10,
        )

        tk.Label(
            self.content,
            text="Expert",
            font=("Helvetica", 13, "bold"),
        ).pack(anchor=tk.W, padx=18, pady=(8, 2))
        self.expert_rd_entry = self._add_rd_entry("RD duration (sec):", "1")
        self.expert_rd_sd_entry = self._add_rd_entry("RD SD (sec):", "0.1")
        self.expert_rd_min_entry = self._add_rd_entry("minimum RD (sec):", "0.06")
        self.expert_rd_max_entry = self._add_rd_entry("maximum RD (sec):", "2")

        tk.Label(
            self.content,
            text="Learner",
            font=("Helvetica", 13, "bold"),
        ).pack(anchor=tk.W, padx=18, pady=(10, 2))
        self.learner_initial_rd_entry = self._add_rd_entry("initial RD (sec):", "0.2")
        self.learner_rd_step_entry = self._add_rd_entry("step (sec):", "0.01")
        self.learner_rd_min_entry = self._add_rd_entry("minimum RD (sec):", "0.06")
        self.learner_rd_max_entry = self._add_rd_entry("maximum RD (sec):", "2")

###################################################################
    def _build_scrollable_content(self):
        self.canvas = tk.Canvas(self.root, highlightthickness=0)
        self.scrollbar = ttk.Scrollbar(self.root, orient="vertical", command=self.canvas.yview)
        self.content = tk.Frame(self.canvas)
        self.content.bind(
            "<Configure>",
            lambda _event: self.canvas.configure(scrollregion=self.canvas.bbox("all")),
        )
        self.canvas_window = self.canvas.create_window((0, 0), window=self.content, anchor="nw")
        self.canvas.configure(yscrollcommand=self.scrollbar.set)
        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.canvas.bind("<Configure>", self._fit_content_width)
        self.canvas.bind("<Enter>", self._bind_mousewheel)
        self.canvas.bind("<Leave>", self._unbind_mousewheel)

    def _fit_content_width(self, event):
        self.canvas.itemconfig(self.canvas_window, width=event.width)

    def _bind_mousewheel(self, _event):
        self.canvas.bind_all("<MouseWheel>", self._on_mousewheel)

    def _unbind_mousewheel(self, _event):
        self.canvas.unbind_all("<MouseWheel>")

    def _on_mousewheel(self, event):
        self.canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    def _add_rd_entry(self, label_text, default_value, padx=28):
        frame = tk.Frame(self.content)
        label = tk.Label(frame, text=label_text, font=self.font_style)
        label.pack(side=tk.LEFT)
        entry = tk.Entry(frame, font=self.font_style, width=6)
        entry.insert(0, default_value)
        entry.pack(side=tk.LEFT, padx=10)
        frame.pack(anchor=tk.W, padx=padx, pady=4)
        return entry

    def start_trial_show_entry_field(self):
        """Show entry field only when 'By Bin Size' is selected."""
        if self.start_trial_display_option.get() == '2':  # Show entry if "By Bin Size" is selected
            self.start_trial_bin_size_entry.pack(side=tk.LEFT, padx=5)
        else:  # Hide entry for other options
            self.start_trial_bin_size_entry.pack_forget()
            
    def ITI_show_entry_field(self):
        """Show entry field only when 'By Bin Size' is selected."""
        if self.ITI_display_option.get() == '2':  # Show entry if "By Bin Size" is selected
            self.ITI_bin_size_entry.pack(side=tk.LEFT, padx=5)
        else:  # Hide entry for other options
            self.ITI_bin_size_entry.pack_forget()

# Example usage
def run():
    root = tk.Tk()
    app = ParametersApp(root)
    root.mainloop()
if __name__ == "__main__":
    run()
    # root = tk.Tk()
    # app = App(root)
    # root.mainloop()
