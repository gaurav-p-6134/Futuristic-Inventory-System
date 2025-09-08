# In app.py

from flask import Flask, render_template, request, redirect, url_for

# Initialize the Flask application
app = Flask(__name__)

# Use a simple list of dictionaries as an in-memory database
inventory = [
    {'id': 1, 'name': 'Laptop', 'quantity': 10},
    {'id': 2, 'name': 'Mouse', 'quantity': 50},
    {'id': 3, 'name': 'Keyboard', 'quantity': 25}
]
# Keep track of the next ID for new items
next_id = 4

# Define the main route for the home page
@app.route('/')
def index():
    """This function runs when someone visits the main page."""
    # The render_template function will look for 'index.html' in the 'templates' folder.
    return render_template('index.html', items=inventory)

# Define the route for adding new items
@app.route('/add', methods=['POST'])
def add_item():
    """This function handles the form submission for adding a new item."""
    global next_id # Use the global next_id variable
    
    # Get the data from the form
    item_name = request.form['item_name']
    item_quantity = int(request.form['item_quantity'])

    # Create the new item dictionary
    new_item = {
        'id': next_id,
        'name': item_name,
        'quantity': item_quantity
    }
    
    # Add it to our inventory list and increment the ID
    inventory.append(new_item)
    next_id += 1

    # Redirect the user back to the home page to see the updated list
    return redirect(url_for('index'))

# Define the route for deleting items
@app.route('/delete/<int:item_id>', methods=['POST'])
def delete_item(item_id):
    """This function handles deleting an item."""
    global inventory
    # Use a list comprehension to create a new list without the item to be deleted
    inventory = [item for item in inventory if item['id'] != item_id]
    
    # Redirect back to the homepage
    return redirect(url_for('index'))


# This allows the script to be run directly
if __name__ == '__main__':
    app.run(debug=True)