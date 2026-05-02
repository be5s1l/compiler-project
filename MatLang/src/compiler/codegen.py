from src.lexer.token import TokenType
from src.parser.ast_nodes import (
    Program, VarDecl, Display, UntilLoop, 
    BinaryOp, Number, Identifier, Assignment, ExprStmt
)

class CodeGenerator:
    def __init__(self):
        self.output = []
        self.indent_level = 0

    def generate(self, program: Program) -> str:
        self.output = []
        self.indent_level = 0
        program.accept(self)
        return "\n".join(self.output)

    def emit(self, text: str):
        indent = "    " * self.indent_level
        self.output.append(f"{indent}{text}")

    def evaluate(self, expr) -> str:
        return expr.accept(self)

    # Statements
    def visit_program(self, program: Program):
        for stmt in program.statements:
            stmt.accept(self)

    def visit_var_decl(self, stmt: VarDecl):
        name = stmt.name.lexeme
        if stmt.initializer is not None:
            value = self.evaluate(stmt.initializer)
            self.emit(f"{name} = {value}")
        else:
            self.emit(f"{name} = None")

    def visit_display(self, stmt: Display):
        value = self.evaluate(stmt.expression)
        self.emit(f"print({value})")

    def visit_until_loop(self, stmt: UntilLoop):
        condition = self.evaluate(stmt.condition)
        self.emit(f"while not ({condition}):")
        self.indent_level += 1
        
        if not stmt.body:
            self.emit("pass")
        else:
            for statement in stmt.body:
                statement.accept(self)
                
        self.indent_level -= 1

    def visit_expr_stmt(self, stmt: ExprStmt):
        value = self.evaluate(stmt.expression)
        self.emit(value)

    # Expressions
    def visit_assignment(self, expr: Assignment):
        value = self.evaluate(expr.value)
        # Using walrus operator so it acts as an expression
        return f"({expr.name.lexeme} := {value})"

    def visit_binary_op(self, expr: BinaryOp):
        left = self.evaluate(expr.left)
        right = self.evaluate(expr.right)
        
        op_map = {
            TokenType.PLUS: "+",
            TokenType.MINUS: "-",
            TokenType.STAR: "*",
            TokenType.SLASH: "/",
            TokenType.GREATER: ">",
            TokenType.GREATER_EQUAL: ">=",
            TokenType.LESS: "<",
            TokenType.LESS_EQUAL: "<=",
            TokenType.EQUAL_EQUAL: "==",
            TokenType.BANG_EQUAL: "!="
        }
        
        op = op_map.get(expr.operator.type, "?")
        return f"({left} {op} {right})"

    def visit_number(self, expr: Number):
        return str(expr.value)

    def visit_identifier(self, expr: Identifier):
        return expr.name
