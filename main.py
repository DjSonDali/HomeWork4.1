def move_zeros (lst):
    non_zero = [x for x in lst if x != 0]
    zeros_count = lst.count(0)
    return non_zero + [0] * zeros_count

print(move_zeros([0, 1, 0, 3, 12]))
print(move_zeros([0]))
print(move_zeros([1, 0, 13, 0, 0, 0, 5]))
print(move_zeros([9, 0, 7, 31, 0, 45, 0, 45, 0, 45, 0, 0, 96, 0]))