from src.core.errors import RuntimeError

class Environment:
    def __init__(self, enclosing=None):
        self.values = {}
        self.enclosing = enclosing

    def define(self, name: str, value: any):
        self.values[name] = value

    def get(self, name: str) -> any:
        if name in self.values:
            return self.values[name]
            
        if self.enclosing is not None:
            return self.enclosing.get(name)
            
        raise RuntimeError(f"Undefined variable '{name}'.")

    def assign(self, name: str, value: any):
        if name in self.values:
            self.values[name] = value
            return
            
        if self.enclosing is not None:
            self.enclosing.assign(name, value)
            return
            
        raise RuntimeError(f"Undefined variable '{name}'.")
