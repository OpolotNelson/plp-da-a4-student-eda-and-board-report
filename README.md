# Assignment 4: Student Performance EDA and Duka Board Visual Report

## Project Overview

This project contains two data analytics engagements:

1. Student Performance EDA: explores student academic performance across six counties to identify patterns associated with attendance, study hours, school type and academic outcomes.
2. Duka Electronics Board Report: analyses H1 2026 sales performance across branches, products and sales channels to support H2 business planning.

## Repository Contents

- generate_data.py: Generates the student and Duka datasets.
- student_eda.ipynb: Student performance exploratory data analysis.
- board_report.ipynb: Duka Electronics board visual report.
- student_performance.csv: Generated student dataset.
- duka_sales.csv: Generated Duka sales dataset.
- figures/: EDA and before-and-after visualisations.
- reports/: One-page Duka board report.
- dashboard.md: Looker Studio dashboard link and screenshots.
- requirements.txt: Python dependencies.

## Five Key Student EDA Insights

1. Attendance rate is associated with academic performance.
2. Study hours show a relationship with average scores.
3. Performance differences exist between school types.
4. Average scores vary across counties.
5. Students scoring below 60% require targeted academic support.

## Duka Electronics Board Report

![Duka Electronics H1 2026 Board Report](reports/duka_board_report.png)

## Board Summary

The H1 2026 sales analysis examines Duka Electronics performance across five branches, five product categories and three sales channels. The report presents monthly revenue trends and compares revenue contributions by branch, product and channel. These visualisations help the board identify important business segments and areas requiring management attention.

The analysis provides a basis for prioritising branch support, improving inventory planning and strengthening sales activities. Management should review the revenue contribution of each product category, assess differences in branch performance and evaluate opportunities across the available sales channels.

For H2 2026, the business should focus on maintaining adequate stock of high-revenue products, supporting branches that require improvement and monitoring monthly sales performance.

The analysis uses synthetic data generated for this assignment. Revenue represents sales value rather than profit, since operating expenses and other costs are not included. Actual business records should be consulted before implementing financial or operational decisions.

## How to Run

1. Install the dependencies using requirements.txt.
2. Run generate_data.py to generate the datasets.
3. Open student_eda.ipynb to explore student performance.
4. Open board_report.ipynb to review Duka Electronics sales analysis.

## Dashboard

See dashboard.md for the interactive Looker Studio dashboard and screenshots.

## Data Disclaimer

All datasets used in this assignment are synthetically generated for educational purposes.
