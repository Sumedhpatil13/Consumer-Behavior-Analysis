import pandas as pd
import psycopg2
from sqlalchemy import create_engine

df = pd.read_csv('customer_shopping_behavior.csv')

# display few rows of the dataset
# print(df.head())

# display dataset information
# print(df.info())

# display statistical summary of the numeric dataset 
# print(df.describe())

# display statistical summary of the total dataset 
# print(df.describe(include='all'))

# print(df.columns)

# Check for missing values in each column
# print(df.isnull().sum())

df['Review Rating'] = df.groupby('Category')['Review Rating'].transform(lambda x: x.fillna(x.mean()))

df.columns = df.columns.str.lower()
df.columns = df.columns.str.replace(' ', '_')
df.columns = df.columns.str.replace('_(usd)', '')

# print(df.isnull().sum())
# print(df.columns)

# Create age groups using quantiles
labels = ['young_adult', 'adult', 'middle_aged', 'senior']
df['age_group'] = pd.qcut(df['age'], q=4, labels=labels)
# print(df[['age','age_group']].head(10))

# create column purchase_frequency_days
frequency_mapping = {
    'Fortnightly': 14,
    'Weekly': 7,
    'Monthly': 30,
    'Quarterly': 90,
    'Bi-Weekly': 14,
    'Annually': 365,
    'Every 3 Months': 90
}

df['purchase_frequency_days'] = df['frequency_of_purchases'].map(frequency_mapping)
# print(df[['frequency_of_purchases', 'purchase_frequency_days']].head(10))


# to check if both column have same values
# print(df[['discount_applied', 'promo_code_used']].head(10))
# print((df['discount_applied'] == df['promo_code_used']).all())

# delete promo_code_used column
df = df.drop('promo_code_used', axis=1)

# print(df.columns)

# connect to postgresql and save the cleaned dataframe to a new table

# Replace with your actual PostgreSQL credentials
db_user = 'postgres'
db_password = 'admin'
db_host = 'localhost'
db_port = 5432
db_name = 'customer_behaviour'

conn = psycopg2.connect(
    dbname=db_name,
    user=db_user,
    password=db_password,
    host=db_host,
    port=db_port
)


engine = create_engine(f'postgresql://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}')

# Save the DataFrame to a new table named 'cleaned_shopping_behavior'
df.to_sql('shopping_behavior', engine, if_exists='replace', index=False)
print("done")
# conn.close()