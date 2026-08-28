import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

from Scraper import scrape_ebay
import functions_Visual as fv



#main window (white)


root = tk.Tk()
root.title("eBay Scraper Analysis Application")
root.geometry("1250x720")
root.configure(bg="#201e1e") #background



# TITLE


title_label = tk.Label(
    root,
    text="Dashboard",
    font=("Times", 22, "bold"),
    bg="#f2f2f2",
    fg="#1C3365"
)

title_label.pack(pady=10)



# top query input  frame 


query_frame = tk.Frame(root, bg="#f2f2f2")
query_frame.pack(fill="x", padx=20, pady=5)

query_label = tk.Label(
    query_frame,
    text="Search Query:",
    font=("Arial", 12, "bold"),
    bg="#f2f2f2"
)

query_label.pack(side="left", padx=5)

query_entry = tk.Entry(
    query_frame,
    font=("Arial", 12),
    width=40
)

query_entry.pack(side="left", padx=5)
query_entry.insert(0, "Enter search query...") #default search query



# MAIN FRAME


main_frame = tk.Frame(root, bg="#f2f2f2")
main_frame.pack(fill="both", expand=True, padx=15, pady=10)



# LEFT FRAME


left_frame = tk.Frame(main_frame, bg="#f2f2f2")
left_frame.pack(side="left", fill="y", padx=10)


# RIGHT FRAME


right_frame = tk.Frame(main_frame, bg="#f2f2f2")
right_frame.pack(side="right", fill="both", expand=True, padx=10)


# OUTPUT TEXT #small box top right 


output_text = tk.Text(
    right_frame,
    height=7,
    font=("Consolas", 10),
    bg="white",
    fg="black"
)

output_text.pack(fill="x", pady=5)



# TABLE FRAME # large box bottom right


table_frame = tk.Frame(right_frame)
table_frame.pack(fill="both", expand=True)

tree = ttk.Treeview(table_frame)

tree.pack(side="left", fill="both", expand=True)

scroll_y = ttk.Scrollbar(table_frame, orient="vertical", command=tree.yview)
scroll_y.pack(side="right", fill="y")

scroll_x = ttk.Scrollbar(right_frame, orient="horizontal", command=tree.xview)
scroll_x.pack(fill="x")

tree.configure(yscrollcommand=scroll_y.set)
tree.configure(xscrollcommand=scroll_x.set)



# HELPER FUNCTIONS


def clear_output():
    output_text.delete("1.0", tk.END)


def show_output(text):
    clear_output()
    output_text.insert(tk.END, text)


def show_table(dataframe):

    tree.delete(*tree.get_children())

    if dataframe is None or len(dataframe) == 0:
        show_output("No data to show.")
        return

    columns = list(dataframe.columns)

    tree["columns"] = columns
    tree["show"] = "headings"

    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, width=150, anchor="w")

    for index, row in dataframe.iterrows():
        values = []

        for col in columns:
            value = str(row[col])

            if len(value) > 80:
                value = value[:80] + "..."

            values.append(value)

        tree.insert("", "end", values=values)


def run_search(): # get query, validate
    query = query_entry.get().strip()

    if query == "": #empty
        messagebox.showwarning("Warning", "Please enter a search query.")
        return

    show_output("Searching eBay using SerpApi...\nPlease wait.")

    root.update()

    try:
        df = scrape_ebay(query)

        fv.set_data(df)

        show_table(fv.get_data())

        show_output(
            "Search completed successfully.\n"
            + "Query: " + query + "\n"
            + "Total products: " + str(len(df))
        )

    except Exception as e:
        messagebox.showerror("Error", str(e))


def show_data():
    show_table(fv.get_data())
    show_output("Showing scraped data.")


def sort_price():
    sorted_df = fv.sort_by_price()
    show_table(sorted_df)
    show_output("Data sorted by price from low to high.")


def show_most_expensive():
    data = fv.get_most_expensive()
    show_table(data)
    show_output("Showing top 10 most expensive products.")


def show_cheapest():
    data = fv.get_cheapest()
    show_table(data)
    show_output("Showing top 10 cheapest products.")


def show_basic_info():
    show_output(fv.show_basic_info())


def show_conditions():
    show_output(fv.show_conditions())


def show_top_sellers():
    show_output(fv.show_top_sellers())


def run_visual(function):
    if len(fv.get_data()) == 0:
        messagebox.showwarning("Warning", "Search first before opening visuals.")
        return

    try:
        function()
    except Exception as e:
        messagebox.showerror("Error", str(e))


def save_data():
    if len(fv.get_data()) == 0:
        messagebox.showwarning("Warning", "Search first before saving data.")
        return

    message = fv.save_new_dataframe()
    messagebox.showinfo("Saved", message)

# EXIT
def exit_program():
    root.destroy()



# BUTTON STYLE


def make_button(text, command, row, col):
    button = tk.Button(
        left_frame,
        text=text,
        command=command,
        width=22,
        height=2,
        font=("Arial", 9, "bold"),
        bg="#1f2937",
        fg="white",
        activebackground="#374151",
        activeforeground="white"
    )

    button.grid(row=row, column=col, padx=4, pady=4)



# SEND BUTTON


send_button = tk.Button(
    query_frame,
    text="Send",
    command=run_search,
    font=("Arial", 11, "bold"),
    width=12,
    bg="#2563eb",
    fg="white",
    activebackground="#1d4ed8",
    activeforeground="white"
)

send_button.pack(side="left", padx=5)



# BUTTONS


make_button("Show Data", show_data, 0, 0)
make_button("Sort by Price", sort_price, 0, 1)

make_button("Basic Info", show_basic_info, 1, 0)
make_button("Most Expensive", show_most_expensive, 1, 1)

make_button("Cheapest", show_cheapest, 2, 0)
make_button("Conditions", show_conditions, 2, 1)

make_button("Top Sellers", show_top_sellers, 3, 0)
make_button("Save Data", save_data, 3, 1)

make_button("Plot Top Expensive", lambda: run_visual(fv.plot_top_expensive), 4, 0)
make_button("Plot Conditions", lambda: run_visual(fv.plot_condition_count), 4, 1)

make_button("Plot Top Sellers", lambda: run_visual(fv.plot_top_sellers), 5, 0)
make_button("Plot Shipping", lambda: run_visual(fv.plot_shipping), 5, 1)

make_button("Price vs Reviews", lambda: run_visual(fv.plot_price_reviews), 6, 0)
make_button("Heatmap", lambda: run_visual(fv.plot_heatmap), 6, 1)

make_button("3D Chart", lambda: run_visual(fv.plot_3d), 7, 0)
make_button("Network Graph", lambda: run_visual(fv.plot_network_graph), 7, 1)

make_button("Exit", exit_program, 8, 0)


# START MESSAGE


show_output(
    "Enter a search query like laptop, iphone, camera, headphones.\n"
    "Then click Send.\n\n"
    "After that, you can show data, sort by price, and open all visuals."
)



# RUN GUI


root.mainloop()