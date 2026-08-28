import pandas as pd
import matplotlib.pyplot as plt
import networkx as nx
from mpl_toolkits.mplot3d import Axes3D



#make dataframe global
new_df = pd.DataFrame()



# clean the price


def clean_price(price):
    price = str(price)

    price = price.replace("$", "")
    price = price.replace(",", "")
    price = price.replace("US", "")
    price = price.replace("EGP", "")
    price = price.strip()

    if "to" in price:
        price = price.split("to")[0]

    words = price.split()

    for word in words:
        number = ""

        for char in word:
            if char.isdigit() or char == ".":
                number = number + char

        try:
            return float(number)
        except:
            pass

    return 0


def clean_reviews(reviews):
    reviews = str(reviews)
    reviews = reviews.replace(",", "")

    number = ""

    for char in reviews:
        if char.isdigit():
            number = number + char

    try:
        return int(number)
    except:
        return 0


def clean_feedback(feedback):
    feedback = str(feedback)
    feedback = feedback.replace("%", "")
    feedback = feedback.strip()

    number = ""

    for char in feedback:
        if char.isdigit() or char == ".":
            number = number + char

    try:
        return float(number)
    except:
        return 0



# set the dataframe with cleaned data


def set_data(df):
    global new_df

    new_df = df.copy()
    new_df = new_df.fillna("N/A")

    new_df["Clean Price"] = new_df["Price"].apply(clean_price)
    new_df["Clean Reviews"] = new_df["Reviews"].apply(clean_reviews)
    new_df["Clean Seller Feedback"] = new_df["Seller Feedback"].apply(clean_feedback)

    return new_df




# get data func

def get_data():
    return new_df


def sort_by_price():
    sorted_df = new_df[new_df["Clean Price"] > 0]
    sorted_df = sorted_df.sort_values(by="Clean Price", ascending=True)
    return sorted_df


def get_most_expensive():
    expensive = new_df.sort_values(by="Clean Price", ascending=False).head(10)
    return expensive


def get_cheapest():
    cheap = new_df[new_df["Clean Price"] > 0]
    cheap = cheap.sort_values(by="Clean Price", ascending=True).head(10)
    return cheap

# show basic info about the data
def show_basic_info():
    text = ""
    text = text + "Total Products: " + str(len(new_df)) + "\n\n"
    text = text + "Columns:\n"

    for col in new_df.columns:
        text = text + "- " + col + "\n"

    return text


def show_conditions():
    return str(new_df["Condition"].value_counts())


def show_top_sellers():
    return str(new_df["Seller"].value_counts().head(10))



# visuals
def plot_top_expensive():
    top_products = new_df[new_df["Clean Price"] > 0]
    top_products = top_products.sort_values(by="Clean Price", ascending=False).head(10)

    labels = []

    for i in range(len(top_products)):
        labels.append("P" + str(i + 1))

    plt.figure(figsize=(10, 5))
    plt.bar(labels, top_products["Clean Price"])
    plt.title("Top 10 Most Expensive Products")
    plt.xlabel("Products")
    plt.ylabel("Price")
    plt.figtext(0.5, 0.02, "Insight: Shows the price gap and identifies luxury monopolies.", ha="center", fontsize=10, color="red")
    plt.tight_layout()
    plt.subplots_adjust(bottom=0.15)
    plt.show()


def plot_condition_count():
    condition_count = new_df["Condition"].astype(str).value_counts().head(10)

    plt.figure(figsize=(10, 5))
    plt.bar(condition_count.index, condition_count.values)
    plt.title("Product Condition Count")
    plt.xlabel("Condition")
    plt.ylabel("Number of Products")
    plt.xticks(rotation=45)
    plt.figtext(0.5, 0.02, "Insight: Reveals market nature (B2C with New vs C2C with Used).", ha="center", fontsize=10, color="red")
    plt.tight_layout()
    plt.subplots_adjust(bottom=0.20)
    plt.show()


def plot_top_sellers():
    seller_count = new_df["Seller"].astype(str).value_counts().head(10)

    plt.figure(figsize=(10, 5))
    plt.bar(seller_count.index, seller_count.values)
    plt.title("Top 10 Sellers")
    plt.xlabel("Seller")
    plt.ylabel("Number of Products")
    plt.xticks(rotation=60)
    plt.figtext(0.5, 0.02, "Insight: Highlights market whales and competition levels.", ha="center", fontsize=10, color="red")
    plt.tight_layout()
    plt.subplots_adjust(bottom=0.25)
    plt.show()


