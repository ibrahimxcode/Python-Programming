student = ['amit', 'rahul', 'priya']

my_iterator = iter(student)
# my_iterator is a variable that stores the iterator object.
# iter() is used to convert an iterable into an iterator.

print(next(my_iterator))  # Extracts the first value
print(next(my_iterator))  # Extracts the second value
print(next(my_iterator))  # Extracts the third value
print(next(my_iterator))  # Raises StopIteration error