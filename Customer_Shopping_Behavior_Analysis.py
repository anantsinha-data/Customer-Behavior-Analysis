#!/usr/bin/env python
# coding: utf-8

# In[5]:


import pandas as pd
df=pd.read_csv('C:/Users/HP/Downloads/customer_shopping_behavior.csv')


# In[6]:


df.head()


# In[7]:


df.info


# In[9]:


df.describe(include='all')


# In[14]:


df.isnull().sum()


# In[13]:


df['Review Rating']=df.groupby('Category')['Review Rating'].transform(lambda x: x.fillna(x.median()))


# In[15]:


df.isnull().sum()


# In[19]:


df.columns = df.columns.str.lower()
df.columns = df.columns.str.replace(' ','_')
df= df.rename(columns={'purchase_amount_(usd)':'purchase_amount'})


# In[20]:


df.columns


# In[21]:


labels = ['Young Adult', 'Adult', 'Middle-aged', 'Senior']
df['age_group'] = pd.qcut(df['age'], q=4, labels = labels)


# In[22]:


df[['age','age_group']].head(10)


# In[23]:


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


# In[24]:


df[['purchase_frequency_days','frequency_of_purchases']].head(10)


# In[25]:


df[['discount_applied','promo_code_used']].head(10)


# In[26]:


(df['discount_applied'] == df['promo_code_used']).all()


# In[27]:


df = df.drop('promo_code_used', axis=1)


# In[28]:


df.columns


# In[29]:


get_ipython().system('pip install psycopg2-binary sqlalchemy')


# In[39]:


from sqlalchemy import create_engine
from urllib.parse import quote_plus

# PostgreSQL credentials
username = "postgres"
password = quote_plus("Anant@12345")   # Use your ACTUAL password
host = "localhost"
port = "5432"
database = "customer_behavior"

# Create engine
engine = create_engine(
    f"postgresql+psycopg2://{username}:{password}@{host}:{port}/{database}"
)

# Load DataFrame into PostgreSQL
table_name = "customer"

df.to_sql(
    name=table_name,
    con=engine,
    if_exists="replace",
    index=False
)

print("Data successfully loaded into PostgreSQL!")


# In[37]:


import psycopg2

try:
    conn = psycopg2.connect(
        host="localhost",
        port="5432",
        database="customer_behavior",
        user="postgres",
        password=""
    )
    print("Connected successfully!")
    conn.close()
except Exception as e:
    print(e)


# In[ ]:




