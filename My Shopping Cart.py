import tkinter as tk
from tkinter import messagebox


#Main Window
root = tk.Tk()
root.title("Daniel's Mini Supermarket")
root.geometry("850x750")
root.configure(bg="#F0F4F8")


#Header
header = tk.Frame(root, bg="#243B64", height=80)
header.pack(fill="x")

#Supermarket Name
tk.Label(
    header,
    text="DANIEL'S MINI SUPERMARKET 🛒",
    font=("Arial", 20, "bold"),
    bg="#243B64", 
    fg="white" 
).pack(pady=20)

#Main Application Area
main = tk.Frame(root, bg="#F0f4f8")
main.pack(pady=20, fill="both", expand=True)

#Product Heading
tk.Label(
    main,
    text="SELECT YOUR PRODUCTS",
    font=("Arial", 16, "bold"),
    bg="#F0F4F8",
    fg="#243B64"
).grid(row=0, column=0, padx=20, pady=10)

#Shopping Cart Heading
tk.Label(
    main,
    text="YOUR SHOPPING CART",
    font=("Arial", 16, "bold"),
    bg="#F0F4F8",
    fg="#243B64"
).grid(row=0, column=1, padx=20, pady=10)


#Shopping Cart Display
cart = tk.Listbox(
    main,
    width=30,
    height=15,
    font=("Arial", 11),
    bg="white"
)
cart.grid(row=1, column=1, padx=20, pady=10)

#Available products
products = {
    "Beans": 3500,
    "Garri": 2000,
    "Eggs": 4500,
    "Vegetable Oil": 5000,
    "Sugar": 2800,
    "Milk": 2500,
    "Bread": 3500,
    "Indomie": 700,
    "Tomatoes": 1500,
    "Onions": 1000,
    "Potatoes": 3000
}

#Product Selection
tk.Label(
    main,
    text="Choose a Product",
    font=("Arial", 12),
    bg="#F0F4F8"
).grid(row=1, column=0, pady=10)

selected_product = tk.StringVar()
selected_product.set("Beans")

product_menu = tk.OptionMenu(
    main,
    selected_product,
    *products.keys()
)

product_menu.config(width=20, font=("Arial", 11))
product_menu.grid(row=2, column=0, pady=10)

#Quantity Selection
tk.Label(
    main,
    text="Enter Quantity",
    font=("Arial",12),
    bg="#F0F4F8"
).grid(row=3, column=0, pady=10)

#Quantity Variable
quantity = tk.IntVar(value=1)
 
#Increase Quantity
def increase_quantity():
    quantity.set(quantity.get() + 1)

#Decrease Quantity
def decrease_quantity():
    if quantity.get() > 1:
        quantity.set(quantity.get() - 1)

#Quantity Control Frame
quantity_frame = tk.Frame(main, bg="#F0F4F8")
quantity_frame.grid(row=4, column=0, pady=10)

# Minus button
tk.Button(
    quantity_frame,
    text="-",
    font=("Arial", 12, "bold"),
    width=3,
    command=decrease_quantity
).pack(side="left", padx=5)

# Display quantity
tk.Label(
    quantity_frame,
    textvariable=quantity,
    font=("Arial", 12, "bold"),
    width=4,
    bg="white"
).pack(side="left", padx=5)

# Plus button
tk.Button(
    quantity_frame,
    text="+",
    font=("Arial", 12, "bold"),
    width=3,
    command=increase_quantity
).pack(side="left", padx=5)


#Shopping total
total = 0

#Store Purchased Items
card_items = []


#Function to add products to the cart
def add_to_cart():
    global total

    try:
        name = selected_product.get()
        qty = quantity.get()

        if qty <= 0:
            messagebox.showwarning("Invalid Quantity", "Quantity must be greater than zero")
            
        else:
            price = products[name]
            cost = price * qty
            total = total + cost

            card_items.append({
                "name": name,
                "quantity": qty,
                "cost": cost
            })

            cart.insert(
                tk.END,
                name + " x " + str(qty) + " =  ₦" + str(cost)
            )
            
            total_label.config(text="Total: ₦" + str(total))

            quantity.set(1)
            
    except ValueError:
        messagebox.showerror("Input Error", "Please enter a valid number")

#Function to remove selected Items
def remove_items():
    global total
    selected = cart.curselection()

    if selected:
        index = selected[0]
        total = total - card_items[index]["cost"]
        cart.delete(index)
        card_items.pop(index)

        total_label.config(text="Total: ₦" + str(total))

    else:
        messagebox.showwarning("No selection", "Please select an item to remove")


#Function to clear shopping cart
def clear_cart():
    global total
    cart.delete(0, tk.END)
    card_items.clear()
    total = 0

    total_label.config(text="Total: ₦0") 



#Total Amount Displayed
total_label = tk.Label(
    main,
    text="Total: ₦0",
    font=("Arial", 15, "bold"),
    bg="#F0F4F8",
    fg= "#243B64"
)
total_label.grid(row=5, column=1, pady=15)

#Add to cart Function
tk.Button(
    main,
    text="ADD TO CART",
    font=("Arial", 11, "bold"),
    bg="#2878D0",
    fg="white",
    command=add_to_cart
).grid(row=5, column=0, pady=15)

#Remove Selected Items
tk.Button(
    main,
    text="REMOVE SELECTED",
    bg="#E9A23B",
    fg="white",
    font=("Arial", 10, "bold"),
    command=remove_items
).grid(row=6, column=0, pady=10)

#Clear shopping cart
tk.Button(
    main,
    text="CLEAR CART",
    bg="#e45757",
    fg="white",
    font=("Arial", 10, "bold"),
    command=clear_cart
).grid(row=6, column=1, pady=10)



root.mainloop()