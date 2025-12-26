import pandas as pd

data = {
    "Name": ["Alice", "Bob"],
    "Age": [24, 27],
    "City": ["New York", "Los Angeleses"],
}

df = pd.DataFrame(data)

df = df.replace("Alice", "Alice Smith")

df = df.replace("Bob", "Bob Walter")
