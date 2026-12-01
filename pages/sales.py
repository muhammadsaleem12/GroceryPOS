import customtkinter as ctk
from database import get_sales, get_sale_items



class SalesPage(ctk.CTkFrame):

    def __init__(self, master):
        super().__init__(master)

        title = ctk.CTkLabel(
            self,
            text="Sales History",
            font=ctk.CTkFont(size=26, weight="bold")
        )
        title.pack(anchor="w", padx=25, pady=25)

        summary_frame = ctk.CTkFrame(self)
        summary_frame.pack(fill="x", padx=25, pady=10)

        # Revenue Card
        revenue_card = ctk.CTkFrame(summary_frame)
        revenue_card.pack(side="left", fill="both", expand=True, padx=5, pady=5)

        revenue_title = ctk.CTkLabel(
            revenue_card,
            text="Total Revenue",
            font=ctk.CTkFont(size=14)
        )
        revenue_title.pack(pady=(15, 5))

        self.revenue_value = ctk.CTkLabel(
            revenue_card,
            text="$0.00",
            font=ctk.CTkFont(size=22, weight="bold")
        )
        self.revenue_value.pack(pady=(0, 15))

        # Transactions Card
        transactions_card = ctk.CTkFrame(summary_frame)
        transactions_card.pack(side="left", fill="both", expand=True, padx=5, pady=5)

        transactions_title = ctk.CTkLabel(
            transactions_card,
            text="Total Transactions",
            font=ctk.CTkFont(size=14)
        )
        transactions_title.pack(pady=(15, 5))

        self.transactions_value = ctk.CTkLabel(
            transactions_card,
            text="0",
            font=ctk.CTkFont(size=22, weight="bold")
        )
        self.transactions_value.pack(pady=(0, 15))

        # Average Sale Card
        average_card = ctk.CTkFrame(summary_frame)
        average_card.pack(side="left", fill="both", expand=True, padx=5, pady=5)

        average_title = ctk.CTkLabel(
            average_card,
            text="Average Sale",
            font=ctk.CTkFont(size=14)
        )
        average_title.pack(pady=(15, 5))

        self.average_value = ctk.CTkLabel(
            average_card,
            text="$0.00",
            font=ctk.CTkFont(size=22, weight="bold")
        )
        self.average_value.pack(pady=(0, 15))
        
        
        # Sales History Section
        history_frame = ctk.CTkFrame(self)
        history_frame.pack(fill="both", expand=True, padx=25, pady=15)

        history_title = ctk.CTkLabel(
            history_frame,
            text="Sales History",
            font=ctk.CTkFont(size=20, weight="bold")
        )
        history_title.pack(anchor="w", padx=15, pady=15)

        # Sales search bar
        search_frame = ctk.CTkFrame(
            history_frame,
            fg_color="transparent"
        )
        search_frame.pack(fill="x", padx=15, pady=5)

        self.search_entry = ctk.CTkEntry(
            search_frame,
            placeholder_text="Search by Sale ID or date...",
            width=280, 
            height=35
        )
        self.search_entry.pack(side="left", padx=(0, 10))

        search_button = ctk.CTkButton(
            search_frame,
            text="Search",
            width=90,
            command=self.search_sales
        )
        search_button.pack(side="left")

        clear_button = ctk.CTkButton(
            search_frame,
            text="Clear",
            width=70,
            fg_color="gray",
            hover_color="gray30",
            command=self.clear_search
        )
        clear_button.pack(side="left", padx=10)

        


        # Table Header 
        table_header = ctk.CTkFrame(
            history_frame,
            fg_color="transparent",
        )
        table_header.pack(fill="x", padx=15, pady=5)

        columns = ["Sale ID", "Date", "Items", "Subtotal", "Discount", "Total", "Action"]

        for index, column in enumerate(columns):
            table_header.grid_columnconfigure(
                index, weight=1, uniform="sales_columns"
            )

            label = ctk.CTkLabel(
                table_header,
                text=column,
                font=("Arial", 14, "bold")
            )
            label.grid(row=0, column=index, sticky="ew", padx=5, pady=8)



        # Transaction records container
        self.records_frame = ctk.CTkScrollableFrame(history_frame)
        self.records_frame.pack(fill="both", expand=True, padx=15, pady=10)

        self.load_sales()




    def load_sales(self, filtered_sales=None):

        for widget in self.records_frame.winfo_children():
            widget.destroy()

        all_sales = get_sales()

        sales = filtered_sales if filtered_sales is not None else all_sales 

        # Update summary cards
        total_revenue = sum(sale[3] for sale in all_sales)
        total_transactions = len(all_sales)

        average_sale = (
            total_revenue / total_transactions
            if total_transactions > 0
            else 0
        )


        self.revenue_value.configure(text=f"${total_revenue:.2f}")
        self.transactions_value.configure(text=str(total_transactions))
        self.average_value.configure(text=f"${average_sale:.2f}")




        # Create a row for each transaction
        for sale_id, sale_date, item_count, total, discount in sales:

            row_frame = ctk.CTkFrame(
                self.records_frame,
                fg_color="transparent"
            )
            row_frame.pack(fill="x", padx=5, pady=5)

            subtotal = total + discount

            values = [
                sale_id,
                sale_date.replace(" ", "\n"),
                item_count,
                f"${subtotal:.2f}",
                f"${discount:.2f}",
                f"${total:.2f}",
            ]

        

            # Configure the seven transaction columns
            for column in range(7):
                row_frame.grid_columnconfigure(
                    column, weight=1, uniform="sales_columns"
                )

            # Display transaction values
            for index, value in enumerate(values):
                label = ctk.CTkLabel(
                    row_frame,
                    text=str(value)
                )
                label.grid(
                    row=0,
                    column=index,
                    sticky="ew",
                    padx=5,
                    pady=5
                )

            # Action button belongs in column 7
            details_button = ctk.CTkButton(
                row_frame,
                text="View Details",
                width=90,
                command=lambda sid=sale_id, date=sale_date, amount=total, disc=discount:
                    self.show_sale_details(sid, date, amount, disc)
            )

            details_button.grid(
                row=0,
                column=6,
                sticky="ew",
                padx=5,
                pady=5
            )

    def search_sales(self):
        search_text = self.search_entry.get().strip().lower()

        if not search_text:
            self.load_sales()
            return

        all_sales = get_sales()

        filtered_sales = [
            sale for sale in all_sales
            if search_text in str(sale[0]).lower()
            or search_text in sale[1].lower()
        ]

        self.load_sales(filtered_sales)


    def clear_search(self):
        self.search_entry.delete(0, "end")
        self.load_sales()



    def show_sale_details(self, sale_id, sale_date, total, discount):
        items = get_sale_items(sale_id)

        details_window = ctk.CTkToplevel(self)
        details_window.title(f"Sale #{sale_id} Details")
        details_window.geometry("500x550")
        details_window.resizable(False, False)
        details_window.transient(self.winfo_toplevel())
        details_window.grab_set()

        # Receipt heading
        ctk.CTkLabel(
            details_window,
            text=f"Sale #{sale_id}",
            font=("Arial", 24, "bold")
        ).pack(pady=(20, 5))

        ctk.CTkLabel(
            details_window,
            text=sale_date,
        ).pack(pady=(0, 20))

        # Product table heading
        header = ctk.CTkFrame(details_window)
        header.pack(fill="x", padx=20, pady=5)

        for column, heading in enumerate(["Product", "Price", "Qty", "Total"]):
            ctk.CTkLabel(
                header,
                text=heading,
                font=("Arial", 30, "bold")
            ).grid(row=0, column=column, padx=10, pady=8, sticky="ew")

        for column in range(4):
            header.grid_columnconfigure(column, weight=1)


        # Scrollable product list
        items_frame = ctk.CTkScrollableFrame(
            details_window,
            height=220
        )
        items_frame.pack(fill="both", expand=True, padx=20, pady=5)

        self.details_canvas = items_frame._parent_canvas

        # Configure shared receipt columns
        items_frame.grid_columnconfigure(0, weight=3, uniform="receipt")
        items_frame.grid_columnconfigure(1, weight=1, uniform="receipt")
        items_frame.grid_columnconfigure(2, weight=1, uniform="receipt")
        items_frame.grid_columnconfigure(3, weight=1, uniform="receipt")

        # Display all products using the same grid
        for index, (name, price, quantity) in enumerate(items):

            values = [
                name,
                f"${price:.2f}",
                quantity,
                f"${price * quantity:.2f}"
            ]

            for column, value in enumerate(values):
                label = ctk.CTkLabel(
                    items_frame,
                    text=str(value),
                    wraplength=140 if column == 0 else 0,
                    anchor="w" if column == 0 else "e"
                )

                label.grid(
                    row=index,
                    column=column,
                    padx=5,
                    pady=8,
                    sticky="ew"
                )

        # Receipt totals
        subtotal = total + discount

        total_frame = ctk.CTkFrame(details_window)
        total_frame.pack(fill="x", padx=20, pady=20)

        ctk.CTkLabel(
            total_frame,
            text=f"Subtotal ${subtotal:.2f}"
        ).pack(anchor="e", padx=15, pady=5)
        
        ctk.CTkLabel(
            total_frame,
            text=f"Discount ${discount:.2f}"
        ).pack(anchor="e", padx=15, pady=5)
        
        ctk.CTkLabel(
            total_frame,
            text=f"Total ${total:.2f}",
            font=("Arial", 18, "bold")
        ).pack(anchor="e", padx=15, pady=5)
