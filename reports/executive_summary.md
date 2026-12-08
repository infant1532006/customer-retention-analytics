# Executive Summary
## Customer Retention Analytics – European Banking Dataset

### 1. Project Overview

Customer retention is an important factor in the banking industry. Losing existing customers can affect revenue, customer relationships, and long-term business growth. Understanding customer behavior helps banks identify customers who may be more likely to leave and develop suitable retention strategies.

This project analyzes customer data from a European banking dataset to understand the factors and customer characteristics associated with retention and churn.

Using Python, Pandas, NumPy, data analysis techniques, and interactive visualizations, the project examines customer engagement, banking product utilization, customer risk, and retention strength.

The main objective is to transform customer data into meaningful business insights that can support better customer retention decisions.

### 2. Project Objectives

- Analyze customer characteristics and identify patterns associated with churn.
- Understand how customer activity relates to retention.
- Examine the relationship between banking product count and customer churn.
- Identify customer segments with relatively high churn rates.
- Develop a rule-based Relationship Strength Index.
- Provide data-driven recommendations to support customer retention strategies.

### 3. Dataset Overview

The project uses a European banking customer dataset.

| Dataset Information | Value |
|---|---:|
| Total customer records | 10,000 |
| Total columns after cleaning | 13 |
| Unique customer IDs | 10,000 |
| Missing values after cleaning | 0 |
| Duplicate rows after cleaning | 0 |
| Retained customers | 7,963 |
| Churned customers | 2,037 |

The dataset contains customer information such as age, geographical location, account balance, estimated salary, tenure, number of banking products, credit card ownership, activity status, and customer exit status.

The cleaned dataset was used for the subsequent exploratory and analytical stages.

### 4. Key Analytical Findings

#### 4.1 Overall Customer Retention

The analysis identified the following overall customer distribution:

| Metric | Result |
|---|---:|
| Retention rate | 79.63% |
| Churn rate | 20.37% |
| Retained customers | 7,963 |
| Churned customers | 2,037 |

Approximately one in five customers in the dataset exited the bank. This indicates an opportunity to investigate customer behavior and improve retention strategies.

#### 4.2 Customer Engagement Analysis

Customer activity was examined to understand its relationship with churn.

| Customer Activity | Customers | Churn Rate |
|---|---:|---:|
| Active customers | 5,151 | 14.27% |
| Inactive customers | 4,849 | 26.85% |

Inactive customers showed a higher observed churn rate than active customers, with a difference of 12.58 percentage points.

Further analysis of engagement and product usage identified four customer groups:

| Customer Segment | Customers | Churn Rate |
|---|---:|---:|
| Active – Multi Product | 2,588 | 9.66% |
| Active – Single Product | 2,563 | 18.92% |
| Inactive – Multi Product | 2,328 | 16.24% |
| Inactive – Single Product | 2,521 | 36.65% |

Inactive single-product customers showed the highest churn rate among these four segments.

This suggests that customer activity and product usage together provide useful information for understanding retention patterns.

#### 4.3 Product Utilization Analysis

The analysis examined how the number of banking products held by a customer relates to churn.

| Number of Products | Customers | Churn Rate | Retention Rate |
|---|---:|---:|---:|
| 1 product | 5,084 | 27.71% | 72.29% |
| 2 products | 4,590 | 7.58% | 92.42% |
| 3 products | 266 | 82.71% | 17.29% |
| 4 products | 60 | 100.00% | 0.00% |

The majority of customers held either one or two products.

Important findings:

- Customers holding two products had the lowest observed churn rate at 7.58%.
- Single-product customers accounted for 69.17% of all churned customers.
- Customers holding three or four products showed unusually high churn rates, but these groups were small.
- Multi-product customers had an overall churn rate of 12.77%, compared with 27.71% for single-product customers.

The Product Depth Index was calculated as:

**Product Depth Index = Total Products Held / Total Customers**

**Product Depth Index = 15,302 / 10,000 = 1.53**

This indicates that customers held an average of 1.53 banking products.

The results show an association between product count and retention, but they do not establish that increasing the number of products causes better retention.

#### 4.4 Customer Risk Analysis

Customer characteristics were compared between retained and churned customers.

| Characteristic | Retained Customers | Churned Customers |
|---|---:|---:|
| Average age | 37.41 | 44.84 |
| Average balance | 72,745.30 | 91,108.54 |
| Average salary | 99,738.39 | 101,465.68 |
| Average tenure | 5.03 years | 4.93 years |
| Average products | 1.54 | 1.48 |
| Active customer percentage | 55.46% | 36.08% |

