class CompilerError(Exception):
    def __init__(self, message: str, line: int = 0):
        self.message = message
        self.line = line
        super().__init__(self.__str__())

    def __str__(self):
        prefix = self.__class__.__name__
        line_info = f" at line {self.line}" if self.line > 0 else ""
        return f"{prefix}{line_info}: {self.message}"


class LexerError(CompilerError):
    pass


class ParseError(CompilerError):
    pass


class SemanticError(CompilerError):
    pass


class RuntimeError(CompilerError):
    """Used by the Tree-Walk Interpreter for runtime errors."""
    pass
