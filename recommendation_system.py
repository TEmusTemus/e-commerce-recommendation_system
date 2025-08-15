import os
import pandas as pd
import numpy as np
import networkx as nx
import matplotlib.pyplot as plt
from sklearn.metrics.pairwise import cosine_similarity

# Simulate user behavior data
num_users = 20 
num_products = 20  
num_interactions = 100

realistic_user_names = [
    "Alice", "Taha", "Temus", "David", "Emma", "Fiona", "George", "Hannah", "Ian", "Jack",
    "Kara", "Awab", "Mona", "Nina", "Oscar", "Paul", "Quincy", "Rachel", "Steve", "Tina"
]

realistic_product_names = [
    "Apple", "Banana", "Table", "Chair", "Laptop", "Phone", "Headphones", "Shoes", "Shirt", "Pants",
    "Watch", "Bag", "Sunglasses", "Camera", "Printer", "Mouse", "Keyboard", "Monitor", "Book", "Notebook"
]

# Ensure the number of realistic_user_names matches num_users
assert len(realistic_user_names) == num_users, "The number of realistic user names must match num_users"

user_ids = np.random.randint(0, num_users, num_interactions)
product_ids = np.random.choice(realistic_product_names, num_interactions)
ratings = np.random.randint(1, 6, num_interactions)

user_behavior = pd.DataFrame({
    'user_id': user_ids,
    'user_name': [realistic_user_names[i] for i in user_ids],
    'product_id': product_ids,
    'rating': ratings
})

print("Initial User Behavior Data:")
print(user_behavior.head())

# Data Preprocessing
def preprocess_data(user_behavior):
    user_behavior['normalized_rating'] = user_behavior.groupby('user_id')['rating'].transform(lambda x: (x - x.mean()) / x.std())
    return user_behavior

user_behavior = preprocess_data(user_behavior)

print("Preprocessed User Behavior Data:")
print(user_behavior.head())

# Create a graph for product relationships
G = nx.Graph()

for i in range(num_products):
    for j in range(i + 1, num_products):
        G.add_edge(realistic_product_names[i], realistic_product_names[j], weight=np.random.rand())

# Graph Construction
def build_graph(user_behavior, product_graph):
    G = nx.Graph()

    for _, row in user_behavior.iterrows():
        user_node = row['user_name']
        product_node = row['product_id']
        rating = row['normalized_rating']

        if not G.has_node(user_node):
            G.add_node(user_node, type='user')
        if not G.has_node(product_node):
            G.add_node(product_node, type='product')

        G.add_edge(user_node, product_node, weight=rating)
    
    for edge in product_graph.edges(data=True):
        product1, product2, weight = edge
        G.add_edge(product1, product2, weight=weight['weight'])
    
    return G

G = build_graph(user_behavior, G)

print("Combined Graph Info:")
print(f"Nodes: {G.number_of_nodes()}")
print(f"Edges: {G.number_of_edges()}")

# Save graph visualization
def save_graph(G, filename="static/graph.png"):
    # Create the directory if it doesn't exist
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    
    plt.figure(figsize=(12, 12))
    pos = nx.spring_layout(G)

    # Ensure the number of realistic_user_names matches num_users
assert len(realistic_user_names) == num_users, "The number of realistic user names must match num_users"

user_ids = np.random.randint(0, num_users, num_interactions)
product_ids = np.random.choice(realistic_product_names, num_interactions)
ratings = np.random.randint(1, 6, num_interactions)

user_behavior = pd.DataFrame({
    'user_id': user_ids,
    'user_name': [realistic_user_names[i] for i in user_ids],
    'product_id': product_ids,
    'rating': ratings
})

print("Initial User Behavior Data:")
print(user_behavior.head())

# Data Preprocessing
def preprocess_data(user_behavior):
    user_behavior['normalized_rating'] = user_behavior.groupby('user_id')['rating'].transform(lambda x: (x - x.mean()) / x.std())
    return user_behavior

user_behavior = preprocess_data(user_behavior)

print("Preprocessed User Behavior Data:")
print(user_behavior.head())

# Create a graph for product relationships
G = nx.Graph()

for i in range(num_products):
    for j in range(i + 1, num_products):
        G.add_edge(realistic_product_names[i], realistic_product_names[j], weight=np.random.rand())

