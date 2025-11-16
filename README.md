# HarryPotter Language

A small interpreted toy language inspired by magic spells from the Harry Potter universe.  
The project includes a **lexer**, **parser**, **executor**, and a **REPL-like main runner**, implemented using the `sly` library.

---

## ✨ Features

### Variables
x = 10  
expelliarmus x = 20 // alternative assignment

### Printing
lumos x

### Input
accio a

### Arithmetic & Logic
x = 5 + 10 * 2  
lumos x > 10

### Arrays
crucio arr            // create array  
confringo arr 10      // push  
confringo arr 20  
legilimens arr 0      // print element  
obliviate arr 0 99    // arr[0] = 99  
diffindo arr          // pop  

### Functions
avada sum(a, b):  
kedavra a + b  

lumos imperio sum(10, 20)

### Control Flow
if x > 5: lumos "big"  
else: lumos "small"

while x < 5:  
    x = x + 1

### Stop Execution
morsmordre

### Syntax Highlighting
The console REPL uses **Colorama** to colorize:
- keywords  
- numbers  
- operators  
- strings  
- comments  

---

## 📁 Project Structure

src/  
│  
├── lexer.py        # Lexer + tokens + colorizer + errors  
├── parser.py       # Parser grammar  
├── executor.py     # Interpreter / AST executor  
├── main.py         # Entry point (REPL-like interpreter)  
│  
└── README.md  

---

## ▶️ Running the Language

### 1. Install dependencies
```
pip install sly colorama
```

### 2. Run the interpreter
```
python main.py
```

### 3. Use the REPL
Example:
```
HP > x = 5
HP > lumos x
» 5
HP > avada double(a): kedavra a * 2
HP > lumos imperio double(10)
» 20
```

---

## 📦 How it Works

- `lexer.py` tokenizes input using SLY’s `Lexer`.  
- `parser.py` converts tokens into an AST.  
- `executor.py` walks the AST and executes language commands.  
- `main.py` provides a simple REPL + syntax highlighting.  

---

## 🧙‍♂️ Requirements

- Python 3.8+  
- sly  
- colorama  

---

## 📌 License

MIT License.  
This is a toy educational project.

---

## ✨ Author

Developed for fun and learning by **Asim Aliev**