The analysis showed that churned customers were older on average, had higher average account balances, and had lower activity levels.

Additional exploratory findings included:

- Customers in the 51–60 age group showed the highest observed churn rate at 56.21%.
- Germany showed a churn rate of 32.44%.
- Female customers showed a churn rate of 25.07%, compared with 16.46% among male customers.

These findings identify customer groups that may require further investigation. They should not be interpreted as evidence that age, location, or gender independently causes churn.

#### 4.5 Customer Retention Strength Analysis

A rule-based Relationship Strength Index was developed using two customer characteristics:

- Customer activity: active customers receive one point.
- Product relationship: customers holding exactly two products receive one point.

The resulting score ranges from 0 to 2.

| Relationship Strength Score | Customers | Churn Rate | Retention Rate |
|---|---:|---:|---:|
| 0 | 2,705 | 40.30% | 59.70% |
| 1 | 4,849 | 16.73% | 83.27% |
| 2 | 2,446 | 5.56% | 94.44% |

Customers with a score of 2 had the highest observed retention rate at 94.44%.

Further analysis of customer retention segments showed:

| Retention Segment | Customers | Churn Rate | Retention Rate |
|---|---:|---:|---:|
| Inactive – Single Product | 2,521 | 36.65% | 63.35% |
| Inactive – High Balance | 270 | 23.70% | 76.30% |
| Active – Single Product | 2,563 | 18.92% | 81.08% |
| Active – Two Products | 2,446 | 5.56% | 94.44% |
| Other Customers | 2,200 | 19.45% | 80.55% |

Inactive single-product customers represent an important group for further retention attention, while active two-product customers demonstrate the strongest observed retention among the defined segments.

The Relationship Strength Index is a project-defined descriptive scoring method, not a validated predictive model.

### 5. Major Business Insights

The combined analysis provides the following insights:

1. **Customer activity matters:** Inactive customers consistently showed higher churn rates than active customers in the examined one- and two-product groups.
2. **Single-product customers require attention:** They represented 69.17% of all churned customers.
3. **Two-product customers showed strong retention:** Their observed retention rate was 92.42%.
4. **Inactive single-product customers are a priority segment:** Their churn rate was 36.65%.
5. **High account balance does not guarantee retention:** Churned customers had a higher average balance than retained customers.
6. **Customer characteristics provide useful context:** Age, activity, geography, and product usage showed differences between retained and churned groups.
7. **Small product-count groups need careful interpretation:** The high churn rates among customers holding three or four products are based on relatively few observations.

### 6. Business Recommendations

Based on the analytical findings, the following actions are recommended for further investigation and possible implementation:

- **Improve customer engagement:** Develop suitable communication and engagement strategies for inactive customers.
- **Prioritize inactive single-product customers:** Investigate their needs and reasons for reduced engagement or possible exit.
- **Explore appropriate additional products:** Identify whether relevant banking products could improve customer relationships among suitable single-product customers.
- **Investigate high-risk product groups:** Examine the reasons behind the unusually high churn rates among three- and four-product customers before making product-related decisions.
- **Study high-retention customers:** Analyze the characteristics and behaviors of active two-product customers to identify potentially useful retention practices.
- **Monitor customer segments:** Track churn and retention rates across important customer groups over time.

These recommendations should be tested and evaluated before being adopted as bank-wide strategies.

### 7. Project Limitations

- The analysis is based on the available dataset and its recorded customer characteristics.
- The findings describe associations and do not establish causal relationships.
- The three- and four-product customer groups contain relatively few observations.
- The Relationship Strength Index uses two manually selected rules and has not been independently validated.
- Customer activity is represented by the available activity indicator and may not capture every aspect of customer engagement.
- The analysis does not include a validated machine learning churn prediction model.

### 8. Conclusion

The Customer Retention Analytics project demonstrates how data analysis can help identify customer characteristics and behavioral patterns associated with banking customer churn.

The analysis found that customer activity, product usage, age, and customer segments provide useful information for understanding retention. In particular, inactive single-product customers showed relatively high churn, while active two-product customers demonstrated strong observed retention.

By combining data cleaning, exploratory data analysis, engagement analysis, product utilization analysis, customer risk analysis, and retention strength analysis, the project converts raw customer information into actionable business insights.

The findings can help support customer segmentation, retention planning, and further investigation into customer behavior.

**Overall, the project demonstrates the practical application of Python-based data analytics to a real-world business problem: understanding and improving customer retention.**