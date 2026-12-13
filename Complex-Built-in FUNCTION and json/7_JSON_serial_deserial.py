#1. **Import the `json` Module**
#   - Import the `json` module, which provides functions for working with JSON data.

#2. **Create Sample Product Data**
#   - Define a dictionary named `product` containing the product details:
"""
product = {
    'product_id': 1,
    'name': 'Laptop',
    'price': 1200.00,
    'stock': 50,
    'category': 'Electronics'
}
"""

#3. **Serialize Product Data to JSON and Save to a File**
#   - Open a file named `product_catalog.json` in append mode ('a') to add data without overwriting the existing content.
#   - Use the `json.dump()` function to convert the `product` dictionary into a JSON-formatted string and write it to the file.
#   - Write a newline character (`'\n'`) to the file to separate each product entry.




#4. **Load and Deserialize Product Listings from the File**
#   - Open the file `product_catalog.json` in read mode ('r').
#   - Read each line from the file, and for each line, use the `json.loads()` function to convert the JSON-formatted string back into a Python dictionary.
#   - Store the deserialized product dictionaries in a list named `products`.

#5. **Print the Product Listings**
#   - Iterate over each product dictionary in the `products` list.
#   - Print the details of each product.