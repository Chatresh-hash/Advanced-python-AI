"""
Requirement with map and lambda:
my_ips = ['123.123.123.123', '123.123.123.124', '123.123.123.125', '123.123.123.126']

Output_my_ips = ['123.123.123.123:8080', '123.123.123.124:8080', '123.123.123.125:8080', '123.123.123.126:8080']

"""

#initialize IP Addresses List: Create the same list my_ips with IP addresses
# (similar to step 2 above).

my_ips = ['123.123.123.123', '123.123.123.124', '123.123.123.125', '123.123.123.126']

#Map Lambda to List: Use the map function with a lambda function that adds :8080 to
# each IP address in my_ips. Convert the result to a
# list and assign it to my_domain.
my_domain = map(lambda ip : ip+':8080',my_ips)

#Print Output: Print the list my_domain.
print("my_domain:",list(my_domain))

"""
Requirement with map and user defined func:
my_ips = ['123.123.123.123', '123.123.123.124', '123.123.123.125', '123.123.123.126']

output_my_ips = ['123.123.123.123:8080', '123.123.123.124:8080', '123.123.123.125:8080', '123.123.123.126:8080']

"""

#Initialize IP Addresses List: Create a list my_ips with IP addresses.
my_ips = ['123.123.123.123', '123.123.123.124', '123.123.123.125', '123.123.123.126']

#Define Function to Join Port: Define a function join_port that takes an IP address and returns the IP address concatenated with the port :8080.
def join_port(ip_add):
    return ip_add + ":8080"

#Map Function to List: Use the map function to apply join_port to each IP address in my_ips.
# Convert the result to a list and assign it to output_my_ips.

output_my_ips = list(map(join_port,my_ips))

#Print Output: Print the list output_my_ips
print("output_my_ips:",output_my_ips)