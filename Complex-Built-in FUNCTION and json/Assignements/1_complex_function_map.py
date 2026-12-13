"""
Use map to calculate the square of each number in a list = [12, 13, 14, 15, 16]
"""


## Step-by-Step Algorithm: Squaring Numbers Using `map`

# Step 1: Initialization

# Action: Start by defining the list of numbers.
# Consideration: Store the target elements (`12, 13, 14, 15, 16`) inside an iterable data structure like a list so it can be passed easily into higher-order functions.

from numpy import square


numbers_list = [12, 13, 14, 15, 16]


# Step 2: Define the Transformation Logic

# Action: Create a mechanism or helper logic that takes a single number as input and returns its square (multiplies the number by itself).
# Consideration: This logic will serve as the core operation applied independently to every single element in the sequence.

def number_square(num):
    return num * num

### **Step 3: Apply the Mapping Operation**

# Action: Use the built-in `map` mechanism. Pass the transformation logic from Step 2 and the numbers list from Step 1 as its arguments.
# Consideration: `map` operates lazily, meaning it prepares an iterator object that applies the squaring operation on-the-fly rather than computing everything upfront, which is memory efficient.
map(number_square, numbers_list)

print('number_square:', map(number_square, numbers_list))
print("number_square type:", type(map(number_square, numbers_list)))

# Step 4: Convert the Map Object to a List

# Action: Convert the resulting map object into a standard list structure.
# Consideration: Since `map` returns an iterator object (not a direct list), conversion is necessary if you want to view, index, or print all the squared elements at once.

output_squared_num_list = list(map(number_square, numbers_list))
# Step 5: Output Results

# Action: Store or display the final list containing the squared numbers.
# Consideration: Verify that the output matches the expected transformed values (e.g., squares of 12 through 16).
print("output_squared_num_list:", output_squared_num_list)
