# Customer Retention Analytics in the Banking Sector
## An Exploratory Data Analysis of Customer Engagement, Product Utilization, and Retention Patterns

### Abstract

Customer retention is an important business objective in the banking industry. Understanding customer characteristics and behavioral patterns associated with churn can help financial institutions identify customer groups that may require additional attention.

This research project analyzes a European banking customer dataset containing 10,000 customer records. The study uses Python-based data analysis techniques to examine customer engagement, product utilization, customer risk characteristics, and retention patterns.

The analysis includes dataset inspection, data cleaning, exploratory data analysis, feature engineering, customer segmentation, and the development of a rule-based Relationship Strength Index.

The findings show an overall churn rate of 20.37%. Inactive single-product customers recorded a churn rate of 36.65%, while active two-product customers recorded a retention rate of 94.44%. Single-product customers accounted for 69.17% of all churned customers.

The results demonstrate how customer analytics can support customer segmentation and retention planning. However, the findings represent observed associations and do not establish causal relationships.

**Keywords:** Customer Retention, Customer Churn, Banking Analytics, Exploratory Data Analysis, Customer Segmentation, Product Utilization, Python, Data Analytics.

---

## 1. Introduction

Customer retention is an important factor in maintaining long-term relationships between banks and their customers. Customers may leave a bank for several reasons, including dissatisfaction, changes in financial needs, reduced engagement, or better alternatives.

Customer churn can affect business performance because financial institutions may need to invest additional resources in acquiring new customers.

Traditional customer analysis often examines individual characteristics such as age, account balance, salary, and geographical location. However, analyzing these characteristics together with customer activity and product usage can provide a broader understanding of retention patterns.

This project applies data analytics techniques to examine customer behavior and identify characteristics associated with customer retention and churn.

The study focuses on four major analytical areas:

1. Customer engagement analysis.
2. Banking product utilization analysis.
3. Customer risk analysis.
4. Customer retention strength analysis.

The results are intended to provide useful insights for customer segmentation and retention strategy development.

## 2. Problem Statement

Banks maintain large amounts of customer information, but identifying patterns associated with customer churn requires systematic analysis.

Without proper analysis, banks may find it difficult to identify customer groups with higher observed churn rates or understand how customer activity and banking product usage relate to retention.

Therefore, this project addresses the following problem:

**How can customer data be analyzed to identify customer characteristics and behavioral patterns associated with customer retention and churn in the banking sector?**

## 3. Research Objectives

The main objectives of this research are:

- To inspect and prepare the banking customer dataset for analysis.
- To identify customer characteristics associated with churn.
- To analyze customer engagement and activity patterns.
- To examine the relationship between the number of banking products and customer retention.
- To identify customer groups with relatively high churn rates.
- To develop a transparent, rule-based Relationship Strength Index.
- To provide business recommendations based on observed analytical findings.

## 4. Dataset Description

### 4.1 Dataset Overview

The project uses a European banking customer dataset containing 10,000 customer records.

After the data preparation process, the cleaned dataset contains 13 columns.

| Dataset Attribute | Value |
|---|---:|
| Total records | 10,000 |
| Total columns | 13 |
| Unique customer IDs | 10,000 |
| Missing values after cleaning | 0 |
| Duplicate rows after cleaning | 0 |
| Retained customers | 7,963 |
| Churned customers | 2,037 |

### 4.2 Important Dataset Features

The dataset includes the following types of customer information:

| Feature | Description |
|---|---|
| CustomerId | Unique customer identification number |
| Age | Customer age |
| Geography | Customer geographical location |
| Gender | Customer gender |
| CreditScore | Customer credit score |
| Balance | Customer account balance |
| EstimatedSalary | Estimated customer salary |
| Tenure | Number of years associated with the bank |
| NumOfProducts | Number of banking products held |
| HasCrCard | Indicates credit card ownership |
| IsActiveMember | Indicates customer activity status |
| Exited | Indicates whether the customer left the bank |

The `Exited` variable is used as the target outcome for descriptive churn analysis:

- 0 represents a retained customer.
- 1 represents a churned customer.

## 5. Research Methodology

The project follows a structured data analytics workflow consisting of six notebooks.

| Notebook | Main Activity |
|---|---|
| 01_dataset_inspection | Dataset structure and initial inspection |
| 02_data_cleaning | Data preparation and cleaning |
| 03_exploratory_data_analysis | General customer patterns and distributions |
| 04_engagement_analysis | Customer activity and engagement analysis |
| 05_product_utilization_analysis | Product count and churn analysis |
| 06_retention_analysis | Relationship strength and retention segmentation |

### 5.1 Dataset Inspection

The first stage examines the dataset structure, dimensions, feature names, data types, and basic statistical information.

