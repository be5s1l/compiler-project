import sys
import argparse
from src.lexer.scanner import Scanner
from src.parser.parser import Parser
from src.compiler.codegen import CodeGenerator
from src.interpreter.tree_walker import TreeWalker
from src.core.errors import CompilerError

def main():
    arg_parser = argparse.ArgumentParser(description="MatLang Compiler/Interpreter")
    arg_parser.add_argument("file", help="Path to the MatLang source file")
    arg_parser.add_argument("--interpret", action="store_true", help="Run the Tree-Walk Interpreter instead of compiling")
    
    args = arg_parser.parse_args()
    
    try:
        with open(args.file, 'r', encoding='utf-8') as f:
            source = f.read()
            
        print("=== Scanning ===")
        scanner = Scanner(source)
        tokens = scanner.scan_tokens()
        print(f"Scanned {len(tokens)} tokens.")
        
        print("=== Parsing ===")
        parser = Parser(tokens)
        ast = parser.parse()
        print("Parsed AST successfully.")
        
        if args.interpret:
            print("=== Interpreting ===")
            interpreter = TreeWalker()
            interpreter.interpret(ast)
        else:
            print("=== Compiling ===")
            codegen = CodeGenerator()
            python_code = codegen.generate(ast)
            
            output_file = "output.py"
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(python_code)
                
            print(f"Compilation successful. Generated '{output_file}'.")
            print("=== Execution Output ===")
            
            # Execute the generated python code within the same process context for testing
            exec_globals = {}
            exec(python_code, exec_globals)
            
    except CompilerError as e:
        print(f"\nError: {e}")
        sys.exit(1)
    except FileNotFoundError:
        print(f"Error: File '{args.file}' not found.")
        sys.exit(1)

if __name__ == "__main__":
    main()
