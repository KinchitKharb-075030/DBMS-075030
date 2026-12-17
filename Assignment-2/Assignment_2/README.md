# Assignment 2: Two Business Problems, Analysed With MongoDB Queries

**Name:** Kinchit Kharb
**Roll No.:** 075030
**Dataset:** Food Delivery NoSQL Database (Kaggle) | **Database:** MongoDB Atlas | **Tools:** mongosh in MongoDB Compass, Atlas Charts

## What this project does

It takes a food delivery dataset stored in MongoDB (316,200 orders, 6 collections), checks and documents the data, and uses queries and aggregation pipelines to investigate two business problems:

1. **Courier delivery:** are some vehicle types, cities or couriers delivering late more often than others?
2. **Restaurant quality and sales:** does a restaurant's customer rating go with how much it sells?

The results are also shown in a dashboard of 7 charts built in MongoDB Atlas Charts.

## Folder guide

| Item | What is inside |
|---|---|
| `1_Dataset_Documentation.md` | Dataset source, licence, period, collections, record meaning, relationships, quality checks and cleaning, preparation steps |
| `2_Problems_Analysis.md` | Problem statements, how each query works, results, verification, interpretation and limitations |
| `3_Dashboard.md` | The 7 dashboard charts: type, data source, what each shows, inference, how to build |
| `queries/` | The runnable queries (files 01 to 05) with their own README |
| `outputs/` | 24 screenshots of query outputs, with an index (`outputs/README.md`) |
| `dashboard/` | Screenshot of the finished dashboard |

## Requirement coverage

| Requirement | Where to find it |
|---|---|
| Dataset source | `1_Dataset_Documentation.md`, section 1 |
| Preparation steps | `1_Dataset_Documentation.md`, sections 4 and 5 |
| Two problem statements | `2_Problems_Analysis.md`, Problem 1 and Problem 2 |
| Runnable analysis queries | `queries/` |
| Results | `2_Problems_Analysis.md`, `outputs/`, and `3_Dashboard.md` |
| Inferences | "Interpretation" in each problem, and "What the dashboard shows" |
| Limitations | Each problem, the dashboard, and "Overall limitations" |
| Dashboard | `3_Dashboard.md` and `dashboard/food_delivery_dashboard.png` |

## Results at a glance

| | Finding |
|---|---|
| Data quality | Every check found 0 issues in 316,200 orders and 127,500 reviews, so nothing was removed |
| Problem 1 | 16.82% of 291,042 delivered orders took 40 minutes or more. Late rate differs by only 0.57 points across vehicle types and 0.43 points across cities. Courier extremes are on both sides of the average |
| Problem 1 recommendation | Do not retrain couriers or change the vehicle mix on this evidence; look at system-wide causes instead |
| Problem 2 | Rating and revenue are essentially uncorrelated (r = -0.05) across 306 restaurants; the top-rated quartile has the lowest average revenue |
| Problem 2 recommendation | Do not rank restaurants for promotion by rating alone; use order volume and revenue first. Check how the stored `average_rating` is calculated, because it does not match the reviews |
| Main caution | The data looks synthetic (evenly spread delivery times, stored ratings that do not match reviews), so the results show the method, not real operations |

## Step by step: how the project was done (and how to repeat it)

**Step 1. Get the data.** Download the dataset from the Kaggle link in `1_Dataset_Documentation.md`. Note its licence and whether it is real or synthetic. The raw files are not included in this folder because of their size.

**Step 2. Create the database and import.** In MongoDB Atlas create a cluster and open it in Compass. Create a database `FoodDelivery`. For each of the six files create a collection with the exact name (`Couriers`, `Customers`, `Orders`, `Restaurants`, `Restaurants Menu`, `Reviews`) and import it with **Add Data > Import JSON**.

**Step 3. Inspect the data.** Run `queries/01_import_and_inspect.js`. Expected counts: Orders 316,200, Customers 59,160, Reviews 127,500, Couriers 2,040, Restaurants 306, Restaurants Menu 7,344. Orders cover 2025-01-01 to 2026-03-31. (Outputs S01 to S04.)

**Step 4. Check the data quality.** Run `queries/02_quality_checks.js`. Expected: every check returns 0 or an empty result. Dates are stored as text, so every later query converts them with `$toDate`. (Outputs S04, S05, S07.)

**Step 5. Define the two problems.** For each, write down the stakeholder, decision, population, period, metric and the fields that make it answerable (see `2_Problems_Analysis.md`).

**Step 6. Analyse Problem 1.** Run `queries/03_problem1_courier_delivery.js`. First look at the delivery-time distribution to justify the 40-minute "late" threshold, then group late rate by vehicle type, city and courier. Check that the group totals add up to 291,042 orders and 48,940 late orders. Repeat with `THRESHOLD_MINS = 35` as a sensitivity check. (Outputs S06 to S14.)

**Step 7. Analyse Problem 2.** Run `queries/04_problem2_restaurant_rating_revenue.js`. It builds `RestaurantSummary` (306 restaurants), reconciles it to 291,042 orders and 127,500 reviews, then compares rating quartiles, computes the correlation and compares the stored rating with the one computed from reviews. (Outputs S15 to S24.)

**Step 8. Build the dashboard.** Run `queries/05_dashboard_collections.js` to create the five small result collections. In Atlas Charts create the dashboard and the 7 charts listed in `3_Dashboard.md`. Save a screenshot to `dashboard/`.

**Step 9. Interpret and write up.** For each problem state the finding, what it means for the business, a recommendation the data supports, and the limitations. Keep what was observed separate from what is assumed. Do not claim cause and effect.
