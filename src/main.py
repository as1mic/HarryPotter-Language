from lexer import BasicLexer, InterpreterError, ReturnException, Colorizer
from parser import BasicParser
from executor import BasicExecute

def repl():
    lexer = BasicLexer()
    parser = BasicParser()
    env = {}
    funcs = {}

    print("HarryPotter Language")

    while True:
        try:
            raw = input("HP > ")
            print("» " + Colorizer.highlight(raw))
            text = raw
        except EOFError:
            break

        if not text.strip():
            continue

        try:
            tokens = lexer.tokenize(text + "\n")
            tree = parser.parse(tokens)
            BasicExecute(tree, env, funcs)
        except InterpreterError as e:
            print("Runtime error:", e)
        except Exception as e:
            print("Error:", e)


if __name__ == "__main__":
    repl()
