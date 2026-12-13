# Nosh & Nibbles Inventory and Checkout System
import tkinter as tk
from tkinter import ttk, messagebox
import math

# Demo password
EMPLOYEE_PASSWORD = "nosh123"

# Define Item class
class Item:
    def __init__(self, name, quantity, price, category, unit=""):
        self.name = name
        self.quantity = quantity
        self.price = price
        self.category = category
        self.unit = unit
    def update_quantity(self, new_quantity):
        self.quantity = new_quantity
    def update_price(self, new_price):
        self.price = new_price
    def update_category(self, new_category):
        self.category = new_category
    def update_unit(self, new_unit):
        self.unit = new_unit
    def total_value(self):
        return self.quantity * self.price

# Define Inventory class
class Inventory:
    def __init__(self):
        self.items = []
    def find_item(self, search_name):
        for item in self.items:
            if item.name.lower() == search_name.strip().lower():
                return item
        return None
    def add_item(self, item):
        if self.find_item(item.name) is None:
            self.items.append(item)
            return True
        return False
    def remove_item(self, item):
        if item in self.items:
            self.items.remove(item)
            return True
        return False
    def update_item(self, item, field, value):
        if field == "quantity":
            item.update_quantity(value)
        elif field == "price":
            item.update_price(value)
        elif field == "category":
            item.update_category(value)
        elif field == "unit":
            item.update_unit(value)

# Create Inventory object
inventory = Inventory()

# Starting inventory
inventory.add_item(Item("Apple", 50, 0.50, "Fruit"))
inventory.add_item(Item("Bacon", 25, 4.50, "Meat"))
inventory.add_item(Item("Banana", 100, 0.30, "Fruit"))
inventory.add_item(Item("Bread", 30, 2.00, "Bakery"))
inventory.add_item(Item("Carrots", 60, 1.00, "Produce", "per lb"))
inventory.add_item(Item("Chicken Breast", 50, 5.00, "Meat", "per lb"))
inventory.add_item(Item("Coffee", 20, 8.00, "Beverage", "per lb"))
inventory.add_item(Item("Eggs", 40, 2.50, "Dairy", "per dozen"))
inventory.add_item(Item("Ground Beef", 40, 4.00, "Meat", "per lb"))
inventory.add_item(Item("Lettuce", 40, 1.50, "Produce"))
inventory.add_item(Item("Milk", 25, 3.00, "Dairy", "per gallon"))
inventory.add_item(Item("Orange Juice", 30, 4.00, "Beverage", "per gallon"))
inventory.add_item(Item("Peanut Butter", 25, 3.00, "Pantry"))
inventory.add_item(Item("Rice", 100, 1.20, "Pantry", "per lb"))

# Cart behavior
class ShoppingCart:
    def __init__(self):
        self.items = {}

    def add_item(self, item, quantity):
        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero.")
        new_quantity = self.items.get(item, 0) + quantity
        if new_quantity > item.quantity:
            raise ValueError(f"Only {item.quantity} available; {self.items.get(item, 0)} already in cart.")
        self.items[item] = new_quantity

    def total_items(self):
        return sum(self.items.values())

    def subtotal(self):
        return sum(item.price * quantity for item, quantity in self.items.items())

    def clear(self):
        self.items.clear()

    def checkout(self):
        if not self.items:
            raise ValueError("Add items to the cart before checking out.")
        # Check quantity before changing inventory
        for item, quantity in self.items.items():
            if quantity > item.quantity:
                raise ValueError(f"Insufficient stock for {item.name}.")
        count = self.total_items()
        total = self.subtotal()
        for item, quantity in self.items.items():
            item.update_quantity(item.quantity - quantity)
        self.clear()
        return count, total


