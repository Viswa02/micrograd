class Value:
    def __init__(self, data):
        self.data = data
        self.grad = None
    
    def __repr__(self) -> str:
        return f"Value({self.data})"
    
    def __add__(self, other):
        return Value(self.data + other.data)