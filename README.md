# FoodHub Data Analysis

## Context
The number of restaurants in New York continues to grow, and many students and busy professionals rely on food delivery services because of hectic schedules. FoodHub is a delivery aggregator that connects customers to multiple restaurants through a single mobile app. When a customer places an order, the restaurant confirms it and the FoodHub system assigns a delivery person to pick up the order. The delivery person uses an in-app map to reach the restaurant, confirms pickup in the app once the order is handed over, then delivers the package to the customer and confirms drop-off. Customers may rate their orders in the app. FoodHub generates revenue by charging a fixed margin on each delivery order.

### Objective
FoodHub has retained historical order data in its portal and wants to analyze demand patterns across restaurants to improve customer experience and operational efficiency. As a Data Scientist on the team, your task is to analyze the supplied dataset and answer the business questions provided by the Data Science team. The analysis should identify demand trends, performance bottlenecks, and areas for operational improvement that will support better restaurant selection, delivery management, and customer satisfaction.

### Data Description
The dataset captures individual food orders placed through the FoodHub app. Each record corresponds to a single order and includes identifiers, order metadata, and timing metrics that measure restaurant and delivery performance.

### Data Dictionary
- order_id: Unique identifier for the order (string or numeric).
- customer_id: Identifier for the customer who placed the order.
- restaurant_name: Name of the restaurant fulfilling the order.
- cuisine_type: Cuisine category associated with the order (e.g., Italian, Chinese).
- cost_of_the_order: Monetary value of the order (currency).
- day_of_the_week: Indicates whether the order was placed on a weekday (Monday–Friday) or weekend (Saturday–Sunday).
- rating: Customer rating for the order on a 1–5 scale.
- food_preparation_time: Time in minutes between the restaurant's order confirmation and the delivery person's pickup confirmation. This measures how long the restaurant took to prepare the order.
- delivery_time: Time in minutes between the delivery person's pickup confirmation and the drop-off confirmation at the customer’s location. This measures the delivery duration.

### Analysis Goals (Suggested)
- Assess demand distribution across restaurants and cuisine types (volume, revenue).
- Compare weekday vs. weekend behavior: order volume, average order value, and ratings.
- Identify restaurants with consistently high or low preparation times and delivery times.
- Correlate preparation and delivery times with customer ratings to surface performance issues.
- Propose operational recommendations (e.g., staffing, batching, peak-hour routing) to improve turnaround and satisfaction.

### Notes for Reproducible Analysis
- Treat order_id and customer_id as unique identifiers; avoid aggregation that loses granularity unless intentionally summarizing.
- Convert time measurements to numeric minutes and validate outliers (e.g., negative or extremely large values).
- When computing averages, report both mean and median to account for skew.
- Use grouped aggregations (by restaurant, cuisine_type, day_of_the_week) and visualizations to communicate findings clearly.


## Setup and Usage

Follow these steps to set up your local environment and run the analysis pipeline.

### 1. Navigate to the Project Directory
```sh
cd /Users/jason/Sites/IdeaProjects/ai-machine-learning/foodhub/
```

### 2. Create a Virtual Environment
It is recommended to use a virtual environment to keep dependencies isolated.
```sh
python3 -m venv venv
```

### 3. Activate the Environment
```sh
source venv/bin/activate
```

### 4. Configure your IDE
To resolve "unresolved reference" warnings for built-ins like `print`:
- **PyCharm**: Go to `Settings > Project > Python Interpreter` and select the `python` executable inside your `venv` folder.
- **VS Code**: Type `Cmd+Shift+P`, search for `Python: Select Interpreter`, and choose the one in your project `venv`.

### 5. Install Dependencies
Install the required data science libraries:
```sh
pip install -r requirements.txt
pip freeze > requirements.txt
```

### 6. Run the Pipeline
Execute the main script to process the data and generate visualizations:
```sh
python main.py
```

### 7. Deactivate
When you are finished, you can exit the virtual environment by running `deactivate`.

## Troubleshooting

### "zsh: no such file or directory" error
If you see an error pointing to a missing Python path in `/opt/homebrew/`, your virtual environment link is likely broken due to a Homebrew update. To fix it:
```sh
rm -rf venv
python3 -m venv venv
source venv/bin/activate
```
