import pandas as pd
import numpy as np
from collections import Counter
from difflib import SequenceMatcher
import json
import requests

# ----------------------------
# 1. What is Data?
# ----------------------------

def clean_movie_ratings():
    data = {
        "Movie": ["Inception", "Inception", "Titanic", "Titanic", "Avatar", "Avatar"],
        "Rating": [5, np.nan, 4, np.nan, 3, 5]
    }
    df = pd.DataFrame(data)
    df['Rating'] = df.groupby('Movie')['Rating'].transform(lambda x: x.fillna(x.mean()))
    return df.groupby("Movie")["Rating"].mean().to_dict()


def sentiment_word_count(reviews, keywords=["good", "amazing", "bad", "poor"]):
    word_counts = Counter()
    for review in reviews:
        for word in review.lower().split():
            if word in keywords:
                word_counts[word] += 1
    return dict(word_counts)

# ----------------------------
# 2. What is Data Integration?
# ----------------------------

def integrate_patient_records():
    patients = pd.DataFrame({"PatientID": [1, 2, 3], "Name": ["Alice", "Bob", "Charlie"]})
    tests = pd.DataFrame({"PatientID": [1, 3], "Result": ["Positive", "Negative"]})
    report = pd.merge(patients, tests, on="PatientID", how="left")
    report["Result"] = report["Result"].fillna("Pending")
    return report.set_index("PatientID").to_dict()["Result"]


def total_sales_across_branches():
    branch1 = pd.DataFrame({"Product": ["Laptop", "Mouse"], "Sales": [20, 100]})
    branch2 = pd.DataFrame({"Product": ["Laptop", "Keyboard"], "Sales": [30, 50]})
    branch3 = pd.DataFrame({"Product": ["Mouse", "Keyboard"], "Sales": [150, 70]})
    all_sales = pd.concat([branch1, branch2, branch3])
    return all_sales.groupby("Product")["Sales"].sum().to_dict()

# ----------------------------
# 3. Traditional vs AI Integration
# ----------------------------

def clean_salaries(salaries):
    traditional = [int(s.replace("$", "").replace(",", "")) for s in salaries]
    ai = [int("".join(filter(str.isdigit, s))) for s in salaries]
    return {"Traditional": traditional, "AI": ai}


def customer_name_matching(list1, list2):
    from difflib import SequenceMatcher
    results = []
    for name1 in list1:
        for name2 in list2:
            ratio = SequenceMatcher(None, name1, name2).ratio()
            if ratio >= 0.5:
                results.append((name1, name2, f"AI Match (Similarity: {ratio:.2f})"))
            else:
                results.append((name1, name2, f"Traditional Match (Similarity: {ratio:.2f})"))
    return results


# ----------------------------
# 4. Data Sources
# ----------------------------

def integrate_employee_data():
    csv_data = pd.DataFrame({"ID": [1, 2], "Name": ["Alice", "Bob"]})
    json_data = '[{"ID":1, "Salary":50000}, {"ID":2, "Salary":60000}]'
    json_df = pd.DataFrame(json.loads(json_data))
    final = pd.merge(csv_data, json_df, on="ID")
    return final.set_index("ID").to_dict()


def api_iot_integration(weather="Rain", temps=[28, 32, 29]):
    warnings = []
    for temp in temps:
        if temp > 30 and weather == "Rain":
            warnings.append(f"Warning: Temp {temp}°C + Rain → Risky")
    return warnings
