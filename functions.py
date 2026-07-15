def square(number):
    return number*number;

print(square(5));

def greet(name="world"):
    print(f"Hello {name}");

greet("Harsh");

def sum_all(*args):
    return sum(args);

print(sum_all(1,2,3,4,5));

def add_all(**kwargs):
    return sum(kwargs.values());

print(add_all(a=1,b=2,c=3));