new_list = [1,2,3,4,5]

new_list.append(6)

print(new_list)

new_list.extend(new_list)

print(new_list)

new_list.insert(0,0)

print(new_list)

new_list.remove(0)

print(new_list)

new_list.pop(0)

print(new_list)

new_list.clear()

print(new_list)

new_list.extend([1,2,3,4,5,6,7])

print(new_list)

print(new_list.index(7))

new_list.append(7)

print(new_list.count(7))

new_list.insert(0,9)

print(new_list)

new_list.sort()

print(new_list)

new_list.reverse()

print(new_list)

old_list = new_list.copy()

print(old_list)

old_list = new_list[0:4]

print(old_list)

old_list.reverse()

print(old_list)

print(new_list)
