# %%
# Importing libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import matplotlib
matplotlib.use('Agg')
import os
os.makedirs("outputs", exist_ok=True)

# To parse some columns from string to code
import ast

# Remove warnings
import warnings
warnings.filterwarnings('ignore')

# %%
# To display all rows & columns of the answers
pd.set_option('display.max_rows', None)
pd.set_option('display.max_columns', None)

# %%
# Reading Data
df = pd.read_csv('users.csv')

# %% [markdown]
# # Data Exploration

# %%
# Shape of the DataFrame (rows, columns)
df.shape

# %%
df.sample(3)

# %% [markdown]
# Some columns with values in dictionaries, need to be handled (later)\
# [hair, address, bank, company, crypto]

# %%
df.info()

# %%
# Summary statistics for numeric columns
df.describe()

# %%
df.describe(include='O')

# %%
# List of all column names
df.columns

# %%
# Data types of each column 
df.dtypes

# %%
# Number of duplicate rows 
df.duplicated().sum()
# No duplicated records

# %%
# Number of missing values per column
df.isnull().sum()
# Only the column maidenName has null values and must be handled

# %%
# Value counts for important categorical columns
# df.value_counts()
# I investigated the same thing with df.nunique()
# For df.value_counts(), it checks for the existence of any 
# repeated records which have been checked before.

# %% [markdown]
# # Data Cleaning

# %%
df.nunique()

# %% [markdown]
# This count of unique values per column gives 2 insights:
# - The data is real and no duplicated records or repeated data. Many columns has unique values the same as the total records count.
# - For the crypto column, all records have the same value, so this column will be dropped.

# %%
df.drop(columns='crypto', inplace=True)
df.shape

# %%
df.isnull().mean()*100

# %% [markdown]
# Handle missing values (fill with mean/median or drop if few)\
# Only missing values with the maidenName column. We will drop it as can't be computed and contains many nulls (71%)

# %%
df.drop(columns='maidenName', inplace=True)
df.shape

# %%
# If any important column is missing (e.g. country), extract it from nested columns
# Columns with dictionaries were: hair, address, bank, company
df[['hair', 'address', 'bank', 'company']].sample(5)

# %%
def extract_dictionaries(dic, parent_key=''):
    # A function to extract the dictionary items of each nested column
    # The nested dictionaries maybe not known and their values sometimes be nested dictionaries too. 
    # This function extract each nested dictionary to separate values
    items = {}
    for key,val in dic.items():
        if parent_key:
            new_key = f'{parent_key}_{key}'
        else:
            new_key = key
        
        if isinstance(val, dict):
            items.update(extract_dictionaries(val, new_key))
        else:
            items[new_key]=val
        
    return items

# %%
nested_cols = ['hair', 'address', 'bank', 'company']

for col in nested_cols:
    # values appear as a dictionary but they exist as string, first covert them
    df[col] = df[col].apply(lambda x: ast.literal_eval(x) if isinstance(x, str) else x)
    flattened = df[col].apply(extract_dictionaries)
    df_new = pd.DataFrame(flattened.tolist()).add_prefix(col+'_')
    df = pd.concat([df, df_new], axis=1)

# %%
df.sample(3)

# %%
df.drop(columns=nested_cols, inplace=True)

# %%
df.shape

# %% [markdown]
# Redo the analysis on all the dataframe after adding these columns

# %%
df.info()

# %%
df.describe()

# %%
df.describe(include='O')

# %%
df.columns

# %%
df.duplicated().sum()
# No duplicated records

# %%
# Number of missing values per column
df.isnull().sum()
# Only the column maidenName has null values and must be handled

# %%
df.nunique()

# %%
# Found 2 columns of uniques values along all the records. Will drop these columns as not useful
df.drop(columns=['address_country','company_address_country'], inplace=True)

# %%
df.shape

# %% [markdown]
# # Data Analysis

# %%
df.columns

# %%
# What is the average age of users?
AvgAge = df['age'].mean()
print(f'The average age of the users is {AvgAge:.0f}')

# %%
# Average age by gender?
AvgAgeByGender = df.groupby('gender')['age'].mean().round().astype(int)
AvgAgeByGender = AvgAgeByGender.reset_index()
AvgAgeByGender

