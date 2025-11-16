from sly import Parser
from lexer import BasicLexer, InterpreterError, ReturnException

class BasicParser(Parser):
    tokens = BasicLexer.tokens

    precedence = (
        ('left', 'OR'),
        ('left', 'AND'),
        ('left', 'EQ', 'NE', 'LE', 'GE', 'LT', 'GT'),
        ('left', '+', '-'),
        ('left', '*', '/'),
        ('right', 'NOT'),
        ('right', 'UMINUS'),
    )

    # Program
    @_('statements')
    def program(self, p):
        return ('program', p.statements)

    # Multiple statements
    @_('statement')
    @_('statement statements')
    def statements(self, p):
        return [p.statement] if len(p) == 1 else [p.statement] + p.statements

    @_('simple_statement')
    def statement(self, p):
        return p.simple_statement

    @_('compound_statement')
    def statement(self, p):
        return p.compound_statement

    @_('expr')
    def statement(self, p):
        return ('expr_stmt', p.expr)

    # Simple statements
    @_('NAME "=" expr')
    def simple_statement(self, p):
        return ('var_assign', p.NAME, p.expr)

    @_('LUMOS expr')
    def simple_statement(self, p):
        return ('print', p.expr)

    @_('ACCIO NAME')
    def simple_statement(self, p):
        return ('input', p.NAME)

    @_('EXPELLIARMUS NAME "=" expr')
    def simple_statement(self, p):
        return ('var_assign', p.NAME, p.expr)

    @_('MORSMORDRE')
    def simple_statement(self, p):
        return ('stop',)

    # Arrays
    @_('CRUCIO NAME')
    def simple_statement(self, p):
        return ('array_create', p.NAME)

    @_('CONFRINGO NAME expr')
    def simple_statement(self, p):
        return ('array_push', p.NAME, p.expr)

    @_('DIFFINDO NAME')
    def simple_statement(self, p):
        return ('array_pop', p.NAME)

    @_('OBLIVIATE NAME expr expr')
    def simple_statement(self, p):
        return ('array_set', p.NAME, p.expr0, p.expr1)

    # Functions
    @_('AVADA NAME "(" parameters_opt ")" ":" statements')
    def compound_statement(self, p):
        return ('func_def', p.NAME, p.parameters_opt, p.statements)

    @_('KEDAVRA expr')
    def simple_statement(self, p):
        return ('return', p.expr)

    @_('')
    def parameters_opt(self, p):
        return []

    @_('parameters')
    def parameters_opt(self, p):
        return p.parameters

    @_('NAME')
    def parameters(self, p):
        return [p.NAME]

    @_('parameters "," NAME')
    def parameters(self, p):
        return p.parameters + [p.NAME]

    # Control Flow
    @_('IF expr ":" simple_statement')
    def compound_statement(self, p):
        return ('if', p.expr, p.simple_statement)

    @_('IF expr ":" simple_statement ELSE ":" simple_statement')
    def compound_statement(self, p):
        return ('ifelse', p.expr, p.simple_statement0, p.simple_statement1)

    @_('WHILE expr ":" simple_statement')
    def compound_statement(self, p):
        return ('while', p.expr, p.simple_statement)

    @_('IF expr ":" statements')
    def compound_statement(self, p):
        return ('if_block', p.expr, p.statements)

    @_('IF expr ":" statements ELSE ":" statements')
    def compound_statement(self, p):
        return ('ifelse_block', p.expr, p.statements0, p.statements1)

    @_('WHILE expr ":" statements')
    def compound_statement(self, p):
        return ('while_block', p.expr, p.statements)

    # Expressions
    @_('IMPERIO NAME "(" arguments_opt ")"')
    def expr(self, p):
        return ('func_call', p.NAME, p.arguments_opt)

    @_('')
    def arguments_opt(self, p):
        return []

    @_('arguments')
    def arguments_opt(self, p):
        return p.arguments

    @_('expr')
    def arguments(self, p):
        return [p.expr]

    @_('arguments "," expr')
    def arguments(self, p):
        return p.arguments + [p.expr]

    @_('expr "+" expr')
    def expr(self, p):
        return ('add', p.expr0, p.expr1)

    @_('expr "-" expr')
    def expr(self, p):
        return ('sub', p.expr0, p.expr1)

    @_('expr "*" expr')
    def expr(self, p):
        return ('mul', p.expr0, p.expr1)

    @_('expr "/" expr')
    def expr(self, p):
        return ('div', p.expr0, p.expr1)

    @_('expr EQ expr')
    def expr(self, p):
        return ('eq', p.expr0, p.expr1)

    @_('expr NE expr')
    def expr(self, p):
        return ('ne', p.expr0, p.expr1)

    @_('expr LT expr')
    def expr(self, p):
        return ('lt', p.expr0, p.expr1)

    @_('expr LE expr')
    def expr(self, p):
        return ('le', p.expr0, p.expr1)

    @_('expr GT expr')
    def expr(self, p):
        return ('gt', p.expr0, p.expr1)

    @_('expr GE expr')
    def expr(self, p):
        return ('ge', p.expr0, p.expr1)

    @_('expr AND expr')
    def expr(self, p):
        return ('and', p.expr0, p.expr1)

    @_('expr OR expr')
    def expr(self, p):
        return ('or', p.expr0, p.expr1)

    @_('"-" expr %prec UMINUS')
    def expr(self, p):
        return ('neg', p.expr)

    @_('NOT expr %prec NOT')
    def expr(self, p):
        return ('not', p.expr)

    @_('TRUE')
    def expr(self, p):
        return ('bool', True)

    @_('FALSE')
    def expr(self, p):
        return ('bool', False)

    @_('NUMBER')
    def expr(self, p):
        return ('num', p.NUMBER)

    @_('STRING')
    def expr(self, p):
        return ('str', p.STRING)

    @_('LEGILIMENS NAME expr')
    def expr(self, p):
        return ('array_get', p.NAME, p.expr)

    @_('NAME')
    def expr(self, p):
        return ('var', p.NAME)