from src.lexer.token import TokenType
from src.parser.ast_nodes import (
    Program, VarDecl, Display, UntilLoop, 
    BinaryOp, Number, Identifier, Assignment, ExprStmt
)
from src.interpreter.environment import Environment
from src.core.errors import RuntimeError

class TreeWalker:
    def __init__(self):
        self.environment = Environment()

    def interpret(self, program: Program):
        try:
            self.execute(program)
        except RuntimeError as e:
            print(f"Runtime Error: {e.message}")

    def execute(self, stmt):
        stmt.accept(self)

    def evaluate(self, expr) -> any:
        return expr.accept(self)

    # Statements
    def visit_program(self, program: Program):
        for statement in program.statements:
            self.execute(statement)

    def visit_var_decl(self, stmt: VarDecl):
        value = None
        if stmt.initializer is not None:
            value = self.evaluate(stmt.initializer)
            
        self.environment.define(stmt.name.lexeme, value)

    def visit_expr_stmt(self, stmt: ExprStmt):
        self.evaluate(stmt.expression)

    def visit_display(self, stmt: Display):
        value = self.evaluate(stmt.expression)
        print(self.stringify(value))

    def visit_until_loop(self, stmt: UntilLoop):
        while not self.is_truthy(self.evaluate(stmt.condition)):
            for statement in stmt.body:
                self.execute(statement)

    # Expressions
    def visit_assignment(self, expr: Assignment):
        value = self.evaluate(expr.value)
        self.environment.assign(expr.name.lexeme, value)
        return value

    def visit_binary_op(self, expr: BinaryOp):
        left = self.evaluate(expr.left)
        right = self.evaluate(expr.right)

        op_type = expr.operator.type

        # Arithmetic
        if op_type == TokenType.PLUS:
            self.check_number_operands(expr.operator, left, right)
            return left + right
        elif op_type == TokenType.MINUS:
            self.check_number_operands(expr.operator, left, right)
            return left - right
        elif op_type == TokenType.STAR:
            self.check_number_operands(expr.operator, left, right)
            return left * right
        elif op_type == TokenType.SLASH:
            self.check_number_operands(expr.operator, left, right)
            if right == 0:
                raise RuntimeError("Division by zero.")
            return left / right
            
        # Comparison
        elif op_type == TokenType.GREATER:
            self.check_number_operands(expr.operator, left, right)
            return left > right
        elif op_type == TokenType.GREATER_EQUAL:
            self.check_number_operands(expr.operator, left, right)
            return left >= right
        elif op_type == TokenType.LESS:
            self.check_number_operands(expr.operator, left, right)
            return left < right
        elif op_type == TokenType.LESS_EQUAL:
            self.check_number_operands(expr.operator, left, right)
            return left <= right
        elif op_type == TokenType.EQUAL_EQUAL:
            return left == right
        elif op_type == TokenType.BANG_EQUAL:
            return left != right

        return None

    def visit_number(self, expr: Number):
        return expr.value

    def visit_identifier(self, expr: Identifier):
        return self.environment.get(expr.name)

    # Helpers
    def is_truthy(self, obj: any) -> bool:
        if obj is None: return False
        if isinstance(obj, bool): return obj
        return bool(obj)

    def stringify(self, obj: any) -> str:
        if obj is None: return "nil"
        if isinstance(obj, bool):
            return "true" if obj else "false"
        return str(obj)

    def check_number_operands(self, operator, left, right):
        if isinstance(left, (int, float)) and isinstance(right, (int, float)):
            return
        raise RuntimeError("Operands must be numbers.")
