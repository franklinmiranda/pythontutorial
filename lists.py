squares = [1,4,9,16,25]
print(squares)

print(squares[0])
print(squares[-1])
print(squares[-3:])

multi_type_list = [1, "Hello"]
print(multi_type_list)

squares = squares + [36, 49, 64, 81, 100]
print(squares)

squares[0] = 0
print(squares)

cubes = [1, 8, 27, 65, 125]
cubes[3] = 64
print(cubes)

squares.append(121)
print(squares)

squares.append(144)
print(squares)

squares[2] = 25
print(squares)

cubes = squares
print(cubes)

squares[0] = 100
print(cubes)

print(id(squares))
print(id(cubes))
print(id(squares) == id(cubes))

squares[1:3] = [34, 56]
print(squares)

print(len(squares))

nested_list = [squares, cubes]
print(nested_list)

nested_list = [[1,2,3,4,5],[6,7,8,9]]
print(nested_list)

a, b = 0, 1

while a < 10:
    print(a)
    a, b = b, a+b
