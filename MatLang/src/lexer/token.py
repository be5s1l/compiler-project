from enum import Enum, auto
from dataclasses import dataclass

class TokenType(Enum):
    # Single-character tokens
    PLUS = auto()
    MINUS = auto()
    STAR = auto()
    SLASH = auto()
    LPAREN = auto()
    RPAREN = auto()
    LBRACE = auto()
    RBRACE = auto()
    SEMICOLON = auto()
    EQUAL = auto()

    # One or two character tokens
    EQUAL_EQUAL = auto()
    GREATER = auto()
    GREATER_EQUAL = auto()
    LESS = auto()
    LESS_EQUAL = auto()
    BANG_EQUAL = auto()

    # Literals
    IDENTIFIER = auto()
    NUMBER = auto()

    # Keywords
    DEC = auto()
    DISPLAY = auto()
    UNTIL = auto()

    EOF = auto()

@dataclass
class Token:
    type: TokenType
    lexeme: str
    value: any
    line: int

KEYWORDS = {
    'dec': TokenType.DEC,
    'display': TokenType.DISPLAY,
    'until': TokenType.UNTIL
}
