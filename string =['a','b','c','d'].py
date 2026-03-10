#exampl:sort a listof tuples by the second element
print=[(1,'banana'),(2,'apple'),(3,'grape')]
sorted_list = sorted(print, key=lambda x: x[1])
print(sorted_list)