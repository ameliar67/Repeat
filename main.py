def first_uncommon(matrix, n):
    # Your implementation here!
    tracking_dict = {}
    order = ''

    for t in matrix:
        for str in t:
            order = order + str
            if tracking_dict.get(str):
                tracking_dict[str]+=1
            else:
                tracking_dict[str] = 1

    for letter in order:
        if tracking_dict[letter] < n:
            return letter

    #iterate through the entire matrix, track the number of repetitions
    #determine which came first in their order
    #if count >= n disregard
    #return the first character repeated less than n times

matrix_1 = (
    ('u','e','r','e', ' ', 'e'),
    ('d', 'z', 'o', 'b', 'i', 'v'),
    ('n',),
    ('w', 'g', 'q', ' ', '5', 'g', 'w'),
    ('r',),
    ('y', 'e'),
    ('u', 'a', 'u', 't')
)
assert first_uncommon(matrix_1, 2) == 'd'
assert first_uncommon(matrix_1, 3) == 'r'
assert first_uncommon(matrix_1, 4) == 'u'

matrix_2 = (
    ('💜',),
)
assert first_uncommon(matrix_2, 2) == '💜'
assert first_uncommon(matrix_2, 525600) == '💜'

print("All tests passed! Discuss time and space complexity if time remains!")