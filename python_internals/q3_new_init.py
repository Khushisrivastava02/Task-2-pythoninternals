# Q3: __new__ vs __init__, staticmethod vs classmethod
class Example:
    def __new__(cls):
        print("Creating instance")
        return super().__new__(cls)

    def __init__(self):
        print("Initializing instance")

    @staticmethod
    def static_method():
        return "Static method called"

    @classmethod
    def class_method(cls):
        return f"Class method called by {cls.__name__}"

e = Example()
print(e.static_method())
print(e.class_method())