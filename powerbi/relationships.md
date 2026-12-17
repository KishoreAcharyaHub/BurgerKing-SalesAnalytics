# Power BI Semantic Model – Relationships and Data Modelling

## 1. Overview

The Burger King Sales Analytics project uses a dimensional data modelling approach based on a Star Schema.

The semantic model is developed in Power BI to support sales analysis across stores, products, regions, sales channels and time periods.

The model provides centralized business metrics and consistent reporting for business users.

## 2. Data Model Tables

The semantic model consists of the following tables:

| Table Name | Table Type | Description |
|---|---|---|
| fact_sales | Fact | Contains individual sales transaction records |
| dim_store | Dimension | Contains store information, including store names and regions |
| dim_product | Dimension | Contains product information and categories |
| dim_channel | Dimension | Contains sales channel information |
| dim_date | Dimension | Contains daily calendar information |
| budget_sales | Fact | Contains monthly sales budgets by store |
| dim_month | Dimension | Contains monthly calendar information |

## 3. Fact Table Grain

The grain of each fact table is:

- fact_sales: One row per sales order line.
- budget_sales: One row per store per month.

The sales fact table contains transaction-level information, while the budget table contains monthly aggregated targets.

## 4. Table Relationships

The following relationships are designed in the Power BI semantic model.

| One Side (Dimension) | Many Side (Fact) | Relationship |
|---|---|---|
| dim_store[store_id] | fact_sales[store_id] | One-to-Many |
| dim_product[product_id] | fact_sales[product_id] | One-to-Many |
| dim_channel[channel_id] | fact_sales[channel_id] | One-to-Many |
| dim_date[date] | fact_sales[date] | One-to-Many |
| dim_store[store_id] | budget_sales[store_id] | One-to-Many |
| dim_month[month_start] | budget_sales[month] | One-to-Many |
| dim_month[month_start] | dim_date[month_start] | One-to-Many |

The relationships use single-direction filtering where applicable.

## 5. Star Schema Architecture

The model follows a Star Schema design.

The central sales fact table connects to the store, product, channel and date dimensions.

The monthly budget fact table is connected to the store and month dimensions.

This structure helps provide consistent filtering and aggregation across different reporting dimensions.

## 6. Business Measures

The semantic model includes the following DAX measures:

| Measure | Business Definition |
|---|---|
| Gross Sales | Total gross transaction amount |
| Total Discounts | Total discounts applied to sales |
| Refund Amount | Total refunded amount |
| Net Sales | Gross Sales minus Discounts minus Refunds |
| Total Orders | Distinct count of orders |
| Average Ticket | Net Sales divided by Total Orders |
| Units Sold | Total quantity sold |
| Budget Net Sales | Total monthly sales budget |
| Budget Attainment % | Net Sales divided by Budget |
| Sales Growth YoY | Percentage change in sales compared with the previous year |

Additional time intelligence measures include:

- Month-to-Date (MTD) Sales
- Quarter-to-Date (QTD) Sales
- Year-to-Date (YTD) Sales

## 7. Data Quality and Governance

The semantic model includes data quality validation covering:

- Primary key uniqueness.
- Duplicate sales order lines.
- Referential integrity between fact and dimension tables.
- Missing store, product and channel references.
- Budget record uniqueness.
- Sales metric reconciliation.

These checks help ensure reliable reporting and consistent business metrics.

## 8. Security and Access Control

Regional Row-Level Security (RLS) is an intended security requirement for the solution.

The objective is to restrict regional managers to sales information for their assigned regions.

The security implementation and testing will be documented separately.

## 9. Modelling Decisions

The following modelling decisions were considered:

1. A Star Schema was selected to simplify reporting and improve model usability.
2. Sales transactions and monthly budgets are maintained at different levels of granularity.
3. A separate month dimension is used to support monthly budget analysis.
4. DAX measures provide centralized business metric definitions.
5. Single-direction relationships are preferred to maintain predictable filter propagation.

## 10. Future Enhancements

- Implement and test regional Row-Level Security.
- Optimize semantic model performance.
- Integrate the semantic model with Claude AI through MCP.
- Enable governed conversational analytics.