import customtkinter as ctk
from pages.inventory import InventoryPage
from database import create_tables
from pages.pos import POSPage
from pages.dashboard import DashboardPage
from pages.sales import SalesPage


create_tables()

app = ctk.CTk()

app.title("GroceryPOS - Management System")
app.geometry("1000x600")


#-----SIDEBAR-----
sidebar = ctk.CTkFrame(app, width=200)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)



#-----MAIN_CONTENT------
main_content = ctk.CTkFrame(app)
main_content.pack(side="right", fill="both", expand=True)

#------PAGES------

dashboard_page = DashboardPage(main_content)
pos_page = POSPage(main_content)

def refresh_after_inventory_change():
    pos_page.load_products()
    dashboard_page.load_dashboard_data()


inventory_page = InventoryPage(
    main_content,
    on_products_changed=refresh_after_inventory_change
)




def refresh_after_sale():
    inventory_page.load_inventory()
    sales_page.load_sales()
    dashboard_page.load_dashboard_data()

pos_page.on_sale_completed = refresh_after_sale

sales_page = SalesPage(main_content)

#---TOUCHPAD SCROLLING WORKAROUND---

def decode_touchpad_delta(raw_delta):
    raw = raw_delta & 0xFFFFFFFF

    delta_y = raw & 0xFFFF

    if delta_y >= 0x8000:
        delta_y -= 0x10000

    return delta_y


def trackpad_scroll(event):

    delta_y = decode_touchpad_delta(event.delta)

    if not delta_y:
        return

    # Get the mouse pointer position
    pointer_x = event.x_root
    pointer_y = event.y_root

    # Check whether the pointer is inside a scrollable area
    def pointer_over(canvas):

        x = canvas.winfo_rootx()
        y = canvas.winfo_rooty()

        width = canvas.winfo_width()
        height = canvas.winfo_height()

        return (
            x <= pointer_x <= x + width
            and y <= pointer_y <= y + height
        )


    # Transaction details popup
    if hasattr(sales_page, "details_canvas"):
        details_canvas = sales_page.details_canvas

        if details_canvas.winfo_exists():
            if pointer_over(details_canvas):
                details_canvas.yview_scroll(-delta_y, "units")
                return "break"

    # POS page
    if pos_page.winfo_ismapped():

        product_canvas = pos_page.product_frame._parent_canvas
        cart_canvas = pos_page.cart_items_frame._parent_canvas

        if pointer_over(product_canvas):
            product_canvas.yview_scroll(-delta_y, "units")
            return "break"

        if pointer_over(cart_canvas):
            cart_canvas.yview_scroll(-delta_y, "units")
            return "break"

    # Inventory page
    if inventory_page.winfo_ismapped():

        inventory_canvas = (
            inventory_page.products_list_frame._parent_canvas
        )

        if pointer_over(inventory_canvas):
            inventory_canvas.yview_scroll(-delta_y, "units")
            return "break"

    # Sales page
    if sales_page.winfo_ismapped():

        sales_canvas = sales_page.records_frame._parent_canvas

        if pointer_over(sales_canvas):
            sales_canvas.yview_scroll(-delta_y, "units")
            return "break"

app.bind_all(
    "<TouchpadScroll>",
    trackpad_scroll,
    add="+"
)



#------SIDEBAR_HEADIING------
heading = ctk.CTkLabel(
    sidebar, 
    text="GroceryPOS", 
    font=ctk.CTkFont(size=20, weight="bold")
)
heading.pack(pady=30)



#------NEVIGATION------
dashboard = ctk.CTkButton(
    sidebar, 
    text="Dashboard", 
    command=lambda: show_page(dashboard_page, dashboard)
)
dashboard.pack(pady=15)

pos = ctk.CTkButton(
    sidebar, 
    text="Point Of Sale", 
    command=lambda: show_page(pos_page, pos)
)
pos.pack(pady=15)

inventory = ctk.CTkButton(
    sidebar, 
    text="Inventory",
    command=lambda: show_page(inventory_page, inventory)
)
inventory.pack(pady=15)

sales = ctk.CTkButton(
    sidebar, 
    text="Sales",
    command=lambda: show_page(sales_page, sales)
)
sales.pack(pady=15)








# FUNCTION TO HIDE ALL EXISTING WIDGETS AND DISPLAY THE SELECTED ONE.
def show_page(page, active_button):
    for widget in main_content.winfo_children():
        widget.pack_forget()

    page.pack(fill="both", expand=True)

    navigation_buttons = [dashboard, pos, inventory, sales]

    for button in navigation_buttons:
        button.configure(
            fg_color="gray",
            text_color=("white", "white")
        )

    active_button.configure(
        fg_color=("#1C67CA", "#1C67CA"),
        text_color=("#FFFFFF", "#FFFFFF")
    )


show_page(dashboard_page, dashboard)    








app.mainloop()