The purpose is to understand the available data and identify potential data-quality issues before performing further analysis.

### 5.2 Data Cleaning

The second stage prepares the dataset for analysis.

The cleaning workflow checks for missing values, duplicate records, and consistency in the available data.

The final validation output reports:

- 10,000 customer records.
- 10,000 unique customer IDs.
- Zero missing values.
- Zero duplicate rows.

The cleaned dataset is stored in the processed data directory and used by the subsequent analytical notebooks.

### 5.3 Exploratory Data Analysis

Exploratory Data Analysis (EDA) is performed to understand customer distributions and identify patterns in the dataset.

The analysis examines customer characteristics such as age, geography, gender, balance, tenure, salary, product count, and activity status.

The objective is to understand the data before developing customer segments and interpreting retention patterns.

### 5.4 Feature Engineering

Feature engineering is used to create additional analytical variables from the existing dataset.

The project introduces variables such as:

- Product Depth.
- Activity Score.
- Product Relationship Score.
- Relationship Strength Score.
- Retention Segment.

These variables support more detailed comparisons of customer groups.

## 6. Customer Engagement Analysis

### 6.1 Objective

The engagement analysis examines the relationship between customer activity and churn.

The dataset includes an `IsActiveMember` feature, which is used to divide customers into active and inactive groups.

### 6.2 Customer Activity and Churn

The observed results are:

| Activity Status | Customers | Churned Customers | Churn Rate |
|---|---:|---:|---:|
| Active | 5,151 | 735 | 14.27% |
| Inactive | 4,849 | 1,302 | 26.85% |

Inactive customers recorded a higher churn rate than active customers.

The difference is:

**26.85% − 14.27% = 12.58 percentage points.**

This suggests that customer activity status is associated with retention patterns in the dataset.

### 6.3 Engagement Segmentation

Customers were further classified by combining activity status and product usage.

| Customer Segment | Customers | Churn Rate |
|---|---:|---:|
| Active – Multi Product | 2,588 | 9.66% |
| Active – Single Product | 2,563 | 18.92% |
| Inactive – Multi Product | 2,328 | 16.24% |
| Inactive – Single Product | 2,521 | 36.65% |

Inactive single-product customers recorded the highest churn rate among these four groups.

This indicates that combining activity and product count can reveal differences that may not be apparent when examining either characteristic independently.

## 7. Product Utilization Analysis

### 7.1 Objective

The product utilization analysis investigates how the number of banking products held by customers relates to churn and retention.

The analysis focuses on four product-count groups: one, two, three, and four products.

### 7.2 Product Distribution

The customer distribution is shown below:

| Number of Products | Customers | Percentage |
|---|---:|---:|
| 1 | 5,084 | 50.84% |
| 2 | 4,590 | 45.90% |
| 3 | 266 | 2.66% |
| 4 | 60 | 0.60% |

Most customers hold either one or two products.

Only 3.26% of customers belong to the three- or four-product groups.

### 7.3 Churn and Retention by Product Count

The churn and retention rates are calculated using the following formulas:

\[
\text{Churn Rate} =
\frac{\text{Churned Customers}}
{\text{Total Customers}} \times 100
\]

\[
\text{Retention Rate} =
\frac{\text{Retained Customers}}
{\text{Total Customers}} \times 100
\]

The observed results are:

| Products | Customers | Churned | Churn Rate | Retention Rate |
|---|---:|---:|---:|---:|
| 1 | 5,084 | 1,409 | 27.71% | 72.29% |
| 2 | 4,590 | 348 | 7.58% | 92.42% |
| 3 | 266 | 220 | 82.71% | 17.29% |
| 4 | 60 | 60 | 100.00% | 0.00% |

Two-product customers recorded the lowest churn rate.

However, the three- and four-product groups showed unusually high churn rates. Since these groups contain only 266 and 60 customers respectively, their results require careful interpretation.

### 7.4 Single-Product and Multi-Product Comparison

Customers were classified into two groups:

- Single Product: customers holding exactly one product.
- Multi Product: customers holding two or more products.

| Product Group | Customers | Churn Rate | Retention Rate |
|---|---:|---:|---:|
| Single Product | 5,084 | 27.71% | 72.29% |
| Multi Product | 4,916 | 12.77% | 87.23% |

The multi-product group recorded a 14.94 percentage-point lower churn rate than the single-product group.

This is an observed association and does not demonstrate that adding banking products will independently improve retention.

### 7.5 Product Depth Index

The project calculates a Product Depth Index to measure the average number of products held per customer.

\[
\text{Product Depth Index} =
\frac{\text{Total Products Held}}
{\text{Total Customers}}
\]

