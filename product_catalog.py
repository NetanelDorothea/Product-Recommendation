from product_data import products
# TODO: Step 1 - Print out the products to see the data that you are working with.
for product in products:
    print(product)



# TODO: Step 2 - Create a list called customer_preferences and store the user preference in this list.
customer_preferences = []

response = ""
while response != "N":
    print("Input a preference:")
    preference = input()
    # Add the customer preference to the list
    customer_preferences.append(preference)

    response = input("Do you want to add another preference? (Y/N): ").upper()
  

# TODO: Step 3 - Convert customer_preferences list to set to eliminate duplicates.
customer_preferences = set((customer_preferences))


# TODO: Step 4 - Convert the product tags to sets in order to allow for faster comparisons.
converted_products = []
for product in products:
    for tag in product['tags']:
        converted_products.append(tag)

converted_products = set(converted_products)
# print(converted_products)

# TODO: Step 5 - Write a function to calculate the number of matching tags
def count_matches(product_tags, customer_tags):
    '''
    Args:
        product_tags (set): A set of tags associated with a product.
        customer_tags (set): A set of tags associated with the customer.
    Returns:
        int: The number of matching tags between the product and customer.
    '''
    matches = product_tags.intersection(customer_tags)
    return len(matches)




# TODO: Step 6 - Write a function that loops over all products and returns a sorted list of matches
def recommend_products(products, customer_tags):
    '''
    Args:
        products (list): A list of product dictionaries.
        customer_tags (set): A set of tags associated with the customer.
    Returns:
        list: A list of products containing product names and their match counts.
    '''
    product_list = []
    for product in products:
        matches = count_matches(set(product['tags']), customer_tags)
        if matches > 0:
            product_list.append({'name':product['name'], 'matches':matches})
    product_list.sort(key=lambda product_list: product_list['matches'], reverse=True)
    return product_list



# TODO: Step 7 - Call your function and print the results
print(f"You have {count_matches(converted_products, customer_preferences)} preference matches.")
for i in recommend_products(products, customer_preferences):
    print(f"[{i['matches']} matches] - {i['name']}")

# You have 4 tag-matches.
# [2 matches] - Compact Air Fryer
# [2 matches] - UV Sanitizer Box
# [2 matches] - Cold Brew Coffee Maker
# [1 matches] - Vegan Leather Wallet
# [1 matches] - Compost Bin
# [1 matches] - Air Purifier
# [1 matches] - Cast Iron Skillet
# [1 matches] - Electric Kettle
# [1 matches] - Bamboo Cutlery Set
# [1 matches] - Insulated Lunch Box
# [1 matches] - Silicone Food Storage Bags
# [1 matches] - Hydroponic Indoor Garden
# [1 matches] - Adjustable Dumbbells
# [1 matches] - Weighted Blanket
# [1 matches] - Touchless Trash Can
# [1 matches] - Electric Toothbrush
# [1 matches] - Noise Machine
# [1 matches] - Pet Water Fountain

# DESIGN MEMO (write below in a comment):
# 1. What core operations did you use (e.g., intersections, loops)? Why?

# There were plenty of operations i used. First I used loops to itereate through all products in a given list. That gives me an overview of all the selected/wanted products that I have
# I used append to add items to the list. This was needed when I had to create a temporary list with the user's input. That input I would then be changed into a set using the set() function. This was done so the comparison with tags could be done easier.
# To compare user input and tags i used the intersection() function. This makes the code shorter and more efficient instead of writing a for loop to compare.
# to sort the list and make it descendant from highest matches to lowest, i used sort() function. This is a built in function used to sort from lowest to highest. To make it from higher to lower i used reverse=true.

# 2. How might this code change if you had 1000+ products?

# good question. I would honestly have no idea. The only thing I can think of is that instead of iterating through every product there is available, I would only itereate through relevant items to keep the system fast.
# I might add a database and add more comments.
# I would also use OOP to make it easier to read.