import customtkinter as ctk
from database import get_sales, get_products
from datetime import datetime


class DashboardPage(ctk.CTkFrame):

    def __init__(self, master):
        super().__init__(master)

        dashboard_heading = ctk.CTkLabel(
            self, 
            text="Dashboard Overview", 
            font=ctk.CTkFont(size=26, weight="bold")
        )
        dashboard_heading.pack(pady=30)



        #----CARDS_CONTAINER----(FOR BETTER CONTROL)
        cards_container = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        cards_container.pack(fill="x", padx=20, pady=20)

        for column in range(4):
            cards_container.grid_columnconfigure(column, weight=1)

        # ------ LOW STOCK CARD ------
        low_stock_card = ctk.CTkFrame(
            cards_container,
            width=180,
            height=110,
            fg_color="#FFFFFF",
            corner_radius=12,
            border_width=1
        )
        low_stock_card.grid(row=0, column=0, padx=20, pady=10, sticky="nsew")
        low_stock_card.pack_propagate(False)

        low_stock_heading = ctk.CTkLabel(
            low_stock_card,
            text="Low Stock Items",
            font=ctk.CTkFont(size=12, weight="bold")
        )
        low_stock_heading.pack(pady=(12, 4))

        self.low_stock_value = ctk.CTkLabel(
            low_stock_card,
            text="0",
            font=ctk.CTkFont(size=24, weight="bold"),
            text_color="#DC2626"
        )
        self.low_stock_value.pack(pady=4)

        low_stock_description = ctk.CTkLabel(
            low_stock_card,
            wraplength=140,
            text="Products needing restocking",
            font=ctk.CTkFont(size=12, weight="bold")
        )
        low_stock_description.pack(pady=2)

        # ------ TOTAL PRODUCTS CARD ------
        products_card = ctk.CTkFrame(
            cards_container,
            width=180,
            height=110,
            fg_color="#FFFFFF",
            corner_radius=12,
            border_width=1
        )
        products_card.grid(row=0, column=1, padx=20, pady=10, sticky="nsew")
        products_card.pack_propagate(False)

        products_heading = ctk.CTkLabel(
            products_card,
            wraplength=140,
            text="Total Products",
            font=ctk.CTkFont(size=12, weight="bold")
        )
        products_heading.pack(pady=(12, 4))

        self.products_value = ctk.CTkLabel(
            products_card,
            text="0",
            font=ctk.CTkFont(size=24, weight="bold")
        )
        self.products_value.pack(pady=4)

        products_description = ctk.CTkLabel(
            products_card,
            wraplength=140,
            text="Products in inventory",
            font=ctk.CTkFont(size=12, weight="bold")
        )
        products_description.pack(pady=4)



        #------SALES_CARD------
        sales_card = ctk.CTkFrame(
            cards_container, 
            width=180, 
            height=110, 
            fg_color="#FFFFFF", 
            corner_radius=12, 
            border_width=1
        )
        sales_card.grid(row=0, column=2, padx=20, pady=10, sticky="nsew")
        sales_card.pack_propagate(False)

        first_s = ctk.CTkLabel(
            sales_card, 
            text="Today's Sales",
            font=ctk.CTkFont(size=12, weight="bold")
        )
        first_s.pack(pady=(12, 4))

        self.sales_value = ctk.CTkLabel(
            sales_card, 
            text="$0.00",
            font=ctk.CTkFont(size=24, weight="bold")
        )
        self.sales_value.pack(pady=4)

        third_s = ctk.CTkLabel(
            sales_card, 
            text="Today's total revenue", 
            wraplength=140, 
            justify="center", 
            font=ctk.CTkFont(size=12, weight="bold")
        )
        third_s.pack(pady=4)



        #------TRANSACTIONS_CARD------
        transactions_card = ctk.CTkFrame(
            cards_container, 
            width=180, 
            height=110, 
            fg_color="#FFFFFF", 
            corner_radius=12, 
            border_width=1
        )
        transactions_card.grid(row=0, column=3, padx=20, pady=10, sticky="nsew")
        transactions_card.pack_propagate(False)

        first_t = ctk.CTkLabel(
            transactions_card, 
            text="Total Transactions", 
            font=ctk.CTkFont(size=12, weight="bold")
        )
        first_t.pack(pady=(12, 4))

        self.transactions_value = ctk.CTkLabel(
            transactions_card, 
            text="0", 
            font=ctk.CTkFont(size=24, weight="bold")
        )
        self.transactions_value.pack(pady=4)

        third_t = ctk.CTkLabel(
            transactions_card, 
            text="Today's transactions", 
            wraplength=180, 
            justify="center", 
            font=ctk.CTkFont(size=12, weight="bold")
        )
        third_t.pack(pady=(4))



        #------RECENT_SALES_HISTORY-------
        recent_sales_frame = ctk.CTkFrame(
            self, 
            width=500, 
            height=250, 
            fg_color="#FFFFFF",
            corner_radius=12, 
            border_width=1
        )
        recent_sales_frame.pack(side="top", fill="x", padx=20, pady=20)
        recent_sales_frame.pack_propagate(False)



        #------RECENT_SALES_HEADING-------
        recent_sales_heading = ctk.CTkLabel(
            recent_sales_frame, 
            text="Recent Sales", 
            font=ctk.CTkFont(size=20, weight="bold")
        )
        recent_sales_heading.pack(pady=(4))



        #------RECENT_SALES_TRANSACTIONS------
        self.recent_sales_list = ctk.CTkFrame(
            recent_sales_frame,
            fg_color="transparent"
        )
        self.recent_sales_list.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=5
        )

        self.load_dashboard_data()




    def load_dashboard_data(self):

        all_sales = get_sales()
        recent_sales = all_sales[:5]

        for widget in self.recent_sales_list.winfo_children():
            widget.destroy()

        for sale_id, sale_date, item_count, total, discount in recent_sales:
            sale_label = ctk.CTkLabel(
                self.recent_sales_list,
                text=f"Sale #{sale_id}  |  {sale_date}  |  ${total:.2f}",
                font=ctk.CTkFont(size=13, weight="bold")
            )
            sale_label.pack(pady=5)

        all_products = get_products()

        total_products = len(all_products)

        low_stock_items = sum(
            1 for product in all_products
            if product[3] <= 5
        )
        self.low_stock_value.configure(text=str(low_stock_items))
        self.products_value.configure(text=str(total_products))

        today = datetime.now().strftime("%Y-%m-%d")

        today_sales = [
            sale for sale in all_sales
            if sale[1].startswith(today)
        ]

        total_revenue = sum(sale[3] for sale in today_sales)
        total_transactions = len(today_sales)

        self.sales_value.configure(text=f"${total_revenue:.2f}")
        self.transactions_value.configure(text=str(total_transactions))
