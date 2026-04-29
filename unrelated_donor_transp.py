import pandas as pd
import arff


with open('dataset/bone-marrow.arff', 'r') as f:
    dataset = arff.load(f)

# extract attributes for column names
columns = [attr[0] for attr in dataset['attributes']]
df = pd.DataFrame(dataset['data'], columns=columns)

print(df.head(10))

# df.to_excel('bone-marrow.xlsx',index=False)