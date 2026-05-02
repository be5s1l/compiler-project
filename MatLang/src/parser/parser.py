from src.lexer.token import Token, TokenType
from src.parser.ast_nodes import (
    Program, VarDecl, Display, UntilLoop, 
    BinaryOp, Number, Identifier, Assignment, Expr, Stmt, ExprStmt
)
from src.core.errors import ParseError

class Parser:
    def __init__(self, tokens: list[Token]):
        self.tokens = tokens
        self.current = 0

    def parse(self) -> Program:
        statements = []
        while not self.is_at_end():
            statements.append(self.declaration())
        return Program(statements)

    def declaration(self) -> Stmt:
        try:
            if self.match(TokenType.DEC):
                return self.var_declaration()
            return self.statement()
        except ParseError as error:
            self.synchronize()
            raise error

    def var_declaration(self) -> Stmt:
        name = self.consume(TokenType.IDENTIFIER, "Expect variable name after 'dec'.")
        
        initializer = None
        if self.match(TokenType.EQUAL):
            initializer = self.expression()
            
        self.consume(TokenType.SEMICOLON, "Expect ';' after variable declaration.")
        return VarDecl(name, initializer)

    def statement(self) -> Stmt:
        if self.match(TokenType.DISPLAY):
            return self.display_statement()
        if self.match(TokenType.UNTIL):
            return self.until_statement()
        return self.expression_statement()

    def display_statement(self) -> Stmt:
        value = self.expression()
        self.consume(TokenType.SEMICOLON, "Expect ';' after value.")
        return Display(value)

    def until_statement(self) -> Stmt:
        self.consume(TokenType.LPAREN, "Expect '(' after 'until'.")
        condition = self.expression()
        self.consume(TokenType.RPAREN, "Expect ')' after condition.")
        
        self.consume(TokenType.LBRACE, "Expect '{' before loop body.")
        body = self.block()
        return UntilLoop(condition, body)

    def expression_statement(self) -> Stmt:
        expr = self.expression()
        self.consume(TokenType.SEMICOLON, "Expect ';' after expression.")
        return ExprStmt(expr)

    def block(self) -> list[Stmt]:
        statements = []
        while not self.check(TokenType.RBRACE) and not self.is_at_end():
            statements.append(self.declaration())
            
        self.consume(TokenType.RBRACE, "Expect '}' after block.")
        return statements

    def expression(self) -> Expr:
        return self.assignment()

    def assignment(self) -> Expr:
        expr = self.equality()

        if self.match(TokenType.EQUAL):
            equals = self.previous()
            value = self.assignment()

            if isinstance(expr, Identifier):
                name = Token(TokenType.IDENTIFIER, expr.name, None, equals.line)
                return Assignment(name, value)
            
            raise ParseError("Invalid assignment target.", equals.line)

        return expr

    def equality(self) -> Expr:
        expr = self.comparison()

        while self.match(TokenType.BANG_EQUAL, TokenType.EQUAL_EQUAL):
            operator = self.previous()
            right = self.comparison()
            expr = BinaryOp(expr, operator, right)

        return expr

    def comparison(self) -> Expr:
        expr = self.term()

        while self.match(TokenType.GREATER, TokenType.GREATER_EQUAL, TokenType.LESS, TokenType.LESS_EQUAL):
            operator = self.previous()
            right = self.term()
            expr = BinaryOp(expr, operator, right)

        return expr

    def term(self) -> Expr:
        expr = self.factor()

        while self.match(TokenType.MINUS, TokenType.PLUS):
            operator = self.previous()
            right = self.factor()
            expr = BinaryOp(expr, operator, right)

        return expr

    def factor(self) -> Expr:
        expr = self.primary()

        while self.match(TokenType.SLASH, TokenType.STAR):
            operator = self.previous()
            right = self.primary()
            expr = BinaryOp(expr, operator, right)

        return expr

    def primary(self) -> Expr:
        if self.match(TokenType.NUMBER):
            return Number(self.previous().value)

        if self.match(TokenType.IDENTIFIER):
            return Identifier(self.previous().lexeme)

        if self.match(TokenType.LPAREN):
            expr = self.expression()
            self.consume(TokenType.RPAREN, "Expect ')' after expression.")
            return expr

        raise ParseError("Expect expression.", self.peek().line)

    # Helper methods
    def match(self, *types: TokenType) -> bool:
        for type in types:
            if self.check(type):
                self.advance()
                return True
        return False

    def check(self, type: TokenType) -> bool:
        if self.is_at_end(): return False
        return self.peek().type == type

    def advance(self) -> Token:
        if not self.is_at_end(): self.current += 1
        return self.previous()

    def is_at_end(self) -> bool:
        return self.peek().type == TokenType.EOF

    def peek(self) -> Token:
        return self.tokens[self.current]

    def previous(self) -> Token:
        return self.tokens[self.current - 1]

    def consume(self, type: TokenType, message: str) -> Token:
        if self.check(type): return self.advance()
        raise ParseError(message, self.peek().line)

    def synchronize(self):
        self.advance()
        while not self.is_at_end():
            if self.previous().type == TokenType.SEMICOLON:
                return
            if self.peek().type in [TokenType.DEC, TokenType.DISPLAY, TokenType.UNTIL]:
                return
            self.advance()