# Graph Construction
def build_graph(user_behavior, product_graph):
    G = nx.Graph()

    for _, row in user_behavior.iterrows():
        user_node = row['user_name']
        product_node = row['product_id']
        rating = row['normalized_rating']

        if not G.has_node(user_node):
            G.add_node(user_node, type='user')
        if not G.has_node(product_node):
            G.add_node(product_node, type='product')

        G.add_edge(user_node, product_node, weight=rating)
    
    for edge in product_graph.edges(data=True):
        product1, product2, weight = edge
        G.add_edge(product1, product2, weight=weight['weight'])
    
    return G

G = build_graph(user_behavior, G)

print("Combined Graph Info:")
print(f"Nodes: {G.number_of_nodes()}")
print(f"Edges: {G.number_of_edges()}")

# Save graph visualization
def save_graph(G, filename="static/graph.png"):
    # Create the directory if it doesn't exist
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    
    plt.figure(figsize=(12, 12))
    pos = nx.spring_layout(G)

# Ensure the number of realistic_user_names matches num_users
assert len(realistic_user_names) == num_users, "The number of realistic user names must match num_users"

user_ids = np.random.randint(0, num_users, num_interactions)
product_ids = np.random.choice(realistic_product_names, num_interactions)
ratings = np.random.randint(1, 6, num_interactions)

user_behavior = pd.DataFrame({
    'user_id': user_ids,
    'user_name': [realistic_user_names[i] for i in user_ids],
    'product_id': product_ids,
    'rating': ratings
})

print("Initial User Behavior Data:")
print(user_behavior.head())

# Data Preprocessing
def preprocess_data(user_behavior):
    user_behavior['normalized_rating'] = user_behavior.groupby('user_id')['rating'].transform(lambda x: (x - x.mean()) / x.std())
    return user_behavior

user_behavior = preprocess_data(user_behavior)

print("Preprocessed User Behavior Data:")
print(user_behavior.head())

# Create a graph for product relationships
G = nx.Graph()

for i in range(num_products):
    for j in range(i + 1, num_products):
        G.add_edge(realistic_product_names[i], realistic_product_names[j], weight=np.random.rand())

# Graph Construction
def build_graph(user_behavior, product_graph):
    G = nx.Graph()

    for _, row in user_behavior.iterrows():
        user_node = row['user_name']
        product_node = row['product_id']
        rating = row['normalized_rating']

        if not G.has_node(user_node):
            G.add_node(user_node, type='user')
        if not G.has_node(product_node):
            G.add_node(product_node, type='product')

        G.add_edge(user_node, product_node, weight=rating)
    
    for edge in product_graph.edges(data=True):
        product1, product2, weight = edge
        G.add_edge(product1, product2, weight=weight['weight'])
    
    return G

G = build_graph(user_behavior, G)

print("Combined Graph Info:")
print(f"Nodes: {G.number_of_nodes()}")
print(f"Edges: {G.number_of_edges()}")

# Ensure all nodes have a 'type' attribute
for node in G.nodes:
    if 'type' not in G.nodes[node]:
        G.nodes[node]['type'] = 'unknown'

# Save graph visualization
def save_graph(G, filename="static/graph.png"):
    # Create the directory if it doesn't exist
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    
    plt.figure(figsize=(12, 12))
    pos = nx.spring_layout(G)

    # Ensure all positions are finite
    pos = {k: v for k, v in pos.items() if np.all(np.isfinite(v))}

    # Handle nodes without positions
    all_nodes = list(G.nodes)
    missing_pos_nodes = [node for node in all_nodes if node not in pos]

    for node in missing_pos_nodes:
        pos[node] = np.random.rand(2)  # Assign random positions for missing nodes

    # Node colors and shapes
    node_colors = ['skyblue' if G.nodes[n]['type'] == 'user' else 'lightgreen' for n in G.nodes if np.all(np.isfinite(pos[n]))]
    node_shapes = {'user': 'o', 'product': 's'}

    # Draw nodes
    for node_type, shape in node_shapes.items():
        nx.draw_networkx_nodes(
            G, pos,
            nodelist=[n for n in G.nodes if G.nodes[n]['type'] == node_type and np.all(np.isfinite(pos[n]))],
            node_color=['skyblue' if node_type == 'user' else 'lightgreen'],
            node_shape=shape,
            node_size=500,
            label=node_type.capitalize()
        )

    # Edge colors
    edges = G.edges(data=True)
    edge_colors = ['red' if edge[2]['weight'] < 0.5 else 'green' for edge in edges if np.all(np.isfinite(pos[edge[0]])) and np.all(np.isfinite(pos[edge[1]]))]
    edge_weights = [edge[2]['weight'] for edge in edges if np.all(np.isfinite(pos[edge[0]])) and np.all(np.isfinite(pos[edge[1]]))]

    # Draw edges
    nx.draw_networkx_edges(G, pos, edge_color=edge_colors, width=edge_weights)

    # Draw labels
    nx.draw_networkx_labels(G, pos, font_size=10)

    # Create a custom legend
    from matplotlib.lines import Line2D
    legend_elements = [Line2D([0], [0], marker='o', color='w', label='User', markersize=10, markerfacecolor='skyblue'),
                       Line2D([0], [0], marker='s', color='w', label='Product', markersize=10, markerfacecolor='lightgreen')]
    plt.legend(handles=legend_elements, loc='upper right', fontsize='x-large')

    plt.axis('off')
    plt.savefig(filename)
    plt.close()

