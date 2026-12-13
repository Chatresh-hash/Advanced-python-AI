"""
JSON serialization and De-serialization
"""

#1. **Import Necessary Modules**
#   - Import the `json` module for JSON serialization and deserialization.
#   - Import the `datetime` module to work with date and time.

import json

#2. **Create a Sample Log Entry**
#   - Create a dictionary `log_entry` containing the log information:

log_entry = {
    'timestamp': '2025-10-04',
    'level': 'INFO',
    'message': 'User నిఘంటుశోధన logged in successfully.',
    'user_id': 12345
}

log_entry = json.dumps(log_entry,indent=3,ensure_ascii=False)

#3. **Serialize Log Entry to JSON and Append to a Log File**
#   - Open a file named `log.json` in append mode ('a').
with open('log.json', mode='w') as log_file_handler:
      print("log_file_handler",type(log_file_handler))
#   - Use the `json.dump()` function to serialize the `log_entry`
#     dictionary to a JSON-formatted string and write it to the file.
      #json.dump(log_entry,log_file_handler,indent=3,ensure_ascii=False)
      json.dump(log_entry,log_file_handler)
#   - Write a newline character to the file to separate each log entry.
      log_file_handler.write("\n")

#4. **Load and Deserialize Log Entries from the File**
#   - Open the `log.json` file in read mode ('r').
#with open('log.json', mode='r', encoding='UTF8') as log_file_2_handler:
    #log_entries = json.load(log_file_2_handler)

#print("log_entries:",log_entries)


#   - Read each line from the file and use the `json.loads()` function to deserialize the JSON-formatted string into a Python dictionary.
#   - Store the deserialized log entries in a list named `log_entries`.

with open('log.json', mode='r', encoding='UTF8') as log_file_2_handler:
#5. **Print the Log Entries**
#   - Iterate over each entry in the `log_entries` list.
    log_entries = [ json.loads(line) for line in log_file_2_handler]
#   - Print each log entry.
    print("log_entries:")

for log_entry in log_entries:
    print(log_entry)