import random
from lexer import InterpreterError, ReturnException

class BasicExecute:
    def __init__(self, tree, env, funcs):
        self.env = env
        self.funcs = funcs
        self.walk(tree)

    def walk(self, node):
        if node is None:
            return

        if isinstance(node, list):
            for s in node:
                self.walk(s)
            return

        if isinstance(node, (int, float, str)):
            return node

        t = node[0]

        if t == 'program':
            return self.walk(node[1])
        if t == 'expr_stmt':
            return self.walk(node[1])

        # Variables
        if t == 'var':
            if node[1] not in self.env:
                raise InterpreterError(f"Undefined variable {node[1]}")
            return self.env[node[1]]

        # Literals
        if t == 'num':
            return node[1]
        if t == 'str':
            return node[1]
        if t == 'bool':
            return node[1]

        # Operators
        if t == 'neg':
            return -self.walk(node[1])
        if t == 'not':
            return not self.walk(node[1])
        if t == 'add':
            return self.walk(node[1]) + self.walk(node[2])
        if t == 'sub':
            return self.walk(node[1]) - self.walk(node[2])
        if t == 'mul':
            return self.walk(node[1]) * self.walk(node[2])
        if t == 'div':
            return self.walk(node[1]) / self.walk(node[2])
        if t == 'eq':
            return self.walk(node[1]) == self.walk(node[2])
        if t == 'ne':
            return self.walk(node[1]) != self.walk(node[2])
        if t == 'lt':
            return self.walk(node[1]) < self.walk(node[2])
        if t == 'le':
            return self.walk(node[1]) <= self.walk(node[2])
        if t == 'gt':
            return self.walk(node[1]) > self.walk(node[2])
        if t == 'ge':
            return self.walk(node[1]) >= self.walk(node[2])
        if t == 'and':
            return self.walk(node[1]) and self.walk(node[2])
        if t == 'or':
            return self.walk(node[1]) or self.walk(node[2])

        # Variable assignment
        if t == 'var_assign':
            self.env[node[1]] = self.walk(node[2])
            return

        # Builtin print
        if t == 'print':
            print(self.walk(node[1]))
            return

        # Input
        if t == 'input':
            v = input(f"{node[1]}: ")
            try:
                v = int(v)
            except:
                try:
                    v = float(v)
                except:
                    pass
            self.env[node[1]] = v
            return v

        # STOP
        if t == 'stop':
            print("Dark Mark rises...")
            exit(0)

        # Arrays
        if t == 'array_create':
            self.env[node[1]] = []
            return

        if t == 'array_push':
            self.env[node[1]].append(self.walk(node[2]))
            return

        if t == 'array_pop':
            self.env[node[1]].pop()
            return
        
        if t == 'array_get_stmt':
            arr = self.env[node[1]]
            idx = self.walk(node[2])
            print(arr[idx])
            return

        if t == 'array_get':
            arr = self.env[node[1]]
            idx = self.walk(node[2])
            return arr[idx]

        if t == 'array_set':
            arr = self.env[node[1]]
            idx = self.walk(node[2])
            val = self.walk(node[3])
            arr[idx] = val
            return

        # Functions
        if t == 'func_def':
            # node[1] = name, node[2] = params, node[3] = body (statements)
            self.funcs[node[1]] = (node[2], node[3])
            return

        if t == 'func_call':
            name = node[1]
            if name not in self.funcs:
                raise InterpreterError(f"Undefined function: {name}")

            params, body = self.funcs[name]
            args_nodes = node[2]

            if len(params) != len(args_nodes):
                raise InterpreterError("Argument count mismatch")

            saved_env = self.env.copy()
            new_env = self.env.copy()

            for p, a in zip(params, args_nodes):
                new_env[p] = self.walk(a)

            self.env = new_env

            try:
                self.walk(body)
                result = None
            except ReturnException as e:
                result = e.args[0]

            self.env = saved_env
            return result

        if t == 'return':
            val = self.walk(node[1])
            raise ReturnException(val)

        # Control flow
        if t == 'if':
            if self.walk(node[1]):
                self.walk(node[2])
            return

        if t == 'ifelse':
            if self.walk(node[1]):
                self.walk(node[2])
            else:
                self.walk(node[3])
            return

        if t == 'if_block':
            if self.walk(node[1]):
                self.walk(node[2])
            return

        if t == 'ifelse_block':
            if self.walk(node[1]):
                self.walk(node[2])
            else:
                self.walk(node[3])
            return

        if t == 'while':
            while self.walk(node[1]):
                self.walk(node[2])
            return

        if t == 'while_block':
            while self.walk(node[1]):
                self.walk(node[2])
            return