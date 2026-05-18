# FoodHub Operations & Demand Analytics Pipeline

## 📌 Context
The number of restaurants in New York continues to grow rapidly. With hectic schedules, many students and busy professionals rely heavily on mobile food delivery aggregator platforms.

**FoodHub** connects customers to multiple restaurants through a unified mobile application. When an order is placed:
1. The restaurant confirms the order.
2. The FoodHub system assigns a delivery courier to pick it up.
3. The courier uses an in-app map to navigate to the restaurant, confirms pickup, and completes the drop-off at the customer's location.
4. Customers have the option to rate their delivery experience.

FoodHub generates revenue primarily by charging a fixed margin on each delivery order.

## 🎯 Business Objective
FoodHub has retained a vast repository of historical order data. To improve customer experience and operational efficiency, this project analyzes demand patterns across restaurants, courier delivery networks, and cuisine types.

As the Data Scientist on this initiative, the goal is to build an end-to-end analytical pipeline to:
* **Identify bottlenecks** in restaurant preparation times vs. courier transit times.
* **Optimize supply allocation** by mapping weekday vs. weekend demand spikes.
* **Surface churn risks** by correlating performance latency with low customer ratings.
* **Provide data-driven operational recommendations** (e.g., peak-hour batching, courier routing adjustments) to maximize corporate revenue and customer satisfaction.

---

## 📊 Data Architecture & Dictionary
The dataset captures individual, granular transactions placed through the FoodHub app. Punctuation anomalies (such as embedded apostrophes in restaurant names like `"Jack's Wife Freda"` or `"'wichcraft"`) are programmatically escaped using strict RFC 4180 double-quote encapsulation to ensure clean downstream database migrations.

* `order_id`: Unique identifier for the order.
* `customer_id`: Unique identifier for the customer.
* `restaurant_name`: Name of the restaurant fulfilling the order.
* `cuisine_type`: Cuisine category associated with the order (e.g., Italian, Chinese).
* `cost_of_the_order`: Monetary value of the order ($ USD).
* `day_of_the_week`: Categorical indicator of order timing (`Weekday` vs. `Weekend`).
* `rating`: Customer satisfaction rating on a 1–5 scale.
* `food_preparation_time`: Operational latency (minutes) between restaurant order confirmation and courier pickup.
* `delivery_time`: Transit latency (minutes) between courier pickup and drop-off confirmation.

## 📣Conclusions
Conclusions:
1. The amount of orders was realistic.
2. There were alot of ratings missing that could hurt data analytics. We need to ensure that customers are giving proper
ratings in a prompt manner.
3. Preparation and delivery times were realistic and helpful.
4. Price of food was reasonable but the Asian cuisines seem to be the most expensive.
5. Data shows customer frequency of orders but did not show timestamps that could be useful.
6. Shows difference between weekdays and weekends order count as people have different schedules.
7. There are a diverse amount of cuisines.

Recommendations:
1. FoodHub should offer better promotions to incentivize businesses to improve total delivery time
2. FoodHub should recruit businesses of different cuisine type to encourage more app usage.
3. FoodHub should force customers to provide a rating so that there isn't any incomplete data or if that is too extreme
lower their customer rating if no rating is provided.
4. Track time in seconds as opposed to minutes. Seconds is more precise and could add up over time.
5. Show timestamp of customer orders. This will allow FoodHub to send notifications to the customer stating that they
haven't ordered in a while and provide an opportunity to order again with a discount.
6. Offer cuisine specific promotions and campaigns. Especially around the holidays of that particular culture.
7. Get data on the distance between restaurant and customer location to determine the delivery_time expectations.

---

## 🚀 Setup & Execution

Follow these steps to isolate your dependencies, configure your environment, and execute the analytical pipeline.

### 1. Clone & Navigate to the Project Directory
```sh
git clone <your-repository-url>
cd foodhub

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