\[
= \frac{15,302}{10,000} = 1.53
\]

The calculated value indicates that customers hold an average of 1.53 banking products.

This is a descriptive measure defined for the project.

### 7.6 Contribution to Total Churn

The percentage contribution of each product group to all churned customers is calculated as:

\[
\text{Churn Contribution} =
\frac{\text{Churned Customers in Group}}
{\text{Total Churned Customers}} \times 100
\]

| Number of Products | Churned Customers | Contribution to Total Churn |
|---|---:|---:|
| 1 | 1,409 | 69.17% |
| 2 | 348 | 17.08% |
| 3 | 220 | 10.80% |
| 4 | 60 | 2.95% |

Although the three- and four-product groups have higher churn rates, single-product customers account for the largest share of total churn.

This distinction is important when prioritizing customer retention efforts.

## 8. Customer Risk Analysis

### 8.1 Objective

The customer risk analysis compares the characteristics of retained and churned customers to identify differences between the two groups.

### 8.2 Customer Profile Comparison

| Customer Characteristic | Retained Customers | Churned Customers |
|---|---:|---:|
| Average age | 37.41 | 44.84 |
| Average balance | 72,745.30 | 91,108.54 |
| Average salary | 99,738.39 | 101,465.68 |
| Average tenure | 5.03 | 4.93 |
| Average products | 1.54 | 1.48 |
| Active customer percentage | 55.46% | 36.08% |

The results show that churned customers were older on average and had higher average account balances.

Retained customers had a higher active-customer percentage and slightly higher average product count.

These differences provide descriptive information about customer groups but do not establish independent risk factors.

### 8.3 Additional Customer Characteristics

The exploratory analysis also identified the following observations:

| Customer Group | Observed Churn Rate |
|---|---:|
| Age group 51–60 | 56.21% |
| Germany | 32.44% |
| Female customers | 25.07% |
| Male customers | 16.46% |

These results suggest that churn patterns differ across some customer groups.

They should be interpreted as descriptive comparisons, not evidence that demographic characteristics cause customer churn.

## 9. Customer Retention Strength Analysis

### 9.1 Objective

The retention analysis combines customer activity and product usage to identify customer groups with different observed retention levels.

A rule-based Relationship Strength Index is created to summarize two selected characteristics.

### 9.2 Relationship Strength Index

The project calculates the score using two rules:

| Customer Characteristic | Score |
|---|---:|
| Active customer | 1 |
| Holds exactly two products | 1 |

The formula is:

\[
\text{Relationship Strength Score}
=
\text{Activity Score}
+
\text{Product Relationship Score}
\]

The resulting score ranges from 0 to 2.

A score of 2 indicates that a customer is active and holds exactly two products.

This index is a transparent, project-defined descriptive score. It is not a validated industry measure or machine learning prediction.

### 9.3 Retention by Relationship Strength

| Relationship Score | Customers | Churned Customers | Churn Rate | Retention Rate |
|---|---:|---:|---:|---:|
| 0 | 2,705 | 1,090 | 40.30% | 59.70% |
| 1 | 4,849 | 811 | 16.73% | 83.27% |
| 2 | 2,446 | 136 | 5.56% | 94.44% |

Customers with a score of 2 recorded the highest observed retention rate at 94.44%.

The results indicate that the combination of activity and ownership of exactly two products identifies a group with relatively strong retention.

### 9.4 Credit Card Ownership and Retention

The analysis also examines whether credit card ownership is associated with retention.

| Customer Group | Customers | Retention Rate | Churn Rate |
|---|---:|---:|---:|
| No Credit Card | 2,945 | 79.19% | 20.81% |
| Has Credit Card | 7,055 | 79.82% | 20.18% |

The retention-rate difference is only 0.63 percentage points.

Therefore, credit card ownership alone showed little difference in observed retention in this dataset.

### 9.5 Retention Segment Analysis

Five customer segments were created using customer activity, product count, and account balance.

| Retention Segment | Customers | Churned Customers | Churn Rate | Retention Rate |
|---|---:|---:|---:|---:|
| Inactive – Single Product | 2,521 | 924 | 36.65% | 63.35% |
| Inactive – High Balance | 270 | 64 | 23.70% | 76.30% |
| Active – Single Product | 2,563 | 485 | 18.92% | 81.08% |
| Active – Two Products | 2,446 | 136 | 5.56% | 94.44% |
| Other Customers | 2,200 | 428 | 19.45% | 80.55% |

Inactive single-product customers recorded the highest churn rate among the five defined segments.

Active two-product customers recorded the lowest churn rate.

The segment assignment uses an ordered set of conditions. When a customer satisfies more than one condition, the first matching condition is applied. Therefore, the inactive high-balance segment represents customers who remain after the earlier inactive single-product condition has been applied.

