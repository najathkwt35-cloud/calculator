from tkinter import *

root = Tk()
root.title("Calculator")
root.geometry("380x600")
root.configure(bg="#09090B")
root.resizable(False, False)

memory = [0]

display_frame = Frame(root, bg="#1a1a2e", highlightbackground="#ffffff08",
                      highlightthickness=1)
display_frame.pack(fill="x", padx=16, pady=(20, 10))

expression_label = Label(display_frame, text="",
                         font=("Segoe UI", 13),
                         bg="#1a1a2e", fg="#94A3B8",
                         anchor="e")
expression_label.pack(fill="x", padx=16, pady=(14, 0))

result_label = Label(display_frame, text="0",
                     font=("Segoe UI", 38, "bold"),
                     bg="#1a1a2e", fg="white",
                     anchor="e")
result_label.pack(fill="x", padx=16, pady=(4, 16))

current = "0"
prev = ""
op = None
reset_next = False

def update_display():
    result_label.config(text=current)
    if op and prev:
        sym = {'/': '÷', '*': '×', '-': '−', '+': '+'}
        expression_label.config(text=f"{prev} {sym.get(op, op)}")
    else:
        expression_label.config(text="")

def press_number(val):
    global current, reset_next
    if reset_next:
        current = val
        reset_next = False
    elif current == "0" and val != ".":
        current = val
    else:
        if val == "." and "." in current:
            return
        current += val
    update_display()

def press_operator(new_op):
    global prev, op, reset_next, current
    if op and not reset_next:
        calculate()
    prev = current
    op = new_op
    reset_next = True
    update_display()

def calculate():
    global current, prev, op, reset_next
    if not op or not prev:
        return
    a, b = float(prev), float(current)
    if op == '+': res = a + b
    elif op == '-': res = a - b
    elif op == '*': res = a * b
    elif op == '/':
        res = "Error" if b == 0 else a / b
    else:
        return
    if res == "Error":
        current = "Error"
    else:
        current = str(round(res, 10))
        if '.' in current:
            current = current.rstrip('0').rstrip('.')
    expression_label.config(text=f"{prev} {op} {current} =")
    prev = ""
    op = None
    reset_next = True
    update_display()

def clear():
    global current, prev, op, reset_next
    current = "0"
    prev = ""
    op = None
    reset_next = False
    update_display()

def delete_last():
    global current, reset_next
    if reset_next:
        return
    current = current[:-1] if len(current) > 1 else "0"
    update_display()

def percent():
    global current
    current = str(float(current) / 100)
    update_display()

def negate():
    global current
    current = str(-float(current))
    update_display()

def mem_clear(): memory[0] = 0
def mem_recall():
    global current
    current = str(memory[0])
    update_display()
def mem_add(): memory[0] += float(current)
def mem_sub(): memory[0] -= float(current)

buttons = [
    [('MC', mem_clear), ('MR', mem_recall), ('M+', mem_add), ('M-', mem_sub)],
    [('AC', clear), ('DEL', delete_last), ('%', percent), ('÷', lambda: press_operator('/'))],
    [('7', lambda: press_number('7')), ('8', lambda: press_number('8')), ('9', lambda: press_number('9')), ('×', lambda: press_operator('*'))],
    [('4', lambda: press_number('4')), ('5', lambda: press_number('5')), ('6', lambda: press_number('6')), ('−', lambda: press_operator('-'))],
    [('1', lambda: press_number('1')), ('2', lambda: press_number('2')), ('3', lambda: press_number('3')), ('+', lambda: press_operator('+'))],
    [('±', negate), ('0', lambda: press_number('0')), ('.', lambda: press_number('.')), ('=', calculate)],
]

color_map = {
    'op':    ('#2563EB', 'white'),
    'func':  ('#1a1a2e', '#94A3B8'),
    'num':   ('#1e1e30', 'white'),
    'eq':    ('#22C55E', 'white'),
}

for row in buttons:
    frame = Frame(root, bg="#09090B")
    frame.pack(expand=True, fill="both", padx=8, pady=3)

    for text, cmd in row:
        if text in ('÷', '×', '−', '+', '%'):
            bg, fg = color_map['op']
        elif text in ('MC', 'MR', 'M+', 'M-'):
            bg, fg = color_map['func']
        elif text == '=':
            bg, fg = color_map['eq']
        elif text in ('AC', 'DEL'):
            bg, fg = color_map['func']
        else:
            bg, fg = color_map['num']

        b = Button(frame, text=text,
                   font=("Segoe UI", 17, "bold"),
                   bg=bg, fg=fg,
                   activebackground=fg,
                   activeforeground=bg,
                   bd=0, relief="flat",
                   command=cmd)
        b.pack(side="left", expand=True, fill="both", padx=3, pady=3, ipady=10)

root.mainloop()
