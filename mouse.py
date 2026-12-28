import csv
import os
import random
import level
class Mouse:
    def __init__(self, mouse_id: str, level: str, mouse_type: str = "Learner"):
        self.id = mouse_id
        self.level = level
        self.mouse_type = mouse_type
        self.current_rd = None
        self.previous_trial_value = None
        self.previous_rd_success = None

    def update_level(self, new_level: 'Level'):
        self.level = new_level

    def get_id(self):
        return self.id

    def get_level(self):
        return self.level

    def get_type(self):
        return self.mouse_type

    def is_expert(self):
        return self.mouse_type == "Expert"

    def get_current_rd(self):
        return self.current_rd

    def set_current_rd(self, rd_duration):
        self.current_rd = None if rd_duration is None else float(rd_duration)

    def save_previous_trial(self, trial_value, rd_success):
        self.previous_trial_value = trial_value
        self.previous_rd_success = rd_success

    def prepare_rd_for_trial(self, exp_params):
        if self.is_expert():
            mean_rd = float(exp_params["expert_rd_duration"])
            rd_sd = float(exp_params.get("expert_rd_sd", 0) or 0)
            minimum = float(exp_params.get("expert_rd_minimum", 0.06))
            maximum = float(exp_params.get("expert_rd_maximum", 2))
            sampled_rd = random.gauss(mean_rd, rd_sd) if rd_sd > 0 else mean_rd
            self.current_rd = min(maximum, max(minimum, round(sampled_rd, 4)))
            return self.current_rd

        if self.current_rd is None:
            self.current_rd = float(exp_params["learner_initial_rd"])

        if self.previous_trial_value == "go":
            step = float(exp_params["learner_rd_step"])
            minimum = float(exp_params["learner_rd_minimum"])
            maximum = float(exp_params["learner_rd_maximum"])
            if self.previous_rd_success:
                self.current_rd = min(maximum, round(self.current_rd + step, 4))
            else:
                self.current_rd = max(minimum, round(self.current_rd - step, 4))

        return self.current_rd


def _rd_success_from_value(value):
    return str(value).strip().lower() == "yes"


def restore_mice_rd_from_trial_file(mice_dict, txt_file_path, exp_params):
    last_trials = {}
    if txt_file_path and os.path.exists(txt_file_path) and os.path.getsize(txt_file_path) > 0:
        with open(txt_file_path, newline="") as file:
            reader = csv.DictReader(file)
            if reader.fieldnames and "rd_duration" in reader.fieldnames and "RD_success" in reader.fieldnames:
                for row in reader:
                    mouse_id = str(row.get("mouse ID", "")).strip()
                    if mouse_id:
                        last_trials[mouse_id] = row

    for mouse_id, mouse in (mice_dict or {}).items():
        last_trial = last_trials.get(str(mouse_id))
        if mouse.is_expert():
            mouse.set_current_rd(exp_params["expert_rd_duration"])
            if last_trial is not None:
                mouse.save_previous_trial(
                    last_trial.get("go\\no-go"),
                    _rd_success_from_value(last_trial.get("RD_success", "")),
                )
            continue

        if last_trial is None or last_trial.get("rd_duration") in (None, ""):
            mouse.set_current_rd(exp_params["learner_initial_rd"])
            mouse.save_previous_trial(None, None)
            continue

        mouse.set_current_rd(last_trial.get("rd_duration"))
        mouse.save_previous_trial(
            last_trial.get("go\\no-go"),
            _rd_success_from_value(last_trial.get("RD_success", "")),
        )

