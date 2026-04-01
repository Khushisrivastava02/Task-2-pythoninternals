# Q7: Generators vs Iterators
def gen():
    for i in range(5):
        yield i

for val in gen():
    print(val)