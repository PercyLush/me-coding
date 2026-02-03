# test_string = "\n"
# print(f"{len(test_string)}")

def bubble_sorting(nmbr_array: list) -> list:
    for i in range(len(nmbr_array)):
        temp_nmbr = nmbr_array[i]
        reverse_nmbr = nmbr_array[i+1:]
        for x in range(len(reverse_nmbr)):
            if temp_nmbr > reverse_nmbr[x]:
                nmbr_array[i + x + 1] = temp_nmbr
                temp_nmbr = reverse_nmbr[x]
                nmbr_array[i] = temp_nmbr

    return nmbr_array

# array = [9, 5, 2, 4, 1, 6, 10, 3, 8, 7]
# print(bubble_sorting(array))

def own_min(string: str):
    letters = list(string)
    print(letters)
    numbers = [int(ord(letter)) for letter in letters]
    mapper = {int(ord(letter)): letter for letter in letters}
    sorted_numbers = bubble_sorting(numbers)
    
    return mapper.get(sorted_numbers[0])

# print(own_min("aAbByYzZ"))

# print("Bheki".rfind("i"))
s1 = 'Where are the snows of yesteryear?'
s2 = s1.split()
s3 = sorted(s2)
print(s3[1])