save_graph(G)

# Hybrid Recommendation System
def hybrid_recommendation(user_name, user_behavior, G, k=5):
    print(f"\nGenerating recommendations for user: {user_name}")
    
    user_products = user_behavior[user_behavior['user_name'] == user_name]['product_id'].tolist()
    print(f"Products bought by user {user_name}: {user_products}")
    
    recommendations = {}

    # Collaborative Filtering
    user_behavior_filtered = user_behavior[user_behavior['user_name'] == user_name]
    print("Filtered User Behavior Data:")
    print(user_behavior_filtered.head())
    
    if user_behavior_filtered.empty:
        print("No data for this user.")
        return []

    # Create user_vector and reindex to match all products
    user_vector = user_behavior_filtered.pivot_table(index='product_id', values='normalized_rating', aggfunc='mean')
    user_vector = user_vector.reindex(realistic_product_names, fill_value=0).T  # Reindex to include all products
    print("User Vector:")
    print(user_vector.head())

    # Create product_matrix
    product_matrix = user_behavior.pivot_table(index='product_id', columns='user_name', values='normalized_rating', aggfunc='mean').fillna(0)
    print("Product Matrix:")
    print(product_matrix.head())
    
    # Reindex user_vector to match product_matrix columns
    user_vector = user_vector.reindex(columns=product_matrix.columns, fill_value=0)
    
    similarities = cosine_similarity(user_vector, product_matrix)[0]
    similar_products = [(product, similarity) for product, similarity in zip(product_matrix.index, similarities) if product not in user_products]
    
    for product, similarity in similar_products:
        if product in recommendations:
            recommendations[product] += similarity
        else:
            recommendations[product] = similarity

    # Content-Based Filtering
    for product in user_products:
        if product in G:
            neighbors = G[product]
            for neighbor, attributes in neighbors.items():
                if neighbor not in user_products and G.nodes[neighbor]['type'] == 'product':
                    if neighbor in recommendations:
                        recommendations[neighbor] += attributes['weight']
                    else:
                        recommendations[neighbor] = attributes['weight']
    
    recommendations = sorted(recommendations.items(), key=lambda x: x[1], reverse=True)[:k]
    return recommendations

# Evaluation Metrics
def evaluate_recommendations(user_name, user_behavior, recommendations, k=5):
    actual_products = user_behavior[user_behavior['user_name'] == user_name]['product_id'].tolist()
    recommended_products = [product for product, _ in recommendations]

    precision = len(set(actual_products) & set(recommended_products)) / k
    recall = len(set(actual_products) & set(recommended_products)) / len(actual_products)
    f1 = 2 * (precision * recall) / (precision + recall) if (precision + recall) > 0 else 0

    return precision, recall, f1

# Example usage
user_name = realistic_user_names[0]
recommendations = hybrid_recommendation(user_name, user_behavior, G)
precision, recall, f1 = evaluate_recommendations(user_name, user_behavior, recommendations)
print(f"Hybrid Recommendations for user {user_name}: {recommendations}")
print(f"Evaluation - Precision: {precision}, Recall: {recall}, F1 Score: {f1}")
