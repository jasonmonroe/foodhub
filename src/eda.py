# eda.py

import matplotlib.pyplot as plt
import pandas as pd

import matplotlib.pyplot as plt
import seaborn as sns

def desc_data(df:pd.DataFrame):

    print("\n--- First 5 Rows Markdown Version ---")
    print(df.head().to_markdown(index=False))

    # Returns the first 5 rows
    df.head()

    """### **Question 1:** How many rows and columns are present in the data?  """

    # Check the shape of the dataset
    df.shape ## Fill in the blank

    """### **Question 2:** What are the datatypes of the different columns in the dataset?"""

    df.info()

    # Write your code here to view the first 5 rows
    df.head()

    df.dtypes

    """### **Question 3:** Are there any missing values in the data? If yes, treat them using an appropriate method.  """

    # Checking for missing values in the data
    # Write your code here
    print('There are missing ratings from the data as customers do not always give a rating.  We will treat the missing data by selecting columns that\'s assign "Not given" and assigning "NaN" to it.  Then re-calculate the ratings.')


def show_countplot(df: pd.DataFrame, x_var: str,  title:str, xlabel:str, ylabel:str):
    # Plot using countplot
    plt.figure(figsize=(20, 10))
    sns.countplot(x=x_var, data=df)
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.xticks(rotation=45)
    plt.show()



def show_plotchart(title:string, xlabel:string, ylabel:string):
    pass




def show_histplot(df: pd.DataFrame, title:string, xlabel:string, ylabel:string):
    # Histogram for the cost of order
    # Rating as a histogram.
    plt.figure(figsize=(12, 6))
    sns.histplot(df, bins=20, kde=True)
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.xticks(rotation=45)
    plt.show()


def show_scatterplot(df: pd.DataFrame, title:str, x_var:str, y_var: str,  xlabel:string, ylabel:string):
    plt.figure(figsize=(10, 5))
    sns.scatterplot(x=x_var, y=y_var, data=df)
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.show()


def show_boxplot(df: pd.DataFrame, title:string, x_var: str, y_var: str, xlabel:string, ylabel:string):
    plt.figure(figsize=(10, 5))
    sns.boxplot(x=x_var, y=y_var, data=df)
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.xticks(rotation=45)
    plt.show()

def plot_heatmap(df: pd.DataFrame):
    col_list = ['cost_of_the_order', 'food_preparation_time', 'delivery_time']
    new_col_list = []
    corr_df = df.copy()

    for col in col_list:
        new_col_name = col.capitalize().replace('_', ' ')
        new_col_list.append(new_col_name)
        corr_df[new_col_name] = corr_df[col]

    plt.figure(figsize=(15, 7))
    sns.heatmap(corr_df[new_col_list].corr(), annot=True, vmin=-1, vmax=1, fmt=".2f", cmap="Spectral")
    plt.show()


def show_min_boxplot():
    pass