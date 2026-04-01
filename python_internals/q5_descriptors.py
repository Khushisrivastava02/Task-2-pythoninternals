# Q5: Descriptor for positive integers
class PositiveInteger:
    def __set_name__(self, owner, name):
        self.name = name
    def __get__(self, instance, owner):
        return instance.__dict__[self.name]
    def __set__(self, instance, value):
        if value <= 0:
            raise ValueError("Value must be positive")
        instance.__dict__[self.name] = value

class MyClass:
    age = PositiveInteger()

obj = MyClass()
obj.age = 5  # Works