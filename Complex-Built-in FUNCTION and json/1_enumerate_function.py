"""
Logging Errors
"""
#Initialize Log Data: Create a list log_data with different log messages.

log_data = [ "INFO: Starting process...",
             "WARNING: Disk space low.",
             "ERROR: Unable to complete the process.",
             "INFO: Process completed." ]


#Enumerate Log Data: Loop through each log message using enumerate,
# which also provides the line number (starting from 1).
# help(enumerate)

for log_line_no, log_mode in enumerate(log_data, start=1):
#Check for Errors: For each log message, check if it contains the word "ERROR".
    if "ERROR" in log_mode:
# Print Error Message: If an "ERROR" is found, print a message with the line number and
# the log message.
        print(f"ERROR Found at line Number: {log_line_no}: {log_mode}")

print("#" * 100)
"""
Processing File Items
"""

#Initialize Items List: Create a list items with the names of files to process.
File_name_list = ['file1.txt', 'file2.txt', 'file3.txt']

#Count Total Items: Determine the total number of items in the list.
total_Files= len(File_name_list)

#Enumerate Items: Loop through each item in the list using enumerate,
# which also provides the item's index (starting from 1).
for file_index, file_name in enumerate(File_name_list, start=1):
    #Print Processing Status: For each item, print a message indicating which item is
    # being processed and its progress out of the total.
    print(f"Processing file_name: {file_name} ({file_index}/{total_Files})")