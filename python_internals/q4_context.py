# Q4: Custom Context Manager
class MyContext:
    def __enter__(self):
        print("Enter")
        return self
    def __exit__(self, exc_type, exc_value, traceback):
        print("Exit")

with MyContext() as ctx:
    print("Inside context")