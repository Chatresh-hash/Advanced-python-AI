"""
Using reduce Function
output = "C:\\Users\\VENKATESH BALAGIRI\\PMCH\\Python_Digital_Mastery_Adv\\bin"
input = ["C:","users","VENKATESH BALAGIRI","PMCH","Python_Digital_Mastery_Adv',"bin"]
"""

#Import Reduce Function: Import the reduce function from the functools module.
#import functools
from functools import reduce

#Define Function to Join Paths: Define a function my_join that takes two arguments (a, b)
# and returns a concatenated string with "\\" between them.

def my_join_fpath(dir1,sub_dir):
    return   dir1 + "\\" + sub_dir

#Initialize File Path List: Create a list my_file_path_list with components of a file path.

my_file_path = ["C:","Python_Digital_Mastery_Adv","bin","test.py"]
              # 0       1                           2
print("my_file_path:",my_file_path)
#Apply reduce to Join Paths: Use the reduce function to apply my_join to the elements
# of my_file_path_list, resulting in a complete file path. Assign the result to file_path.

comb_file_path = reduce(my_join_fpath, my_file_path)

#Print File Path: Print the concatenated file path.
print("comb_file_path:",comb_file_path)

#"C:" "Python_Digital_Mastery_Adv"
#"C:\Python_Digital_Mastery_Adv" "bin"
#"C:\Python_Digital_Mastery_Adv\bin\"  "test.py"

"""
Using reduce and Lambda Function

"""

#Initialize File Path List: Create a list my_file_path_list with components
# of a file path like ["E:", "python_training", "bin", "test.py"]

my_file_path = ["C:","Python_Digital_Mastery_Adv","bin","test.py"]

#Apply reduce with Lambda to Join Paths: Use the reduce function with a lambda function
# that takes two arguments (a, b) and returns a concatenated
# string with "\\" between them. Apply this to the elements of my_file_path_list,
# resulting in a complete file path. Assign the result to file_path.

comb_file_path_lambda = reduce(lambda dir1,sub_dir : dir1 + "\\" + sub_dir, my_file_path)

#Print File Path: Print the concatenated file path.
print("comb_file_path_lambda:",comb_file_path_lambda)