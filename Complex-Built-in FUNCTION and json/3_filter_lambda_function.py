"""
Using the filter Function : Filter Image types
"""


#Define Filter Function: Define a function filter_images that takes an image name and returns True
# if the image name ends with .gif, otherwise False.

def filter_pics(image_name):
    return image_name.endswith('.gif')

#Initialize the List of Pictures: Create a list pics with various image names.
pics_list = ['wpaper.gif','No Image', '5star2000.gif', '5star.gif','a2hlogo.jpg','No Image']

#Filter GIF Images: Use the filter function to apply filter_images to each item in pics.

filter_images = filter(filter_pics, pics_list)

# Convert the result to a list and assign it to jpg_pics.
filter_images_list = list(filter_images)
#Print Filtered Images: Print the list jpg_pics.
print("filter_images_list:",filter_images_list)

"""
Using filter and Lambda Function : Filter Image types
"""
#Define Filter Function: Define a function filter_images that takes an image name and returns True
# if the image name ends with .gif, otherwise False.

pics_list = ['wpaper.gif','No Image', '5star2000.gif', '5star.gif','a2hlogo.jpg','No Image']

#Filter GIF Images with Lambda: Use the filter function with a lambda function that checks
# if the image name ends with .gif. Apply this to each item in pics,
# convert the result to a list, and assign it to jpg_pics.
filter_images_lamda = filter(lambda image_name : image_name.endswith('.gif') ,pics_list)
filter_images_list = list(filter_images_lamda)
#Print Filtered Images: Print the list jpg_pics.
print("filter_images_lamda:",filter_images_list)