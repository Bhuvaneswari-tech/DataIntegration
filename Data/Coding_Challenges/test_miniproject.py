import pytest
from MiniProject import (
    clean_movie_ratings, sentiment_word_count,
    integrate_patient_records, total_sales_across_branches,
    clean_salaries, customer_name_matching,
    integrate_employee_data, api_iot_integration
)

# ----------------------------
# 1. What is Data?
# ----------------------------

def test_clean_movie_ratings():
    result = clean_movie_ratings()
    assert round(result["Inception"], 2) == 5.0
    assert round(result["Titanic"], 2) == 4.0
    assert "Avatar" in result

def test_sentiment_word_count():
    reviews = ["Good movie", "Bad service", "Amazing and good"]
    result = sentiment_word_count(reviews)
    assert result["good"] == 2
    assert result["bad"] == 1
    assert result["amazing"] == 1

# ----------------------------
# 2. What is Data Integration?
# ----------------------------

def test_integrate_patient_records():
    result = integrate_patient_records()
    assert result[2] == "Pending"
    assert result[1] == "Positive"

def test_total_sales_across_branches():
    result = total_sales_across_branches()
    assert result["Laptop"] == 50
    assert result["Mouse"] == 250
    assert result["Keyboard"] == 120

# ----------------------------
# 3. Traditional vs AI Integration
# ----------------------------

def test_clean_salaries():
    result = clean_salaries(["$1000", "1,500"])
    assert result["Traditional"] == [1000, 1500]
    assert result["AI"] == [1000, 1500]

def test_customer_name_matching():
    result = customer_name_matching(["Jonathan"], ["John"])
    print(result)   # 🔹 Add this line
    assert any("AI" in match[2] for match in result)

# ----------------------------
# 4. Data Sources
# ----------------------------

def test_integrate_employee_data():
    result = integrate_employee_data()
    assert result["Salary"][1] == 50000
    assert "Name" in result

def test_api_iot_integration():
    warnings = api_iot_integration(weather="Rain", temps=[28, 31])
    assert any("Risky" in w for w in warnings)
    assert len(warnings) == 1
