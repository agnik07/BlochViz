import tkinter
from tkinter import LEFT, END, DISABLED, NORMAL
import numpy as np
from qiskit import QuantumCircuit
from qiskit.visualization import visualize_transition

# Define Window
root = tkinter.Tk()
root.title('Quantum Glasses')
root.geometry('420x600')
root.resizable(0, 0)

# Define colors and fonts
background = '#2c94c8'
buttons = '#834558'
special_buttons = '#bc3454'
button_font = ('Arial', 18)
display_font = ('Arial', 32)

# Initialize the Quantum Circuit
def initialize_circuit():
    global circuit
    circuit = QuantumCircuit(2)  # Now 2 qubits to support multi-qubit gates

initialize_circuit()
theta = 0

def display_gate(gate_input):
    display.insert(END, gate_input)

def change_theta(num, window, circuit, key):
    global theta
    theta = num * np.pi
    if key == 'x':
        circuit.rx(theta, 0)
    elif key == 'y':
        circuit.ry(theta, 0)
    else:
        circuit.rz(theta, 0)
    theta = 0
    window.destroy()

def user_input(circuit, key):
    get_input = tkinter.Tk()
    get_input.title('Get Theta')
    get_input.geometry('360x160')
    get_input.resizable(0, 0)

    def add_button(text, row, col, value):
        tkinter.Button(get_input, height=2, width=10, bg=buttons, font=("Arial", 10),
                       text=text, command=lambda: change_theta(value, get_input, circuit, key)).grid(row=row, column=col)

    values = [("PI/4", 0.25), ("PI/2", 0.5), ("PI", 1.0), ("2*PI", 2.0),
              ("-PI/4", -0.25), ("-PI/2", -0.5), ("-PI", -1.0), ("-2*PI", -2.0)]

    for idx, (label, val) in enumerate(values):
        row, col = divmod(idx, 4)
        add_button(label, row, col, val)

    text_object = tkinter.Text(get_input, height=5, width=40, bg="black", fg="white")
    note = "Give THE VALUE FOR THETA\nRange: [-2*PI, 2*PI]"
    text_object.grid(row=2, column=0, columnspan=4)
    text_object.insert(END, note)

def multi_qubit_input(gate_type):
    window = tkinter.Toplevel(root)
    window.title(f'Select Qubits for {gate_type}')
    window.geometry('300x150')

    tkinter.Label(window, text="Control Qubit:").pack()
    control_entry = tkinter.Entry(window)
    control_entry.pack()

    tkinter.Label(window, text="Target Qubit:").pack()
    target_entry = tkinter.Entry(window)
    target_entry.pack()

    def apply_multi_gate():
        control = int(control_entry.get())
        target = int(target_entry.get())
        if gate_type == 'CNOT':
            circuit.cx(control, target)
        elif gate_type == 'CZ':
            circuit.cz(control, target)
        elif gate_type == 'SWAP':
            circuit.swap(control, target)
        elif gate_type == 'CH':
            circuit.ch(control, target)
        display_gate(gate_type)
        window.destroy()

    tkinter.Button(window, text="Apply", command=apply_multi_gate).pack()

# Layout

display_frame = tkinter.LabelFrame(root)
button_frame = tkinter.LabelFrame(root, bg='black')
display_frame.pack()
button_frame.pack(fill='both', expand=True)

display = tkinter.Entry(display_frame, width=120, font=display_font, bg=background, borderwidth=10, justify=LEFT)
display.pack(padx=3, pady=4)

# Single qubit gates
x_gate = tkinter.Button(button_frame, font=button_font, text='X', command=lambda: [display_gate('X'), circuit.x(0)])
y_gate = tkinter.Button(button_frame, font=button_font, bg=buttons, text='Y', command=lambda: [display_gate('Y'), circuit.y(0)])
z_gate = tkinter.Button(button_frame, font=button_font, bg=buttons, text='Z', command=lambda: [display_gate('Z'), circuit.z(0)])
x_gate.grid(row=0, column=0, ipadx=40, pady=1)
y_gate.grid(row=0, column=1, ipadx=40, pady=1)
z_gate.grid(row=0, column=2, ipadx=45, pady=1)

