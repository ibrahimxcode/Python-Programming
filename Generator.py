def demo():# its an Generator function it consist of Yield
    print("First Statement")#first print
    yield 10# second put not let other statement to print until call 
    print("Second Statement")
    yield 20
    print("Third Statement")
    yield 30

gen = demo()
print(next(gen))
print(next(gen))
print(next(gen))
print(next(gen))# raises StopIterator Error