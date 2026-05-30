import tkinter as tk
import math

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title('May Tinh Bo Tui')
        self.root.geometry('340x520')
        self.root.resizable(False, False)
        self.root.configure(bg='#1a1a2e')

        self.current = ''
        self.operator = ''
        self.operand = None
        self.fresh_result = False
        self.expression = ''

        self._build_display()
        self._build_buttons()
        self.root.bind('<Key>', self._on_key)

    def _build_display(self):
        frame = tk.Frame(self.root, bg='#0a0f1e', padx=12, pady=10)
        frame.pack(fill='x', padx=16, pady=(16, 8))

        self.expr_var = tk.StringVar(value='')
        self.main_var = tk.StringVar(value='0')

        tk.Label(frame, textvariable=self.expr_var,
                 font=('Courier New', 11), fg='#52c4f6',
                 bg='#0a0f1e', anchor='e').pack(fill='x')

        tk.Label(frame, textvariable=self.main_var,
                 font=('Courier New', 28, 'bold'), fg='#e0f4ff',
                 bg='#0a0f1e', anchor='e').pack(fill='x')
        
    def _build_buttons(self):
        frame = tk.Frame(self.root, bg='#1a1a2e')
        frame.pack(padx=16, pady=8)

        layout = [
            [('C', self._clear, '#4a1530', '#ff8877'),
             ('DEL', self._delete, '#2a1a3a', '#c8a0f8'),
             ('x2', self._square, '#1a3020', '#6ee89a'),
             ('Vx', self._sqrt, '#1a3020', '#6ee89a')],
            [('7','7','#1e2d4a','#d0e8ff'), ('8','8','#1e2d4a','#d0e8ff'),
             ('9','9','#1e2d4a','#d0e8ff'), ('/','/', '#0e4d6e','#52c4f6')],
            [('4','4','#1e2d4a','#d0e8ff'), ('5','5','#1e2d4a','#d0e8ff'),
             ('6','6','#1e2d4a','#d0e8ff'), ('*','*','#0e4d6e','#52c4f6')],
            [('1','1','#1e2d4a','#d0e8ff'), ('2','2','#1e2d4a','#d0e8ff'),
             ('3','3','#1e2d4a','#d0e8ff'), ('-','-','#0e4d6e','#52c4f6')],
            [('0','0','#1e2d4a','#d0e8ff'), ('.','.',  '#1e2d4a','#d0e8ff'),
             ('+','+','#0e4d6e','#52c4f6'), ('=',self._equal,'#1b6ca8','#fff')],
        ]

        for r, row in enumerate(layout):
            for c, (label, action, bg, fg) in enumerate(row):
                if isinstance(action, str) and action in '0123456789.':
                    cmd = lambda a=action: self._press_num(a)
                elif isinstance(action, str) and action in '+-*/':
                    cmd = lambda a=action: self._press_op(a)
                else:
                    cmd = action
                btn = tk.Button(frame, text=label, width=6, height=2,
                                font=('Courier New', 13, 'bold'),
                                bg=bg, fg=fg, relief='flat',
                                activebackground=bg, activeforeground=fg,
                                command=cmd)
                btn.grid(row=r, column=c, padx=4, pady=4)
    def _on_key(self, event):
        k = event.keysym
        if k in '0123456789': self._press_num(k)
        elif k == 'period':   self._press_num('.')
        elif k == 'plus':     self._press_op('+')
        elif k == 'minus':    self._press_op('-')
        elif k == 'asterisk': self._press_op('*')
        elif k == 'slash':    self._press_op('/')
        elif k in ('Return', 'equal'): self._equal()
        elif k == 'BackSpace': self._delete()
        elif k.lower() == 'c': self._clear()

    def _press_num(self, digit):
        if self.fresh_result:
            self.current = ''
            self.fresh_result = False
        if digit == '.' and '.' in self.current:
            return  
        if self.current == '0' and digit != '.':
            self.current = digit
        else:
            self.current += digit
        self._update_display()

    def _press_op(self, op):
        if self.operator and not self.fresh_result:
            result = self._compute(float(self.operand), self.operator,
                                   float(self.current))
            if result is None:
                self._show_error()
                return
            self.operand = str(result)
            self.current = self._fmt(result)
        else:
             self.operand = self.current

        self.expression = self.current + ' ' + op
        self.operator = op
        self.fresh_result = True
        self._update_display()

    def _compute(self, a, op, b):
        if op == '+': return a + b
        if op == '-': return a - b
        if op == '*': return a * b
        if op == '/': return None if b == 0 else a / b
        return None

    def _equal(self):
        if not self.operator or self.operand is None: return
        a, b = float(self.operand), float(self.current)
        result = self._compute(a, self.operator, b)
        if result is None:
            self._show_error()
            return
        self.expression = f'{self._fmt(a)} {self.operator} {self._fmt(b)} ='
        self.current = self._fmt(result)
        self.operator = ''
        self.operand = None
        self.fresh_result = True
        self._update_display()

    def _clear(self):
        self.current = '0'
        self.operator = ''
        self.operand = None
        self.fresh_result = False
        self.expression = ''
        self._update_display()

    def _delete(self):
        if self.fresh_result: return
        self.current = self.current[:-1] or '0'
        self._update_display()

    def _square(self):
        n = float(self.current)
        result = n * n
        self.expression = f'({self._fmt(n)})2 ='
        self.current = self._fmt(result)
        self.fresh_result = True
        self._update_display()

    def _sqrt(self):
        n = float(self.current)
        if n < 0: self._show_error(); return
        result = math.sqrt(n)
        self.expression = f'V({self._fmt(n)}) ='
        self.current = self._fmt(result)
        self.fresh_result = True
        self._update_display()

    def _update_display(self):
        self.expr_var.set(self.expression)
        self.main_var.set(self.current or '0')

    def _fmt(self, n):
        s = round(float(n), 10)
        return str(int(s)) if s == int(s) else str(s)
    
    def _show_error(self):
        self.current = 'Loi!'
        self.expression = ''
        self.operator = ''
        self.operand = None
        self.fresh_result = True
        self._update_display()

if __name__ == '__main__':
    root = tk.Tk()
    app = Calculator(root)
    root.mainloop()