# Create interface and connect it to the inventory and cart
class NoshNibblesApp:
    def __init__(self, root, inventory):
        self.root = root
        self.inventory = inventory
        self.cart = ShoppingCart()
        self.selected_item = None
        self.employee_logged_in = False
        self.root.title("Nosh & Nibbles | Inventory & Checkout")
        self.root.geometry("1020x690")
        self.root.minsize(900, 650)
        self.root.configure(bg="#f7f5ed")

        # Interface Design
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TFrame", background="#f7f5ed")
        style.configure("TLabel", background="#f7f5ed", foreground="#304638", font=("Arial", 11))
        style.configure("TLabelframe", background="#f7f5ed")
        style.configure("TLabelframe.Label", background="#f7f5ed", foreground="#304638", font=("Arial", 12, "bold"))
        style.configure("TButton", padding=7, font=("Arial", 10))
        style.configure("Accent.TButton", background="#45654e", foreground="white")
        style.map("Accent.TButton", background=[("active", "#34503c")])
        style.configure("Treeview", rowheight=25, font=("Arial", 10), fieldbackground="white")
        style.configure("Treeview.Heading", background="#dce7d9", foreground="#304638", font=("Arial", 10, "bold"))
        style.map("Treeview.Heading", background=[("!disabled", "#dce7d9")])
        style.map("Treeview", background=[("selected", "#45654e")], foreground=[("selected", "white")])
        style.configure("TNotebook", tabmargins=(0, 0, 0, 0), background="#f7f5ed")
        style.configure("TNotebook.Tab", padding=(16, 9), font=("Arial", 11),
                        expand=(0, 0, 0, 0))
        style.map("TNotebook.Tab",
                  padding=[("selected", (16, 9)), ("!selected", (16, 9))],
                  expand=[("selected", (0, 0, 0, 0)), ("!selected", (0, 0, 0, 0))],
                  background=[("selected", "#45654e"), ("active", "#dce7d9"),
                            ("!selected", "#e5e6df")],
                  foreground=[("selected", "white"), ("!selected", "#304638")])
        style.configure("Total.TLabel", font=("Arial", 15, "bold"))
        style.configure("Total.TLabel", font=("Arial", 15, "bold"))
        style.map("TCombobox",
                  fieldbackground=[("readonly", "white")],
                  foreground=[("readonly", "#304638")],
                  selectbackground=[("readonly", "white")],
                  selectforeground=[("readonly", "#304638")])

        header = tk.Frame(root, bg="#304638", padx=22, pady=14)
        header.pack(fill="x")
        tk.Label(header, text="Nosh & Nibbles", font=("Optima", 25, "bold"), bg="#304638", fg="#fff9e9").pack(anchor="w")
        tk.Label(header, text="GROCERY STORE  |  INVENTORY & CHECKOUT", font=("Arial", 10), bg="#304638", fg="#dce7d9").pack(anchor="w")

        self.status = tk.StringVar(value="")
        ttk.Label(root, textvariable=self.status, padding=(15, 7)).pack(side="bottom", fill="x")
        self.tabs = ttk.Notebook(root)
        self.tabs.pack(fill="both", expand=True, padx=15, pady=10)
        self.checkout_tab = ttk.Frame(self.tabs, padding=12)
        self.inventory_tab = ttk.Frame(self.tabs, padding=12)
        self.tabs.add(self.checkout_tab, text="Checkout")
        self.tabs.add(self.inventory_tab, text="Inventory Management (Employees Only)")
        self.build_checkout()
        self.build_employee_login()
        self.build_inventory()
        self.tabs.bind("<<NotebookTabChanged>>", self.on_tab_changed)
        self.build_menu()
        self.refresh_inventory()
        self.refresh_cart()
        self.root.protocol("WM_DELETE_WINDOW", self.exit_app)

    def build_menu(self):
        menu = tk.Menu(self.root)
        orders = tk.Menu(menu, tearoff=0)
        orders.add_command(label="New Order", command=self.new_order)
        orders.add_command(label="Clear Cart", command=self.clear_cart)
        orders.add_command(label="Complete Checkout", command=self.complete_checkout)
        orders.add_separator()
        orders.add_command(label="Exit", command=self.exit_app)
        menu.add_cascade(label="Orders", menu=orders)
        self.root.config(menu=menu)

    def build_checkout(self):
        panel = ttk.LabelFrame(self.checkout_tab, text="Add to Order", padding=14)
        panel.pack(side="left", fill="y", padx=(0, 12))
        self.category = tk.StringVar(value="All Categories")
        self.checkout_search = tk.StringVar()
        self.item_name = tk.StringVar()
        self.order_quantity = tk.StringVar(value="1")
        self.stock_info = tk.StringVar(value="Choose an item to see its details.")
        ttk.Label(panel, text="Search Items").pack(anchor="w")
        ttk.Entry(panel, textvariable=self.checkout_search).pack(fill="x", pady=(3, 8))
        ttk.Button(panel, text="View All",
                   command=self.view_all_items).pack(fill="x", pady=(0, 12))
        ttk.Label(panel, text="Category").pack(anchor="w")
        self.category_box = ttk.Combobox(panel, textvariable=self.category, state="readonly", width=24)
        self.category_box.pack(fill="x", pady=(3, 12))
        self.category_box.bind("<<ComboboxSelected>>", self.filter_items)
        ttk.Label(panel, text="Item").pack(anchor="w")
        self.item_box = ttk.Combobox(panel, textvariable=self.item_name, state="readonly", width=24)
        self.item_box.pack(fill="x", pady=(3, 12))
        self.item_box.bind("<<ComboboxSelected>>", self.show_stock)
        self.checkout_search.trace_add("write", self.search_checkout_items)
        ttk.Label(panel, text="Quantity (priced units)").pack(anchor="w")
        ttk.Entry(panel, textvariable=self.order_quantity).pack(fill="x", pady=(3, 12))
        ttk.Label(panel, textvariable=self.stock_info, wraplength=205).pack(anchor="w", pady=(0, 12))
        ttk.Button(panel, text="Add to Cart", command=self.add_to_cart, style="Accent.TButton").pack(fill="x")

        cart_panel = ttk.LabelFrame(self.checkout_tab, text="Current Shopping Cart", padding=12)
        cart_panel.pack(side="left", fill="both", expand=True)
        self.cart_table = self.make_table(cart_panel, ("Item", "Category", "Qty", "Price", "Total"), (125, 85, 48, 105, 75))
        self.cart_count = tk.StringVar()
        self.cart_total = tk.StringVar()
        totals = ttk.Frame(cart_panel)
        totals.pack(fill="x", pady=10)
        ttk.Label(totals, textvariable=self.cart_count).pack(side="left")
        ttk.Label(totals, textvariable=self.cart_total, style="Total.TLabel").pack(side="right")
        buttons = ttk.Frame(cart_panel)
        buttons.pack(fill="x")
        ttk.Button(buttons, text="Remove Selected", command=self.remove_from_cart).pack(side="left")
        ttk.Button(buttons, text="Clear Cart", command=self.clear_cart).pack(side="left", padx=5)
        ttk.Button(buttons, text="Complete Checkout", command=self.complete_checkout, style="Accent.TButton").pack(side="right")

    def make_table(self, parent, columns, widths):
        frame = ttk.Frame(parent)
        frame.pack(fill="both", expand=True)
        table = ttk.Treeview(frame, columns=columns, show="headings", selectmode="browse")
        for column, width in zip(columns, widths):
            table.heading(column, text=column)
            table.column(column, width=width, minwidth=width, anchor="w")
        scrollbar = ttk.Scrollbar(frame, orient="vertical", command=table.yview)
        table.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        table.pack(side="left", fill="both", expand=True)
        return table

    def search_checkout_items(self, *args):
        self.category.set("All Categories")
        self.filter_items()

    def filter_items(self, event=None):
        search_text = self.checkout_search.get().strip().lower()
        category = self.category.get()

        names = sorted(item.name for item in self.inventory.items
                       if (category == "All Categories" or item.category == category)
                       and search_text in item.name.lower())

        self.item_box["values"] = names

        if self.item_name.get() not in names:
            self.item_name.set("")

        if len(names) == 1:
            self.item_name.set(names[0])

        self.show_stock()

        if not names:
            self.stock_info.set("No matching items found.")

