# main.py

import sys
import pandas as pd

# Import libraries for data visualization
import matplotlib.pyplot as plt
import seaborn as sns

# local libraries
from src.eda import (show_countplot,
                     show_histplot,
                     show_scatterplot,
                     show_boxplot,
                     plot_heatmap,
                     desc_data, show_mini_boxplot, show_barplot, show_pairplot)

from src.config import RELATIVE_COLUMNS
from src.preprocess import load_data
from src.util import compute_rev

"""
Main pipeline to run FoodHub script.
"""
def run_main_pipeline():

    """### Understanding the structure of the data"""

    df = load_data()

    """### **Question 1:** How many rows and columns are present in the data?  """
    """### **Question 2:** What are the datatypes of the different columns in the dataset?"""
    """### **Question 3:** Are there any missing values in the data? If yes, treat them using an appropriate method.  """
    desc_data(df)

    # First, identify how many are "Not given"
    missing_ratings_count = (df['rating'] == 'Not given').sum()
    
    # Convert to numeric (coercing 'Not given' to NaN)
    df['rating'] = pd.to_numeric(df['rating'], errors='coerce')

    print(f"\nMissing values identified: {missing_ratings_count} 'Not given' ratings.")

    # Treat missing values by filling with median
    df['rating'] = df['rating'].fillna(df['rating'].median())

    print("Missing values successfully imputed with median.")

    """### **Question 4:** Check the statistical summary of the data. What is the minimum, average, and maximum time it takes for food to be prepared once an order is placed? [2 marks]"""

    # Get the summary statistics of the numerical data

    # Calculate the 1) min, avg, max time of food preparation per order
    min_time = df['food_preparation_time'].min()
    avg_time = df['food_preparation_time'].mean()
    max_time = df['food_preparation_time'].max()

    print(f'The minimum time of food_preperation per order is {min_time} minutes.')
    print(f'The average time of food_preperation per order is {round(avg_time, 1)} minutes.')
    print(f'The maximum time of food_preperation per order is {max_time} minutes.')

    """### **Question 5:** How many orders are not rated?  """

    # Write the code here
    print(f'There were {missing_ratings_count} orders that had a rating of "Not given" (now imputed).')

    """### Exploratory Data Analysis (EDA)
    
    ### Univariate Analysis
    
    ### **Question 6:** Explore all the variables and provide observations on their distributions. (Generally, 
    histograms, boxplots, countplots, etc. are used for univariate exploration.)
    
    #### Order ID
    """

    # Get the count of orders per restaurant
    order_counts = df.groupby('restaurant_name').size().reset_index(name='order_count')

    # Get the top 10 restaurants based on order count
    top_10_restaurants = order_counts.sort_values(by='order_count', ascending=False).head(10)

    # Extract the names of the top 10 restaurants
    top_10_restaurant_names = top_10_restaurants['restaurant_name'].tolist()

    # Filter the original DataFrame to include only the top 10 restaurants
    df_top_10_restaurants = df[df['restaurant_name'].isin(top_10_restaurant_names)]

    # check unique order ID
    df['order_id'].nunique()

    """#### Customer ID"""

    # check unique customer ID
    df['customer_id'].nunique()  ## Complete the code to find out number of unique Customer ID

    """#### Restaurant name"""

    # check unique Restaurant Name
    df['restaurant_name'].nunique()  ## Complete the code to find out number of unique Restaurant Name

    # --- Plot Charts ---
    show_countplot(
        df_top_10_restaurants,
        'Order count per restaurant',
        'restaurant_name',
        'Restaurant Name',
        'Count'
    )

    """#### Cuisine type"""

    # Check unique cuisine type
    df['cuisine_type'].nunique() ## Complete the code to find out  number of  unique cuisine type

    # Cuisine Type with a countplot.

    show_countplot(
        df,
        'Customer Order count by Cuisine',
        'cuisine_type',
        'Cuisine Type',
        'Count'
    )

    # Create basic info graphs of customer order data
    show_countplot(
        df,
        'Number of orders by cuisine',
        'cuisine_type',
        'Cuisine Type',
        'Count'
    )

    """#### Cost of the order"""
    show_countplot(
        df,
        'Cost of customer orders',
        'cost_of_the_order',
        'Cost',
        'Count'
    )

    show_mini_boxplot(
        df,
        'Order costs by cuisine',
        'cuisine_type',
        'cost_of_the_order'
    )

    """#### Day of the week"""

    # # Check the unique values
    unique_days_of_week = df['day_of_the_week'].nunique() ## Complete the code to check unique values for the 'day_of_the_week' column
    print('Unique days of the week:', unique_days_of_week)

    # Day of the week as a countplot.

    show_countplot(
        df,
        'Order count by day of the week',
        'day_of_the_week',
        'Day of the Week',
        'Count'
    )

    """#### Rating"""

    # Check the unique values
    unique_ratings = df['rating'].nunique() ## Complete the code to check unique values for the 'rating' column
    print(f'Unique ratings: {unique_ratings}')

    # Rating as a histogram.
    show_histplot(
        df['rating'],
        'Distribution of Ratings',
        #'rating',
        'Rating',
        'Frequency'
    )

    """#### Food Preparation time"""

    show_histplot(
        df['food_preparation_time'],
        'Distribution of Food Preparation Time',
        'Food Preparation Time (minutes)',
        'Frequency'
    )

    """#### Delivery time"""

    show_histplot(
        df['delivery_time'],
        'Distribution of Delivery Time',
        'Delivery Time (minutes)',
        'Frequency'
    )

    # Delivery Time
    """### **Question 7:** Which are the top 5 restaurants in terms of the number of orders received?  """

    # Get top 5 restaurants with highest number of orders

    # Top 5 restaurants by orders received
    top_5_restaurants = df['restaurant_name'].value_counts().head(5)
    print('Top 5 restaurants by orders received:')

    for restaurant, count in top_5_restaurants.items():
        print(f'Restaurant: {restaurant} has {count} orders.')


    """### **Question 8:** Which is the most popular cuisine on weekends?"""

    # Get the most popular cuisine by weekend
    most_popular_cuisine_weekend = df[df['day_of_the_week'] == 'Weekend']['cuisine_type'].value_counts().idxmax()
    print(f'The most popular cuisine on weekends is {most_popular_cuisine_weekend}.')


    """### **Question 9:** What percentage of the orders cost more than 20 dollars?
    """

    # Get orders that cost above 20 dollars
    # Write the appropriate column name to get the orders having cost above $20
    # Calculate % of orders that cost more than $20 USD.
    orders_more_than_20 = df[df['cost_of_the_order'] > 20]
    print(f'The percentage of orders that cost more than $20 USD is {round((len(orders_more_than_20) / len(df)) * 100, 2)}%.')
    print('The number of total orders that cost above 20 dollars is:', orders_more_than_20.shape[0])

    # Calculate percentage of such orders in the dataset
    percentage = (orders_more_than_20.shape[0] / df.shape[0]) * 100

    print("Percentage of orders above 20 dollars:", round(percentage, 2), '%')


    """### **Question 10:** What is the mean order delivery time?  """

    # Get the mean delivery time
    # Calculate the mean order delivery time
    mean_delivery_time = df['delivery_time'].mean()

    # Convert mean delivery time to minutes and seconds to be human-readable.
    mins = int(mean_delivery_time)
    secs = int((mean_delivery_time - mins) * 60)

    print(f'The mean order delivery time is {mins} minutes {secs} seconds.')

    """### **Question 11:** The company has decided to give 20% discount vouchers to the top 5 most frequent customers. Find the IDs of these customers and the number of orders they placed. [1 mark]"""

    # Get the counts of  each customer_id
    # Write the appropriate column name to get the top 5 most frequent customers
    # Get top 3 most frequent customer_id by order_count
    top_3_customers = df['customer_id'].value_counts().head(3)

    print('Top 3 most frequent customers:')

    # List Top 3
    for customer_id, count in top_3_customers.items():
        print(f'Customer ID: {customer_id} has {count} orders.')

    """### Multivariate Analysis
    
    ### **Question 12:** Perform a multivariate analysis to explore relationships between the important variables in the dataset. (It is a good idea to explore relations between numerical variables as well as relations between numerical and categorical variables) [10 marks]
    """

    # Relevant columns
    # Correlation scatterplot
    show_scatterplot(
        df,
        'Cost vs Rating',
        'cost_of_the_order',
        'rating',
        'Cost',
        'Rating'
    )

    # Display pair plot
    df_pairplot = df.copy()
    for col in RELATIVE_COLUMNS:
        if col in df_pairplot.columns:
            df_pairplot[col] = pd.to_numeric(df_pairplot[col], errors='coerce')

    show_pairplot(df_pairplot.reset_index(), RELATIVE_COLUMNS, hue_var='day_of_the_week')


    # Food Preparation v delivery time
    show_scatterplot(
        df,
        'Food Preparation Time vs Delivery Time',
        'food_preparation_time',
        'delivery_time',
        '   Food Preparation Time',
        'Delivery Time'
    )

    # Cuisine Type v Day of the week
    show_countplot(
        df,
        'Cuisine Type vs Day of the Week',
        'cuisine_type',
        'Cuisine Type',
        'Count'
    )

    # Customer and the number of orders
    df_data = df['customer_id'].value_counts().head(5).reset_index() # Convert Series to DataFrame
    df_data.columns = ['customer_id', 'number_of_orders'] # Rename columns

    # Use sns.barplot to map customer ID to number of orders
    show_barplot(
        df_data,
        'Number of Customer Orders',
        'customer_id',
        'number_of_orders',
        'Customer ID',
        'Number of Orders'
    )

    # Box Plot - compare distribution of cost across different cuisine_type categories
    show_boxplot(
        df,
        'Cost Distribution by Cuisine Type',
        'cuisine_type',
        'cost_of_the_order',
        'Cuisine Type',
        'Cost'
    )

    """#### Cuisine vs Cost of the order"""

    # Relationship between cost of the order and cuisine type
    show_mini_boxplot(
        df,
        'Cost Distribution by Cuisine Type',
        'cuisine_type',
        'cost_of_the_order'
    )

    """#### Cuisine vs Food Preparation time"""

    # Relationship between food preparation time and cuisine type
    show_mini_boxplot(
        df,
        'Food Preparation Time by Cuisine Type',
        'cuisine_type',
        'food_preparation_time'
    )

    """#### Day of the Week vs Delivery time"""

    # Relationship between day of the week and delivery time
    show_mini_boxplot(
        df,
        'Delivery Time by Day of the Week',
        'day_of_the_week',
        'delivery_time'
    )

    print('\nGathering observations...\n')

    """#### Run the below code and write your observations on the revenue generated by the restaurants."""
    df.groupby(['restaurant_name'])['cost_of_the_order'].sum().sort_values(ascending = False).head(14)

    """#### Rating vs Delivery time"""

    # Relationship between rating and delivery time
    show_mini_boxplot(
        df,
        'Delivery Time by Rating',
        'rating',
        'delivery_time'
    )

    """#### Rating vs Food preparation time"""

    # Relationship between rating and food preparation time

    show_mini_boxplot(
        df,
        'Food Preparation Time by Rating',
        'rating',
        'food_preparation_time'
    )

    """#### Rating vs Cost of the order"""

    # Relationship between rating and cost of the order
    show_mini_boxplot(
        df,
        'Order Costs by Rating',
        'rating',
        'cost_of_the_order'
    )

    """#### Correlation among variables"""

    # Plot the heatmap
    plot_heatmap(df)


    """
    ### **Question 13:** The company wants to provide a promotional offer in the advertisement of the restaurants. 
    The condition to get the offer is that the restaurants must have a rating count of more than 50 and the average
    rating should be greater than 4. Find the restaurants fulfilling the criteria to get the promotional offer. 
    [3 marks]
    """

    # Filter the rated restaurants
    df_rated = df[df['rating'] != 'Not given'].copy()

    # Convert rating column from object to integer
    df_rated['rating'] = df_rated['rating'].astype('int')

    # Create a dataframe that contains the restaurant names with their rating counts
    df_rating_count = df_rated.groupby(['restaurant_name'])['rating'].count().sort_values(ascending = False).reset_index()
    df_rating_count.head()

    # Get the restaurant names that have rating count more than 50
    rest_names = df_rating_count[df_rating_count['rating'] > 50]['restaurant_name']

    # Filter to get the data of restaurants that have rating count more than 50
    df_mean_4 = df_rated[df_rated['restaurant_name'].isin(rest_names)].copy()

    # Group the restaurant names with their ratings and find the mean rating of each restaurant
    df_mean_4_rating = df_mean_4.groupby(['restaurant_name'])['rating'].mean().sort_values(ascending = False).reset_index().dropna() ## Complete the code to find the mean rating

    # filter for average rating greater than 4
    df_avg_rating_greater_than_4 = df_mean_4_rating[df_mean_4_rating['rating'] > 4].sort_values(by='rating', ascending=False).reset_index(drop=True)  ## Complete the code to find restaurants with rating > 4

    print(df_avg_rating_greater_than_4)

    """### **Question 14:** The company charges the restaurant 25% on the orders having cost greater than 20 dollars and 15% on the orders having cost greater than 5 dollars. Find the net revenue generated by the company across all orders."""

    # apply this to all orders
    df['revenue'] = df['cost_of_the_order'].apply(compute_rev)

    print(df.head())

    # get the total revenue and print it
    total_rev = df['revenue'].sum() ## Write the appropriate function to get the total revenue
    print(f'\nThe net revenue is around', round(total_rev, 2), 'dollars')
    print(f'The net revenue generated by the FoodHub company across all orders is ${total_rev:.2f}.')

    """### **Question 15:** The company wants to analyze the total time required to deliver the food. What percentage of orders take more than 60 minutes to get delivered from the time the order is placed? (The food has to be prepared and then delivered.)
    """

    print(df.head())

    # What % of orders take more than an hour to get delivered from the time the order is placed?
    # Calculate the Total Time for Delivery:
    df['total_delivery_time'] = df['food_preparation_time'] + df['delivery_time']

    # Identify Orders Taking More than one hour:
    orders_longer_than_1_hr = df[df['total_delivery_time'] > 60]

    # Calculate the Percentage:
    orders_pct_longer_than_1_hr = (len(orders_longer_than_1_hr) / len(df)) * 100

    print(f'\nThe percentage of orders that take more than an hour to get delivered is {orders_pct_longer_than_1_hr:.2f}%.')

    # --- Question 16
    """### **Question 16:** The company wants to analyze the delivery time of the orders on weekdays and weekends. How does the mean delivery time vary during weekdays and weekends?"""

    # Get the mean delivery time on weekdays and print it
    mean_delivery_time = round(df[df['day_of_the_week'] == 'Weekday']['delivery_time'].mean())
    print(f'The mean delivery time on weekdays is around {mean_delivery_time} minutes.')

    # Write the code below to get the mean delivery time on weekends and print it
    # Get the avg delivery_time when days_of_the_week=Weekday
    average_rating_weekday = df[df['day_of_the_week'] == 'Weekday']['delivery_time'].mean()

    # Get the average delivery_time when days_of_the_week=Weekend
    average_rating_weekend = df[df['day_of_the_week'] == 'Weekend']['delivery_time'].mean()

    # Get the difference
    diff = abs(average_rating_weekend - average_rating_weekday)

    # Display results.
    print(f'The average delivery time when days_of_the_week=Weekday is {average_rating_weekday:.2f} minutes.')
    print(f'The average delivery time when days_of_the_week=Weekend is {average_rating_weekend:.2f} minutes.')
    print(f'The difference between the two is {diff:.2f} minutes.')


if __name__ == '__main__':
    try:
        run_main_pipeline()
    except KeyboardInterrupt:
        print("\nProcess interrupted by user.  Exiting...")
        sys.exit(0)
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}")
        sys.exit(1)

# --- End of Program --- #