def plot_shipping():
    shipping_count = new_df["Shipping"].astype(str).value_counts().head(10)

    labels = []

    for i in range(len(shipping_count)):
        labels.append("S" + str(i + 1))

    plt.figure(figsize=(10, 5))
    plt.bar(labels, shipping_count.values)
    plt.title("Top Shipping Types")
    plt.xlabel("Shipping Type")
    plt.ylabel("Count")
    plt.figtext(0.5, 0.02, "Insight: Shows customer and seller shipping preferences.", ha="center", fontsize=10, color="red")
    plt.tight_layout()
    plt.subplots_adjust(bottom=0.15)
    plt.show()


def plot_price_reviews():
    plot_df = new_df[new_df["Clean Price"] > 0]

    plt.figure(figsize=(8, 5))
    plt.scatter(plot_df["Clean Reviews"], plot_df["Clean Price"])
    plt.title("Price vs Reviews")
    plt.xlabel("Reviews")
    plt.ylabel("Price")
    plt.figtext(0.5, 0.02, "Insight: Identifies premium winners and if higher prices reduce sales.", ha="center", fontsize=10, color="red")
    plt.tight_layout()
    plt.subplots_adjust(bottom=0.15)
    plt.show()


def plot_heatmap():
    heatmap_df = new_df[[
        "Clean Price",
        "Clean Reviews",
        "Clean Seller Feedback"
    ]]

    correlation = heatmap_df.corr()
    correlation = correlation.fillna(0)

    plt.figure(figsize=(7, 5))
    plt.imshow(correlation)

    plt.title("Heatmap")
    plt.xticks(range(len(correlation.columns)), correlation.columns, rotation=45)
    plt.yticks(range(len(correlation.columns)), correlation.columns)

    for i in range(len(correlation.columns)):
        for j in range(len(correlation.columns)):
            value = round(correlation.iloc[i, j], 2)
            plt.text(j, i, value, ha="center", va="center")

    plt.colorbar()
    plt.figtext(0.5, 0.02, "Insight: Shows correlation (e.g., if trusted sellers charge more).", ha="center", fontsize=10, color="red")
    plt.tight_layout()
    plt.subplots_adjust(bottom=0.25)
    plt.show()



def plot_3d():
    plot_df = new_df[new_df["Clean Price"] > 0].head(50)

    x = []

    for i in range(len(plot_df)):
        x.append(i + 1)

    y = plot_df["Clean Price"]
    z = plot_df["Clean Reviews"]

    fig = plt.figure(figsize=(10, 7))
    ax = fig.add_subplot(111, projection="3d")

    ax.scatter(x, y, z)

    ax.set_title("3D Plot: Product Number vs Price vs Reviews")
    plt.figtext(0.5, 0.02, "Big bubbles lower on y axis mean coupler affordable products.", ha="center", fontsize=10, color="red")
    ax.set_xlabel("Product Number")
    ax.set_ylabel("Price")
    ax.set_zlabel("Reviews")

    plt.show()


def plot_network_graph():
    graph = nx.Graph()

    main_node = "eBay Search"
    graph.add_node(main_node)

    top_products = new_df.head(10)

    for index, row in top_products.iterrows():
        product_name = "Product " + str(index + 1)
        seller_name = str(row["Seller"])

        graph.add_node(product_name)
        graph.add_node(seller_name)

        graph.add_edge(main_node, product_name)
        graph.add_edge(product_name, seller_name)

    plt.figure(figsize=(12, 8))
    nx.draw(graph, with_labels=True, node_size=1500, font_size=8)
    plt.title("Network Graph: Search -> Products -> Sellers")
    plt.figtext(0.5, 0.02, "Insight: Shows if top results are dominated by few sellers.", ha="center", fontsize=10, color="red")
    plt.tight_layout()
    plt.subplots_adjust(bottom=0.10)
    plt.show()


def save_new_dataframe():
    new_df.to_csv("cleaneddata.csv", index=False)

    return "Saved cleaneddata.csv "


if __name__ == "__main__":
    print("Run main.py to open the GUI.")