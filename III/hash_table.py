def hash_function(value):
    sum_of_char=0
    for char in value:
        sum_of_char+=ord(char)

    return sum_of_char%20


def add(name):
    index = hash_function(name)
    hash_list[index].append(name)



hash_list = [[] for _ in range(20)]


add('Bob')
add('Pete')
add('Jones')
add('Lisa')
add('Siri')
add('Stuart')
print(hash_list)