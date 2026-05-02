# MatLang Compiler

MatLang is a simple custom programming language and compiler built in Python.
It supports variable declarations, loops, and display statements, and can either interpret the code dynamically or compile it Ahead-Of-Time (AOT) to standard Python code.

## Language Syntax

```javascript
// Variable Declaration
dec limit = 10;
dec n = 1;

// Loop until 'n == limit' becomes true
until (n == limit) {
    display n;      // Print to console
    n = n + 1;      // Assignment and arithmetic
}
```

## Architecture

- **Lexical Analysis (`src/lexer/`)**: Scans code and generates tokens.
- **Syntax Analysis (`src/parser/`)**: A Recursive Descent parser that builds an AST.
- **Code Generation (`src/compiler/`)**: Traverses the AST and emits valid Python code.
- **Interpreter (`src/interpreter/`)**: A Tree-Walk engine to evaluate AST nodes dynamically.

## Usage

Run the compiler on a MatLang file:
```bash
python src/main.py examples/test_code.lang
```
This generates `output.py` and executes it.

To run using the interpreter instead:
```bash
python src/main.py examples/test_code.lang --interpret
```
