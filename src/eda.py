# eda.py
import pandas as pd

# Import libraries for data visualization
import matplotlib.pyplot as plt
import seaborn as sns
from pandas import Series


def desc_data(df:pd.DataFrame):
    print("\n# --- Description of Source Data --- #\n")
    print("\nFirst 5 Rows")
    print(df.head())

    print("\n[Question 1: How many rows and columns are present in the data?]")
    print(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")
    
    print("\n[Question 2: What are the datatypes of the different columns?]")
    print(df.info())

    print("\n--- Summary Statistics (Key Metrics) ---")
    avg_cost = df['cost_of_the_order'].mean()
    avg_prep = df['food_preparation_time'].mean()
    print(f"Average Order Cost: ${round(avg_cost, 2)}")
    print(f"Average Prep Time: {round(avg_prep, 1)} minutes")

    print("\n[Question 3: Are there any missing values in the data?]")
    missing_values = df.isnull().sum().sum()
    print(f"Total null values found: {missing_values}")
    
    if 'rating' in df.columns:
        not_given_count = (df['rating'] == 'Not given').sum()
        print(f"Records with 'Not given' rating: {not_given_count}")


def show_barplot(df: pd.DataFrame, title:str, x_var: str, y_var:str, xlabel:str, ylabel:str):
    plt.figure(num=f"{title}", figsize=(10, 5))
    sns.barplot(x=x_var, y=y_var, data=df) # Map x to customer ID and y to count
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel) # Update y-axis label
    plt.xticks(rotation=45)
    plt.show()


def show_boxplot(df: pd.DataFrame, title:str, x_var: str, y_var:str, xlabel:str, ylabel:str):
    plt.figure(num=f"Boxplot: {title}", figsize=(10, 5))
    sns.boxplot(x=x_var, y=y_var, data=df)
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.xticks(rotation=45)
    plt.show()


def show_countplot(df: pd.DataFrame, title:str, x_var: str, xlabel:str, ylabel:str):
    plt.figure(num=f"Countplot: {title}", figsize=(20, 10))
    ax = sns.countplot(x=x_var, data=df)
    plt.title(title, fontsize=15)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)

    #plt.xticks(rotation=45)
    x_ticks = ax.get_xticks()
    if len(x_ticks) > 20:
        ax.set_xticks(x_ticks[::5])

    plt.show()


def show_histplot(df: Series, title:str, xlabel:str, ylabel:str):
    # Note: Generally better to pass the column name to sns.histplot
    plt.figure(num=f"Histogram: {title}", figsize=(12, 6))
    sns.histplot(df, bins=20, kde=True)
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.xticks(rotation=45)
    plt.show()


def show_scatterplot(df: pd.DataFrame, title:str, x_var:str, y_var: str,  xlabel:str, ylabel:str):
    plt.figure(num=f"Scatterplot: {title}", figsize=(10, 5))
    sns.scatterplot(x=x_var, y=y_var, data=df)
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.show()


def show_mini_boxplot(df: pd.DataFrame, title:str, x_var: str, y_var: str):
    plt.figure(num=f"{title}", figsize=(15,7))
    sns.boxplot(x=x_var, y=y_var, data=df, palette='PuBu', hue=x_var)
    plt.title(title)
    plt.xticks(rotation = 60)
    plt.show()


def plot_heatmap(df: pd.DataFrame):
    col_list = ['cost_of_the_order', 'food_preparation_time', 'delivery_time']
    
    # Create a mapping for cleaner labels
    rename_map = {col: col.replace('_', ' ').title() for col in col_list}
    corr_data = df[col_list].rename(columns=rename_map).corr()
    
    plt.figure(num="Correlation Heatmap", figsize=(15, 7))
    sns.heatmap(corr_data, annot=True, vmin=-1, vmax=1, fmt=".2f", cmap="Spectral")
    plt.title("Correlation Heatmap of Numerical Features")
    plt.show()


def show_pairplot(df: pd.DataFrame, columns_to_plot: list, hue_var: str):
    # Create a clean mapping dictionary for the columns
    rename_dict = {col: col.replace('_', ' ').title() for col in columns_to_plot}

    # Capitalize the hue column string for the visual legend title
    hue_var_title = hue_var.replace('_', ' ').title()
    rename_dict[hue_var] = hue_var_title

    # Slice the numeric columns out AND explicitly include the hue column
    columns_with_hue = columns_to_plot + [hue_var]
    temp_df = df[columns_with_hue].copy()

    # Rename ALL columns inside our temporary dataframe to Title Case
    temp_df = temp_df.rename(columns=rename_dict)

    # Now that renaming is done, pop the original raw key ('day_of_the_week')
    rename_dict.pop(hue_var, None)
    # ---------------------------------------------

    # Generate the plot safely
    sns.pairplot(
        temp_df,
        vars=list(rename_dict.values()), # Now it ONLY contains the clean numeric column strings!
        hue=hue_var_title,              # Still uses the clean text category for coloring
        diag_kind='kde',
        corner=True,
        palette='muted',
        markers=['o', 's'],
        plot_kws={
            'alpha': 0.6,
            's': 35,
            'edgecolor': 'none'
        }
    )

    plt.suptitle('Pairwise Operational Metrics by Temporal Demand', y=1.02, fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.show()
