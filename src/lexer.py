from sly import Lexer, Parser
from colorama import Fore, Style, init

init(autoreset=True)

#COLORIZER
class Colorizer:
    KEYWORDS = {
        'if', 'else', 'while',
        'true', 'false', 'and', 'or', 'not',
        'lumos', 'accio', 'expelliarmus',

        # DARK MAGIC
        'avada', 'kedavra', 'imperio',
        'crucio', 'confringo', 'diffindo',
        'legilimens', 'obliviate',
        'morsmordre'
    }

    @staticmethod
    def highlight(text):
        import re

        # Strings
        text = re.sub(
            r'"[^"]*"',
            lambda m: Fore.YELLOW + m.group(0) + Style.RESET_ALL,
            text
        )

        # Numbers
        text = re.sub(
            r'\b\d+\b',
            lambda m: Fore.CYAN + m.group(0) + Style.RESET_ALL,
            text
        )

        # Keywords / spells
        def kw(m):
            w = m.group(0)
            if w.lower() in Colorizer.KEYWORDS:
                return Fore.MAGENTA + w + Style.RESET_ALL
            return w

        text = re.sub(
            r'\b[a-zA-Z_][a-zA-Z0-9_]*\b',
            kw,
            text
        )

        # Operators
        text = re.sub(
            r'==|!=|<=|>=|=|\+|\-|\*|/|<|>',
            lambda m: Fore.GREEN + m.group(0) + Style.RESET_ALL,
            text
        )

        # Comments
        text = re.sub(
            r'//.*',
            lambda m: Fore.LIGHTBLACK_EX + m.group(0) + Style.RESET_ALL,
            text
        )

        return text
    
#ERRORS
class InterpreterError(Exception):
    pass


class ReturnException(Exception):
    pass

#LEXER
class BasicLexer(Lexer):
    tokens = {
        'NAME', 'NUMBER', 'STRING',
        'LUMOS', 'ACCIO', 'EXPELLIARMUS',
        'TRUE', 'FALSE', 'AND', 'OR', 'NOT',
        'EQ', 'NE', 'LE', 'GE', 'LT', 'GT',
        'IF', 'ELSE', 'WHILE',

        # Dark magic
        'AVADA', 'KEDAVRA', 'IMPERIO',
        'CRUCIO', 'CONFRINGO', 'DIFFINDO',
        'LEGILIMENS', 'OBLIVIATE',
        'MORSMORDRE'
    }

    keywords = {
        'lumos': 'LUMOS', 'accio': 'ACCIO', 'expelliarmus': 'EXPELLIARMUS',
        'if': 'IF', 'else': 'ELSE', 'while': 'WHILE',
        'true': 'TRUE', 'false': 'FALSE',
        'True': 'TRUE', 'False': 'FALSE',
        'and': 'AND', 'or': 'OR', 'not': 'NOT',

        # Dark magic
        'avada': 'AVADA',
        'kedavra': 'KEDAVRA',
        'imperio': 'IMPERIO',
        'crucio': 'CRUCIO',
        'confringo': 'CONFRINGO',
        'diffindo': 'DIFFINDO',
        'legilimens': 'LEGILIMENS',
        'obliviate': 'OBLIVIATE',
        'morsmordre': 'MORSMORDRE'
    }

    literals = { '=', '+', '-', '/', '*', '(', ')', ',', ':', }

    ignore = ' \t'

    @_(r'"[^"]*"')
    def STRING(self, t):
        t.value = t.value[1:-1]
        return t

    EQ = r'=='
    NE = r'!='
    LE = r'<='
    GE = r'>='
    LT = r'<'
    GT = r'>'

    @_(r'\d+')
    def NUMBER(self, t):
        t.value = int(t.value)
        return t

    @_(r'//.*')
    def COMMENT(self, t):
        pass

    @_(r'\n+')
    def newline(self, t):
        self.lineno += t.value.count("\n")

    @_(r'[a-zA-Z_][a-zA-Z0-9_]*')
    def NAME(self, t):
        if t.value in self.keywords:
            t.type = self.keywords[t.value]
        return t