# Display all groceries for customers
    def view_all_items(self):
        window = tk.Toplevel(self.root)
        window.title("Nosh & Nibbles | All Items")
        window.geometry("650x520")
        window.configure(bg="#f7f5ed")

        panel = ttk.Frame(window, padding=15)
        panel.pack(fill="both", expand=True)

        ttk.Label(panel, text="Browse All Items",
                  font=("Optima", 22, "bold")).pack(pady=(0, 15))

        table = self.make_table(
            panel,
            ("Item", "Category", "Available", "Price"),
            (150, 100, 80, 130)
        )

        for item in sorted(self.inventory.items, key=lambda item: item.name):
            available = item.quantity - self.cart.items.get(item, 0)
            price = f"${item.price:.2f} {item.unit}".strip()

            table.insert("", "end", values=(
                item.name, item.category, available, price
            ))

        ttk.Button(panel, text="Close",
                   command=window.destroy).pack(pady=(12, 0))

        window.transient(self.root)
        window.grab_set()

    def show_stock(self, event=None):
        item = self.inventory.find_item(self.item_name.get())
        if item is None:
            self.stock_info.set("Choose an item to see its details.")
        else:
            remaining = item.quantity - self.cart.items.get(item, 0)
            self.stock_info.set(f"Available: {remaining}\nPrice: ${item.price:.2f} {item.unit}".strip())

    def add_to_cart(self):
        item = self.inventory.find_item(self.item_name.get())
        if item is None:
            messagebox.showerror("Missing Item", "Please select a category and item.")
            return
        try:
            quantity = int(self.order_quantity.get())
        except ValueError:
            messagebox.showerror("Invalid Quantity", "Enter a whole number for quantity.")
            return
        try:
            self.cart.add_item(item, quantity)
        except ValueError as error:
            messagebox.showerror("Invalid Quantity", str(error))
            return
        self.refresh_cart()
        self.order_quantity.set("1")
        self.status.set(f"Added {quantity} x {item.name} to the cart.")

    def refresh_cart(self):
        self.cart_table.delete(*self.cart_table.get_children())
        for item, quantity in self.cart.items.items():
            self.cart_table.insert("", "end", values=(item.name, item.category, quantity, f"${item.price:.2f} {item.unit}".strip(), f"${item.price * quantity:.2f}"))
        self.cart_count.set(f"Total items: {self.cart.total_items()}")
        self.cart_total.set(f"Subtotal: ${self.cart.subtotal():.2f}")
        self.show_stock()

    def remove_from_cart(self):
        selection = self.cart_table.selection()
        if not selection:
            messagebox.showwarning("No Selection", "Select an item in the cart first.")
            return
        name = self.cart_table.item(selection[0], "values")[0]
        item = self.inventory.find_item(name)
        del self.cart.items[item]
        self.refresh_cart()
        self.status.set(f"Removed {name} from the cart.")

    def clear_cart(self):
        if self.cart.items and not messagebox.askyesno("Clear Cart", "Remove all items from the current cart?"):
            return False
        self.cart.clear()
        self.refresh_cart()
        self.status.set("Cart cleared. Inventory is unchanged.")
        return True

    def new_order(self):
        if self.clear_cart():
            self.category.set("All Categories")
            self.checkout_search.set("")
            self.item_name.set("")
            self.order_quantity.set("1")
            self.filter_items()
            self.tabs.select(self.checkout_tab)
            self.status.set("Ready for a new order.")

    def complete_checkout(self):
        if not self.cart.items:
            messagebox.showwarning("Empty Cart", "Add items to the cart before checking out.")
            return
        if not messagebox.askyesno("Complete Checkout", f"Complete this order for ${self.cart.subtotal():.2f}?"):
            return
        try:
            count, total = self.cart.checkout()
        except ValueError as error:
            messagebox.showerror("Checkout Failed", str(error))
            return
        self.refresh_inventory()
        self.refresh_cart()
        self.status.set(f"Order completed: {count} items, ${total:.2f}.")
        print(f"Order completed: {count} items | Subtotal: ${total:.2f}")
        messagebox.showinfo("Checkout Complete", f"Total items: {count}\nSubtotal: ${total:.2f}\nInventory updated successfully!")

    # Employee login screen

    # Create the employee login screen
    def build_employee_login(self):
        self.employee_password = tk.StringVar()
        self.login_panel = ttk.Frame(self.inventory_tab, padding=24)
        self.login_panel.pack(expand=True)

        ttk.Label(self.login_panel, text="Employees Only",
                  font=("Optima", 22, "bold")).pack(pady=(0, 10))

        ttk.Label(self.login_panel, text="Enter the employee password to manage inventory.").pack(pady=(0, 18))

        ttk.Label(self.login_panel, text="Password").pack(anchor="w")

        self.password_entry = ttk.Entry(self.login_panel,
                                        textvariable=self.employee_password,
                                        show="*", width=30)
        self.password_entry.pack(fill="x", pady=(4, 10))
        self.password_entry.bind("<Return>", self.employee_login)

        ttk.Button(self.login_panel, text="Log In",
                   command=self.employee_login,
                   style="Accent.TButton").pack(fill="x")

        ttk.Label(self.login_panel,
                  text=f"Demo password: {EMPLOYEE_PASSWORD}",
                  font=("Arial", 10)).pack(pady=(14, 0))

        # Create separate frame for employee inventory controls
        self.inventory_content = ttk.Frame(self.inventory_tab)

        employee_bar = ttk.Frame(self.inventory_content)
        employee_bar.pack(fill="x", pady=(0, 10))

        ttk.Label(employee_bar, text="Employee Access",
                  font=("Arial", 12, "bold")).pack(side="left")

        ttk.Button(employee_bar, text="Log Out",
                   command=self.employee_logout).pack(side="right")

        self.inventory_body = ttk.Frame(self.inventory_content)
        self.inventory_body.pack(fill="both", expand=True)

    # Verify employee password
    def employee_login(self, event=None):
        if self.tabs.select() != str(self.inventory_tab) or self.employee_logged_in:
            return

        if self.employee_password.get() != EMPLOYEE_PASSWORD:
            messagebox.showerror("Access Denied",
                                 "Incorrect password. Please try again.",
                                 parent=self.root)
            self.employee_password.set("")
            self.password_entry.focus_set()
            return

        self.employee_logged_in = True
        self.employee_password.set("")
        self.login_panel.pack_forget()
        self.refresh_inventory_table()
        self.inventory_content.pack(fill="both", expand=True)
        self.status.set("")

    # Log out and hide inventory controls
    def employee_logout(self):
        self.employee_logged_in = False
        self.employee_password.set("")
        self.inventory_content.pack_forget()
        self.clear_form()
        self.search.set("")
        self.login_panel.pack(expand=True)
        self.status.set("")

        if self.tabs.select() == str(self.inventory_tab):
            self.password_entry.focus_set()

    # Automatically log out when returning to checkout
    def on_tab_changed(self, event=None):
        if self.tabs.select() == str(self.checkout_tab):
            if self.employee_logged_in:
                self.employee_logout()
            else:
                self.employee_password.set("")
        elif not self.employee_logged_in:
            self.password_entry.focus_set()

    def build_inventory(self):
        table_panel = ttk.Frame(self.inventory_body)
        table_panel.pack(side="left", fill="both", expand=True, padx=(0, 12))
        search_panel = ttk.Frame(table_panel)
        search_panel.pack(fill="x", pady=(0, 8))
        ttk.Label(search_panel, text="Search inventory:").pack(side="left")
        self.search = tk.StringVar()
        ttk.Entry(search_panel, textvariable=self.search).pack(side="left", fill="x", expand=True, padx=6)
        ttk.Button(search_panel, text="Clear", command=lambda: self.search.set("")).pack(side="right")
        self.inventory_table = self.make_table(table_panel, ("Item", "Qty", "Price", "Category"), (130, 50, 115, 85))
        self.inventory_table.bind("<<TreeviewSelect>>", self.select_inventory_item)
        self.search.trace_add("write", lambda *args: self.refresh_inventory_table())
        self.inventory_value = tk.StringVar()
        ttk.Label(table_panel, textvariable=self.inventory_value, style="Total.TLabel").pack(anchor="w", pady=8)

        form = ttk.LabelFrame(self.inventory_body, text="Manage Inventory", padding=12)
        form.pack(side="right", fill="y")
        self.fields = {}
        for field, label in (("name", "Item Name"), ("quantity", "Quantity"), ("price", "Price ($)"), ("category", "Category"), ("unit", "Price Unit (optional)")):
            self.fields[field] = tk.StringVar()
            ttk.Label(form, text=label).pack(anchor="w")
            ttk.Entry(form, textvariable=self.fields[field], width=24).pack(fill="x", pady=(3, 7))
        ttk.Button(form, text="New Item / Clear Form", command=self.clear_form).pack(fill="x", pady=2)
        ttk.Button(form, text="Add New Item", command=self.add_inventory_item, style="Accent.TButton").pack(fill="x", pady=2)
        ttk.Button(form, text="Save Changes", command=self.edit_inventory_item).pack(fill="x", pady=2)
        ttk.Button(form, text="Remove Item", command=self.remove_inventory_item).pack(fill="x", pady=2)

    def refresh_inventory(self):
        self.refresh_inventory_table()
        categories = sorted(set(item.category for item in self.inventory.items))
        categories.insert(0, "All Categories")
        self.category_box["values"] = categories
        if self.category.get() not in categories:
            self.category.set("All Categories")
        self.filter_items()

    def refresh_inventory_table(self):
        # Reset an existing selection so the form cannot show stale stock.
        if self.selected_item is not None:
            self.clear_form()
        self.inventory_table.delete(*self.inventory_table.get_children())
        search_text = self.search.get().strip().lower()
        for item in sorted(self.inventory.items, key=lambda item: item.name.lower()):
            if search_text in item.name.lower():
                self.inventory_table.insert("", "end", values=(item.name, item.quantity, f"${item.price:.2f} {item.unit}".strip(), item.category))
        total = sum(item.total_value() for item in self.inventory.items)
        self.inventory_value.set(f"Total inventory value: ${total:,.2f}")

    def select_inventory_item(self, event=None):
        selection = self.inventory_table.selection()
        if selection:
            name = self.inventory_table.item(selection[0], "values")[0]
            self.selected_item = self.inventory.find_item(name)
            if self.selected_item:
                for field, variable in self.fields.items():
                    value = getattr(self.selected_item, field)
                    variable.set(f"{value:.2f}" if field == "price" else str(value))

    def clear_form(self):
        self.selected_item = None
        if self.inventory_table.selection():
            self.inventory_table.selection_remove(*self.inventory_table.selection())
        for variable in self.fields.values():
            variable.set("")

    def read_form(self):
        name = self.fields["name"].get().strip()
        category = self.fields["category"].get().strip()
        unit = self.fields["unit"].get().strip()
        if not name or not category:
            raise ValueError("Item name and category cannot be empty.")
        try:
            quantity = int(self.fields["quantity"].get())
            price = float(self.fields["price"].get())
        except ValueError:
            raise ValueError("Quantity must be a whole number and price must be numeric.")
        if quantity < 0 or price < 0 or not math.isfinite(price):
            raise ValueError("Quantity and price must be finite and nonnegative.")
        # Store prices to two decimal places, as in the original inventory.
        return name, quantity, round(price, 2), category, unit

    def add_inventory_item(self):
        if not self.employee_logged_in or self.tabs.select() != str(self.inventory_tab):
            messagebox.showwarning("Employees Only",
                                   "Log in to manage inventory.",
                                   parent=self.root)
            return
        try:
            name, quantity, price, category, unit = self.read_form()
            if not self.inventory.add_item(Item(name, quantity, price, category, unit)):
                raise ValueError("An item with that name already exists.")
        except ValueError as error:
            messagebox.showerror("Invalid Item", str(error))
            return
        self.clear_form()
        self.refresh_inventory()
        self.status.set(f"Added {name} to inventory.")

    def edit_inventory_item(self):
        if not self.employee_logged_in or self.tabs.select() != str(self.inventory_tab):
            messagebox.showwarning("Employees Only",
                                   "Log in to manage inventory.",
                                   parent=self.root)
            return
        item = self.selected_item
        if item is None or item not in self.inventory.items:
            messagebox.showwarning("No Selection", "Select an existing inventory item first.")
            return
        if item in self.cart.items:
            messagebox.showwarning("Item in Cart", "Remove this item from the cart before editing it.")
            return
        try:
            name, quantity, price, category, unit = self.read_form()
            existing = self.inventory.find_item(name)
            if existing is not None and existing is not item:
                raise ValueError("An item with that name already exists.")
        except ValueError as error:
            messagebox.showerror("Invalid Item", str(error))
            return
        item.name = name
        for field, value in (("quantity", quantity), ("price", price), ("category", category), ("unit", unit)):
            self.inventory.update_item(item, field, value)
        self.clear_form()
        self.refresh_inventory()
        self.status.set(f"Updated {name} successfully.")

    def remove_inventory_item(self):
        if not self.employee_logged_in or self.tabs.select() != str(self.inventory_tab):
            messagebox.showwarning("Employees Only",
                                   "Log in to manage inventory.",
                                   parent=self.root)
            return
        item = self.selected_item
        if item is None or item not in self.inventory.items:
            messagebox.showwarning("No Selection", "Select an existing inventory item first.")
            return
        if item in self.cart.items:
            messagebox.showwarning("Item in Cart", "Remove this item from the cart before deleting it.")
            return
        if messagebox.askyesno("Remove Item", f"Remove {item.name} from inventory?"):
            self.inventory.remove_item(item)
            self.clear_form()
            self.refresh_inventory()
            self.status.set(f"Removed {item.name} from inventory.")

    def exit_app(self):
        if self.cart.items and not messagebox.askyesno("Exit", "An unfinished order will be lost. Exit anyway?"):
            return
        self.root.destroy()


# Start the application only when main.py is run directly.
if __name__ == "__main__":
    root = tk.Tk()
    app = NoshNibblesApp(root, inventory)
    root.mainloop()