# %%
plt.figure(figsize=(6,5))
sns.barplot(data=AvgAgeByGender, x='gender', y='age')
plt.title('Average Age Per Gender')
plt.xlabel('Gender')
plt.ylabel('Age')
# plt.show()
plt.savefig("outputs/plot1.png")
plt.close()

# %%
# Number of users per gender?
CntPerGender = df.groupby('gender')['id'].size()
CntPerGender = CntPerGender.reset_index(name='count')
CntPerGender

# %%
sns.barplot(data= CntPerGender, x='gender', y='count')
# plt.show()
plt.savefig("outputs/plot2.png")
plt.close()

# %%
plt.pie(CntPerGender['count'], labels=CntPerGender['gender'], autopct= '%1.1f%%', startangle=90)
plt.title('Distribution of Users Per Gender')
# plt.show()
plt.savefig("outputs/plot3.png")
plt.close()

# %%
# Top 10 cities with the most users
CntPerCity = df.groupby('address_city')['id'].size()
CntPerCity = CntPerCity.reset_index(name='count')
CntPerCity.sort_values('count',ascending=False , inplace=True)
CntPerCity = CntPerCity[:10]
CntPerCity

# %%
plt.figure(figsize=(8,6))
sns.barplot(data = CntPerCity, x= 'address_city', y='count')
plt.title('Top 10 cities with the most users')
plt.xlabel('City')
plt.ylabel('Count of Users')
plt.xticks(rotation=45)
# plt.show()
plt.savefig("outputs/plot4.png")
plt.close()

# %%
# Average height and weight overall
AvgValues = df [['height', 'weight']].mean()
AvgValuesPerGender = df.groupby('gender')[['height', 'weight']].mean()

# Visualize them in 2 subplots
fig, (ax1,ax2) = plt.subplots(2,1,figsize=(6,10))
# First plot, for average values in general
sns.barplot(x=AvgValues.index, y=AvgValues.values, ax=ax1)
ax1.set_title('Overall Average Height & Weight')
ax1.set_xlabel('Feature')
ax1.set_ylabel('Average Value')

# Second plot, for average values but per gender
AvgValuesPerGender.plot(kind='bar', ax=ax2)
ax2.set_title('Average Height & Weight Per Gender')
ax2.set_xlabel('Feature')
ax2.set_ylabel('Average Value')
ax2.tick_params(axis='x', rotation=0)

plt.tight_layout()
# plt.show()
plt.savefig("outputs/plot5.png")
plt.close()

# %%
# Is there any obvious relationship between age and height/weight?
fig, (ax1,ax2)=plt.subplots(1,2,figsize=(10,5))
sns.scatterplot(data=df, x='age', y='height', ax=ax1)
sns.scatterplot(data=df, x='age', y='weight', ax=ax2)
plt.title('Relationship between Age and Height/Width')
# plt.show()
plt.savefig("outputs/plot6.png")
plt.close()

# %%
fig, (ax1,ax2)=plt.subplots(1,2,figsize=(10,5))
sns.scatterplot(data=df, x='age', y='height', hue='gender', ax=ax1)
sns.scatterplot(data=df, x='age', y='weight', hue='gender', ax=ax2)
plt.title('Relationship between Age and Height/Width considering the Gender')
# plt.show()
plt.savefig("outputs/plot7.png")
plt.close()

# %%
fig, (ax1,ax2)=plt.subplots(1,2,figsize=(10,5))
sns.lineplot(data=df, x='age', y='height', ax=ax1)
sns.lineplot(data=df, x='age', y='weight', ax=ax2)
# plt.show()
plt.savefig("outputs/plot8.png")
plt.close()

# %%
fig, (ax1,ax2,ax3) = plt.subplots(1,3,figsize=(10,4))

sns.boxplot(df['age'], ax=ax1)
ax1.set_title('Age Distribution')
sns.boxplot(df['height'], ax=ax2)
ax2.set_title('Height Distribution')
sns.boxplot(df['weight'], ax=ax3)
ax3.set_title('Weight Distribution')

plt.tight_layout()
# plt.show()
plt.savefig("outputs/plot9.png")
plt.close()

# %%
sns.heatmap(df[['age', 'height','weight']].corr(), annot=True, cmap='coolwarm')
plt.title('Correlation between Age & Height & Weight')
# plt.show()
plt.savefig("outputs/plot10.png")
plt.close()

# %% [markdown]
# This heatmap indicates no relationship between the age and height / width.

# %%



