# ===========================
# DFA Model - DO NOT MODIFY
# ===========================

class DFASimulator:
    def __init__(self, transitions, start_state, accept_states):
        self.transitions = transitions
        self.start_state = start_state
        self.accept_states = set(accept_states)
        self.reset("")

    def reset(self, input_string):
        self.input_string = input_string
        self.current_state = self.start_state
        self.position = 0
        self.halted = False
        self.invalid = False

    def step(self):
        if self.halted or self.invalid:
            return

        if self.position >= len(self.input_string):
            self.halted = True
            return

        symbol = self.input_string[self.position]
        next_state = self.transitions.get(self.current_state, {}).get(symbol)

        if next_state is None:
            self.invalid = True
            return

        self.current_state = next_state
        self.position += 1

    def run_to_halt(self):
        while not self.halted and not self.invalid:
            self.step()

    def is_accepting(self):
        return self.halted and not self.invalid and self.current_state in self.accept_states

DFA_MACHINES = {
    0: { # odd 1s, even 0s
        "name": "odd ones / even zeros",
        "transitions": {
            0: {'0': 2, '1': 1},
            1: {'0': 3, '1': 0},
            2: {'0': 0, '1': 3},
            3: {'0': 1, '1': 2},
        },
        "start_state": 0,
        "accept_states": {1},
    },
    1: {  # even 1s, odd 0s
        "name": "even ones / odd zeros",
        "transitions": {
            0: {'0': 2, '1': 1},
            1: {'0': 3, '1': 0},
            2: {'0': 0, '1': 3},
            3: {'0': 1, '1': 2},
        },
        "start_state": 0,
        "accept_states": {2},
    },
    2: {  # even 1s, even 0s  (this matches your EvenEvenDFASimulator)
        "name": "even ones / even zeros",
        "transitions": {
            0: {'0': 1, '1': 2},
            1: {'0': 0, '1': 3},
            2: {'0': 3, '1': 0},
            3: {'0': 2, '1': 1},
        },
        "start_state": 0,
        "accept_states": {0},
    },
    3: {  # odd 1s, odd 0s
        "name": "odd ones / odd zeros",
        "transitions": {
            0: {'0': 2, '1': 1},
            1: {'0': 3, '1': 0},
            2: {'0': 0, '1': 3},
            3: {'0': 1, '1': 2},
        },
        "start_state": 0,
        "accept_states": {3},
    },
}