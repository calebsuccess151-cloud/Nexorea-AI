# Sample AI Evaluation - NEXORA AI

**Role:** AI Evaluator
**Model Tested:** ChatGPT / Meta AI
**Date:** Dec 2026

### 1. Prompt Given
"Write SQL to find top 5 customers by total sales in 2024"

### 2. Model Answer
SELECT customer, SUM(sales) FROM orders GROUP BY customer ORDER BY sales DESC LIMIT 5;

### 3. My Rating: 2/5

| Criteria | Score | Reason |
| Accuracy | 2/5 | No filter for 2024, will return all years |
| Completeness | 2/5 | Missing WHERE clause |
| Instruction-Following | 2/5 | Did not follow "in 2024" |
| Clarity | 3/5 | Code is readable but wrong |

### 4. My Reasoning
Model ignored key instruction (2024). It also used wrong column name. Output will run but give wrong answer. This is a hallucination + instruction-following error.

### 5. Corrected Prompt (My Fix)
"You are a SQL expert. Table: orders(customer_name, sale_amount, sale_date). Write SQL to find top 5 customers by total sales where sale_date is in 2024. Show example output."

### 6. Result After Fix
Model gave correct SQL with WHERE YEAR(sale_date) = 2024. Rating improved to 5/5.

**Skill shown:** Testing, rating, error logging, prompt rewriting.