import random

def create_random_dataset(size):          #This uses list comprehension to loop 'size' times
    return [random.randint(1, 1000000) for _ in range(size)]                # Each loop picks a random integer between 1 and 1,000,000

def insertion_sort(arr):

    data = arr.copy()                     # Create a copy of the input array to avoid modifying the original
    for i in range(1, len(data)):
        key = data[i]
        j = i - 1
        
        while j >= 0 and data[j] > key:
            data[j + 1] = data[j]
            j -= 1
        data[j + 1] = key
    return data


test_data = create_random_dataset(20)             # Generate a random dataset of size 10
sorted_data = insertion_sort(test_data)           # Sort the dataset using insertion sort

print("---- Insertion Sort Test --")
print("Original  List:", test_data)
print("Sorted List:", sorted_data)