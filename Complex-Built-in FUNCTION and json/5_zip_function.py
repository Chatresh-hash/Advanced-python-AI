"""
Pairing Dates with Temperatures
"""
#Initialize Lists:

#Create a list of dates = ["2024-12-25", "2024-12-26", "2024-12-27", "2024-12-28", "2024-12-29"]
list_of_dates = ["2024-12-25", "2024-12-26", "2024-12-27", "2024-12-28", "2024-12-29"]

#Create a corresponding list of temperatures.
list_of_temp = [10, 20, 21, 15, 28]
#Use zip to Combine Lists: Use the zip function to pair each date with the corresponding temperature.
date_temp_pair = zip(list_of_dates, list_of_temp)
print("date_temp_pair",date_temp_pair)
print("Type",type(date_temp_pair))

#Convert to List of Tuples:
date_temp_pair_list = list(date_temp_pair)
print("date_temp_pair_list:",date_temp_pair_list)
#Convert the result of zip to a list of tuples for easy access and manipulation.

#Print the Pairs:
print("Date and Temperature Pairs:")
#Print each pair of date and temperature
for date, temp in date_temp_pair_list:
    print(f"Date:{date}, Temperature:{temp} Deg Celsius")