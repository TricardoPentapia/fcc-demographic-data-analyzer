import pandas as pd

def calculate_demographic_data():
    df = pd.read_csv("adult.data.csv")

    race_count = df["race"].value_counts()

    average_age_men = round(df[df["sex"] == "Male"]["age"].mean(), 1)

    percentage_of_bachelors = round(
        df[df["education"] == 
           "Bachelors"].shape[0] / df.shape[0] * 100, 1
    )

    percetentage_of_advance_education_high_income = round(
        df[(df["education"].isin(["Bachelors", "Masters", "Doctorate"])) &
           (df["salary"] == ">50K")].shape[0]
        /
        df[df["education"].isin(["Bachelors", "Masters", "Doctorate"])].shape[0] * 100,
        1
    )

    percentage_of_non_advance_education_high_income = round(
        df[(~df["education"].isin(["Bachelors", "Masters", "Doctorate"])) &
           (df["salary"] == ">50K")].shape[0]
        /
        df[~df["education"].isin(["Bachelors", "Masters", "Doctorate"])].shape[0] * 100,
        1
    )

    min_hours_worked = df["hours-per-week"].min()

    percentage_of_min_hours_high_income = round(
        df[(df["hours-per-week"] == min_hours_worked) &
           (df["salary"] == ">50K")].shape[0]
        /
        df[df["hours-per-week"] == min_hours_worked].shape[0] * 100,
        1
    )

    high_income = df[df["salary"] == ">50K"]

    total_by_country = df["native-country"].value_counts()
    high_income_by_country = high_income["native-country"].value_counts()

    percentage_of_high_income_by_country = (
        (high_income_by_country / total_by_country) * 100
    ).dropna()

    highest_earning_country = percentage_of_high_income_by_country.idxmax()
    highest_earning_country_percentage = round(
        percentage_of_high_income_by_country.max(), 1
    )

    occupation_by_indian_high_income = (
        high_income[high_income["native-country"] == "India"]["occupation"]
        .value_counts()
        .idxmax()
    )

    return {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_of_bachelors': percentage_of_bachelors,
        'higher_education_rich': percetentage_of_advance_education_high_income,
        'lower_education_rich': percentage_of_non_advance_education_high_income,
        'min_work_hours': min_hours_worked,
        'rich_percentage': percentage_of_min_hours_high_income,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage': highest_earning_country_percentage,
        'top_IN_occupation': occupation_by_indian_high_income
    }