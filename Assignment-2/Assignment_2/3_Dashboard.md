# Dashboard (MongoDB Atlas Charts)

Name: Kinchit Kharb | Roll No.: 075030

![Food Delivery Dashboard](dashboard/food_delivery_dashboard.png)

The dashboard `Food Delivery Dashboard` has 7 charts, built in Atlas Charts on the same `FoodDelivery` database. Each chart reads one small result collection created in `queries/05_dashboard_collections.js` (or `RestaurantSummary`), so no query is typed inside Charts and every number can be checked in mongosh. Charts 1, 2, 3, 5 and 7 answer Problem 1; charts 4 and 6 answer Problem 2. In the late-rate charts each group has a single document, so the `sum (late_rate_pct)` on the axis equals the group's own rate.

| # | Chart | Type | Source collection | Fields | Problem |
|---|---|---|---|---|---|
| 1 | Late Delivery Rate By Vehicle Type (%) | Column | `LateByVehicle` | X `vehicle_type`, Y `late_rate_pct` | 1 |
| 2 | Delivered orders by delivery time | Column | `DeliveryTimeBands` | X `band`, Y `orders` | 1 |
| 3 | Late Delivery Rate By City (%) | Column | `LateByCity` | X `city`, Y `late_rate_pct` | 1 |
| 4 | Average Revenue by Rating Quartile | Bar | `RatingQuartiles` | Category `rating_band`, value `avg_revenue` | 2 |
| 5 | Share of Delivered Orders By Delivery Time | Donut | `DeliveryTimeBands` | Label `band`, arc `orders` | 1 |
| 6 | Restaurant Rating Vs Revenue | Scatter | `RestaurantSummary` | X `avg_rating`, Y `revenue` | 2 |
| 7 | Late Delivery Rate by City and Vehicle (%) | Heatmap | `LateByCityVehicle` | X `city`, Y `vehicle_type`, colour `late_rate_pct` | 1 |

### What the dashboard shows

**Chart 1, late rate by vehicle type.** Three columns of nearly the same height: bicycle 17.22%, car 16.78%, scooter 16.65% (values from the query, S08). The axis starts at 0, so the chart shows the true size of the gap, which is only 0.57 points. *Inference:* vehicle type does not noticeably change how often deliveries are late.

**Chart 2, delivered orders by delivery time.** Three bands of about 80,000 orders each (10 to under 20 minutes 80,664; 20 to under 30 minutes 80,653; 30 to under 40 minutes 80,785) and a shorter band of 48,940 for 40 to under 50 minutes. Delivery times end at 45 minutes, so the last band is shorter. *Inference:* delivery times are spread almost perfectly evenly, which is unusual for real deliveries and supports the view that the data is synthetic. The 40-minute "late" threshold was chosen from this chart.

**Chart 3, late rate by city.** Six columns that are almost the same height, from San Francisco 17.06% to Chicago 16.63%, with the axis starting at 0 (values from S11 and S12). *Inference:* no city has a late-delivery problem that stands out.

**Chart 4, average revenue by rating quartile.** Average revenue per restaurant is highest in the third quartile (4.20 to 4.24) at about 59,700, then 54,800 (4.16 to 4.20), 42,500 (3.98 to 4.16) and lowest at about 31,000 for the top-rated quartile (4.24 to 4.38). The bars are not in rating order, because Charts sorted them by value. *Inference:* revenue does not rise with rating, and the top-rated quartile has the lowest average revenue.

**Chart 5, share of delivered orders by delivery time.** The same four bands as chart 2, shown as shares: about 27.7% each for the three bands under 40 minutes and 16.8% (48,940 of 291,042) for 40 minutes and over. *Inference:* about one delivery in six is "late" by my 40-minute definition. The share view makes the size of the late slice easy to see.

**Chart 6, restaurant rating versus revenue.** Each dot is one of the 306 restaurants. Most dots sit at low revenue (mostly under about 100,000) across the whole rating range from 3.98 to 4.38, and a small number are much higher (roughly 200,000 to above 550,000, read from the axis). There is no visible upward or downward trend. *Inference:* this agrees with the correlation of -0.05: rating does not predict revenue. The few very large restaurants also mean that averages (as in chart 4) can be pulled up by a handful of restaurants.

**Chart 7, late rate by city and vehicle type.** A grid of 6 cities by 3 vehicle types (18 cells), coloured by late rate. The colour legend runs only from about 16.5% to 18%, so the cells differ by at most about 1.5 points. The bicycle row tends to be darker (higher) and the scooter row lighter, in line with chart 1. *Inference:* even when city and vehicle are combined, no cell stands out. Each cell holds a few thousand orders, and differences of this size are the kind that random variation can produce (rough judgement, no formal test).

### Dashboard limitations

- The heatmap's colour scale starts near 16.5, not 0, so the colour contrast makes a small spread look large. Read the legend, not just the colours.
- Charts 5 and 2 show the same data in two forms; chart 4 and chart 6 also use the same restaurants. The dashboard does not add new data beyond `2_Problems_Analysis.md`.
- Scatter values above 200,000 are read from the axis, not from a query. `queries/05_dashboard_collections.js` has an optional query to list the five largest restaurants by revenue.
- All charts use delivered orders only and the 40-minute threshold, with the same limits as Problem 1 and Problem 2.

### How to build it in Atlas Charts

1. Run `queries/05_dashboard_collections.js` in mongosh so the result collections exist.
2. In Atlas, open **Charts**, create a dashboard named `Food Delivery Dashboard`, and press **Add Chart**.
3. For each row of the table above: choose the listed collection as the data source, choose the chart type, drag the listed fields onto the axes (X, Y or colour), and set the chart title. Leave the query bar empty.
4. In the two late-rate column charts, keep the Y axis starting at 0.

