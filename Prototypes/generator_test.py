import random     # import the random module 

def create_random_dataset(size):          #This uses list comprehension to loop 'size' times
    random_list = [random.randint(1, 1000000) for _ in range(size)]                # Each loop picks a random integer between 1 and 1,000,000
    return random_list


test_size = 10          # Test to be sure my environment works
sample_data = create_random_dataset(test_size)

print("Generated a list of 10 random numbers successfully:")
print(sample_data)                           # prints final result


