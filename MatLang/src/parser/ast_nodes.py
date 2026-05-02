from dataclasses import dataclass
from abc import ABC, abstractmethod

class Expr(ABC):
    @abstractmethod
    def accept(self, visitor):
        pass

class Stmt(ABC):
    @abstractmethod
    def accept(self, visitor):
        pass

@dataclass
class Number(Expr):
    value: int

    def accept(self, visitor):
        return visitor.visit_number(self)

@dataclass
class Identifier(Expr):
    name: str

    def accept(self, visitor):
        return visitor.visit_identifier(self)

@dataclass
class BinaryOp(Expr):
    left: Expr
    operator: 'Token'
    right: Expr

    def accept(self, visitor):
        return visitor.visit_binary_op(self)

@dataclass
class Assignment(Expr):
    name: 'Token'
    value: Expr

    def accept(self, visitor):
        return visitor.visit_assignment(self)

@dataclass
class ExprStmt(Stmt):
    expression: Expr

    def accept(self, visitor):
        return visitor.visit_expr_stmt(self)

@dataclass
class VarDecl(Stmt):
    name: 'Token'
    initializer: Expr

    def accept(self, visitor):
        return visitor.visit_var_decl(self)

@dataclass
class Display(Stmt):
    expression: Expr

    def accept(self, visitor):
        return visitor.visit_display(self)

@dataclass
class UntilLoop(Stmt):
    condition: Expr
    body: list[Stmt]

    def accept(self, visitor):
        return visitor.visit_until_loop(self)

@dataclass
class Program(Stmt):
    statements: list[Stmt]

    def accept(self, visitor):
        return visitor.visit_program(self)
