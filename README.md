# Burger King – Sales Analytics & AI Integration

## 1. Project Overview

This project demonstrates an end-to-end Sales Analytics solution using Power BI, DAX, Python and AI-powered conversational analytics.

The objective is to build a centralized sales analytics solution that helps business users understand sales performance, monitor budgets, analyze store performance and interact with business metrics using Claude AI.

The solution uses synthetic sales data representing 220 stores across multiple regions and sales channels.

## 2. Technology Stack

- Power BI Desktop
- Power Query
- DAX
- Python
- Pandas
- Git and GitHub
- Model Context Protocol (MCP)
- Claude AI

## 3. Project Structure

```text
BurgerKing-SalesAnalytics/
│
├── data/
│   └── Synthetic CSV datasets
│
├── powerbi/
│   └── Sales_Analytics.pbix
│
├── data_quality/
│   └── Data validation scripts
│
├── data_generation/
│   └── Synthetic data generation scripts
│
├── claude_integration/
│   └── MCP server and Claude integration
│
├── documentation/
│   └── Architecture and design documentation
│
└── README.md
```

## 4. Data Sources

The project uses six synthetic datasets:

- fact_sales
- dim_store
- dim_product
- dim_channel
- dim_date
- budget_sales

The datasets represent sales transactions, store information, product details, sales channels, calendar dates and monthly sales budgets.

## 5. Semantic Data Model

The Power BI semantic model follows a Star Schema approach.

The model includes:
- Fact Sales table
- Store dimension
- Product dimension
- Channel dimension
- Date dimension
- Monthly budget fact table
- Month dimension

The model provides centralized business definitions and relationships for consistent reporting.

## 6. Business Metrics

The following business metrics are implemented using DAX:

- Gross Sales
- Net Sales
- Total Discounts
- Refund Amount
- Total Budget
- Budget Attainment %
- Average Ticket
- Units Sold
- Sales Growth YoY
- MTD Sales
- QTD Sales
- YTD Sales

## 7. Power BI Dashboard

The dashboard focuses on:

- Overall sales performance
- Gross and net sales
- Discounts and refunds
- Budget attainment
- Monthly sales trends
- Sales performance by store
- Sales performance by channel
- Detailed store-level reporting

## 8. Data Quality and Validation

Data quality testing covers:

- Primary key uniqueness
- Duplicate transaction checks
- Referential integrity
- Missing store, product and channel references
- Budget record uniqueness
- Sales metric reconciliation

## 9. Claude AI Integration

The planned AI integration will allow business users to ask sales-related questions using natural language.

The integration will use the Model Context Protocol (MCP) to expose approved business metrics from the Power BI semantic model.

Key requirements include:

- Access only through the governed semantic model.
- No unrestricted SQL queries against raw tables.
- Regional Row-Level Security.
- Query limits and validation.
- Transparent metric definitions and reporting periods.
- Clear responses when requested metrics are unavailable.

## 10. Setup Instructions

1. Clone or download this repository.
2. Place the synthetic CSV datasets in the `data` folder.
3. Open the Power BI report using Power BI Desktop.
4. Update Power Query source paths if required.
5. Refresh the datasets.
6. Review the semantic model, DAX measures and dashboard.
7. Follow the documentation for data quality testing and AI integration.

## 11. Project Status

- [x] Synthetic sales data preparation
- [x] Power BI semantic model
- [x] DAX measures
- [x] Initial dashboard development
- [x] Initial data quality checks
- [ ] Complete dashboard formatting
- [ ] Python data quality automation
- [ ] Git version control
- [ ] Architecture diagram
- [ ] Design decisions documentation
- [ ] Claude MCP integration
- [ ] Final testing and validation

## 12. Future Enhancements

- Integrate Claude AI for conversational business intelligence.
- Implement automated data quality validation.
- Introduce regional access control.
- Improve dashboard performance.
- Extend the solution to Microsoft Fabric and Power BI Service.

## 13. MCP server

MCP server This repository includes a prototype MCP server intended to expose the Power BI semantic model for governed queries. server.py implements the MCP interface; Dockerfile and requirements.txt define build/runtime needs. auth_test.py is for safe authentication testing only and is not used for production. Then save it and tell me when that’s done.