This priority rule is important when interpreting the segment results.

## 10. Overall Results and Discussion

The six notebooks provide a combined view of customer retention patterns.

The major observations are:

1. The dataset has an overall churn rate of 20.37%.
2. Inactive customers have a higher churn rate than active customers.
3. Inactive single-product customers represent an important high-churn segment.
4. Two-product customers show a lower observed churn rate than single-product customers.
5. Single-product customers contribute the largest share of total churn.
6. Churned customers are older on average and have higher average balances.
7. Active two-product customers show the highest retention rate among the defined relationship-strength and retention segments.
8. Credit card ownership shows only a small difference in observed retention.

The results show that customer activity and product usage are useful dimensions for customer segmentation.

They also show why churn rate and churn contribution should be considered separately. A small segment can have a high churn rate without contributing the largest number of churned customers.

## 11. Business Recommendations

Based on the findings, the following recommendations are proposed.

### 11.1 Improve Customer Engagement

Banks can investigate ways to improve interaction with inactive customers through suitable communication, service improvements, and engagement programs.

### 11.2 Prioritize Inactive Single-Product Customers

This group recorded a churn rate of 36.65% and contains 2,521 customers.

Banks could investigate their service experiences, product requirements, and reasons for reduced activity.

### 11.3 Examine Product Usage Patterns

The two-product segment showed a high observed retention rate.

Banks can study the characteristics of these customers to understand whether particular product combinations or customer behaviors are associated with stronger relationships.

### 11.4 Investigate Three- and Four-Product Customers

The unusually high churn rates in these groups require further investigation.

Banks should examine product combinations, customer needs, and possible data or segment-specific explanations before deciding on corrective actions.

### 11.5 Monitor High-Balance Inactive Customers

Higher account balances do not necessarily indicate stronger retention.

Customer engagement and service experience should also be considered when evaluating customer relationships.

### 11.6 Develop Continuous Retention Monitoring

Customer segments and churn metrics can be monitored periodically to identify changes in customer behavior and evaluate the effectiveness of retention initiatives.

These recommendations are proposed actions based on descriptive analysis. Their actual effectiveness would need to be tested using suitable business experiments and subsequent performance monitoring.

## 12. Limitations of the Study

The study has several limitations.

1. **Descriptive analysis:** The project identifies associations but does not establish causal relationships.
2. **Limited behavioral information:** The available activity indicator may not represent every aspect of customer engagement.
3. **Small product-count groups:** The three- and four-product groups contain relatively few customers, which limits the reliability of their observed rates.
4. **Rule-based scoring:** The Relationship Strength Index uses two manually selected conditions and has not been statistically validated.
5. **Segment priority:** The retention segment classification uses ordered conditions, meaning overlapping customer characteristics are assigned according to condition priority.
6. **No predictive validation:** The analysis does not establish the accuracy of a machine learning churn prediction model.
7. **Dataset scope:** Findings are limited to the available dataset and may not represent every bank or customer population.

## 13. Future Scope

The project can be extended in several ways:

- Develop and evaluate machine learning models for customer churn prediction.
- Use feature importance and explainability methods to understand predictive factors.
- Perform statistical tests to evaluate whether observed group differences are statistically significant.
- Develop more detailed customer segmentation using clustering algorithms.
- Evaluate different product combinations and their relationship with customer retention.
- Improve the Relationship Strength Index using statistical evidence and validation.
- Monitor customer behavior over time using regularly updated data.
- Deploy analytical insights through an interactive dashboard for business users.

## 14. Conclusion

This research project demonstrates the use of Python-based data analytics to investigate customer retention and churn patterns in the banking sector.

Through dataset inspection, data cleaning, exploratory data analysis, customer engagement analysis, product utilization analysis, customer risk analysis, and retention strength analysis, the project identifies customer groups with different observed retention outcomes.

The analysis highlights inactive single-product customers as an important group for further retention attention. It also identifies active two-product customers as a group with strong observed retention.

The project demonstrates that combining customer activity, product usage, and customer characteristics can provide more useful segmentation insights than examining individual variables alone.

Overall, the study provides a structured analytical foundation for understanding customer churn and supporting evidence-based customer retention planning.

---

## References

1. Python Software Foundation. *Python Documentation*. https://docs.python.org/
2. Pandas Development Team. *Pandas Documentation*. https://pandas.pydata.org/docs/
3. NumPy Developers. *NumPy Documentation*. https://numpy.org/doc/
4. Streamlit. *Streamlit Documentation*. https://docs.streamlit.io/

**Note:** The dataset source and any additional external research references should be added here with their actual source details before formal academic submission.