rx_gate = tkinter.Button(button_frame, font=button_font, bg=buttons, text='RX', command=lambda: [display_gate('Rx'), user_input(circuit, 'x')])
ry_gate = tkinter.Button(button_frame, font=button_font, bg=buttons, text='RY', command=lambda: [display_gate('Ry'), user_input(circuit, 'y')])
rz_gate = tkinter.Button(button_frame, font=button_font, bg=buttons, text='RZ', command=lambda: [display_gate('Rz'), user_input(circuit, 'z')])
rx_gate.grid(row=1, column=0, sticky='WE', pady=1)
ry_gate.grid(row=1, column=1, sticky='WE', pady=1)
rz_gate.grid(row=1, column=2, sticky='WE', pady=1)

s_gate = tkinter.Button(button_frame, font=button_font, bg=buttons, text='S', command=lambda: [display_gate('S'), circuit.s(0)])
sd_gate = tkinter.Button(button_frame, font=button_font, bg=buttons, text='SD', command=lambda: [display_gate('SD'), circuit.sdg(0)])
h_gate = tkinter.Button(button_frame, font=button_font, bg=buttons, text='H', command=lambda: [display_gate('H'), circuit.h(0)])
s_gate.grid(row=2, column=0, sticky='WE', pady=1)
sd_gate.grid(row=2, column=1, sticky='WE', pady=1)
h_gate.grid(row=2, column=2, sticky='WE', pady=1)

t_gate = tkinter.Button(button_frame, font=button_font, bg=buttons, text='T', command=lambda: [display_gate('T'), circuit.t(0)])
td_gate = tkinter.Button(button_frame, font=button_font, bg=buttons, text='TD', command=lambda: [display_gate('TD'), circuit.tdg(0)])
t_gate.grid(row=3, column=0, sticky='WE', pady=1)
td_gate.grid(row=3, column=1, sticky='WE', pady=1)

# Multi-qubit gates
cnot_button = tkinter.Button(button_frame, font=button_font, bg=buttons, text='CNOT', command=lambda: multi_qubit_input('CNOT'))
cz_button = tkinter.Button(button_frame, font=button_font, bg=buttons, text='CZ', command=lambda: multi_qubit_input('CZ'))
swap_button = tkinter.Button(button_frame, font=button_font, bg=buttons, text='SWAP', command=lambda: multi_qubit_input('SWAP'))
ch_button = tkinter.Button(button_frame, font=button_font, bg=buttons, text='CH', command=lambda: multi_qubit_input('CH'))
cnot_button.grid(row=4, column=0, sticky='WE', pady=1)
cz_button.grid(row=4, column=1, sticky='WE', pady=1)
swap_button.grid(row=4, column=2, sticky='WE', pady=1)
ch_button.grid(row=5, column=0, columnspan=3, sticky='WE', pady=1)

# Clear & Visualize buttons
def clear(circuit):
    display.delete(0, END)
    initialize_circuit()

def about():
    info = tkinter.Toplevel(root)
    info.title('About')
    info.geometry('650x470')
    info.resizable(0, 0)

    text = tkinter.Text(info, height=20, width=80)
    text.insert(END, """\nQuantum Glasses with multi-qubit gates!\nCreated by Agnik Dutta (Enhanced by ChatGPT)\nSingle-qubit & Multi-qubit gate visualization\n""")
    text.pack(fill='both', expand=True)

quit_btn = tkinter.Button(button_frame, font=button_font, bg=special_buttons, text='Quit', command=root.destroy)
visualize_btn = tkinter.Button(button_frame, font=button_font, bg=special_buttons, text='Visualize', command=lambda: [print("Visualize button pressed"), visualize_transition(circuit, root)])
clear_btn = tkinter.Button(button_frame, font=button_font, bg=special_buttons, text='Clear', command=lambda: clear(circuit))
about_btn = tkinter.Button(button_frame, font=button_font, bg=special_buttons, text='About', command=about)

quit_btn.grid(row=6, column=0, columnspan=1, sticky='WE', pady=1)
visualize_btn.grid(row=6, column=1, columnspan=1, sticky='WE', pady=1)
clear_btn.grid(row=7, column=0, columnspan=3, sticky='WE', pady=1)
about_btn.grid(row=8, column=0, columnspan=3, sticky='WE', pady=1)

root.mainloop()
