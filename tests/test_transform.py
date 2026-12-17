
import pandas as pd
from python.transform import transform_data


def test_transform_data():

    df = pd.DataFrame([
        {
            "transaction_id": "T001",
            "customer_id": "C101",
            "product": "Laptop",
            "quantity": 2,
            "unit_price": 100,
            "transaction_date": "2026-12-01",
            "status": "completed",
            "country": "Italy"
        },
        {
            "transaction_id": "T001",
            "customer_id": "C101",
            "product": "Laptop",
            "quantity": 2,
            "unit_price": 100,
            "transaction_date": "2026-12-01",
            "status": "completed",
            "country": "Italy"
        },
        {
            "transaction_id": "T002",
            "customer_id": "C102",
            "product": "Mouse",
            "quantity": 0,
            "unit_price": 20,
            "transaction_date": "2026-12-02",
            "status": "completed",
            "country": "Italy"
        }
    ])

    valid_data, rejected_data = transform_data(df)

    assert len(valid_data) == 1
    assert len(rejected_data) == 1
    assert valid_data.iloc[0]["total_amount"] == 200


def test_negative_price_is_rejected():

    df = pd.DataFrame([
        {
            "transaction_id": "T003",
            "customer_id": "C103",
            "product": "Laptop",
            "quantity": 1,
            "unit_price": -100,
            "transaction_date": "2026-12-01",
            "status": "completed",
            "country": "Italy"
        }
    ])

    valid_data, rejected_data = transform_data(df)

    assert len(valid_data) == 0
    assert len(rejected_data) == 1


def test_missing_quantity_is_rejected():

    df = pd.DataFrame([{
        "transaction_id": "T004",
        "customer_id": "C104",
        "product": "Mouse",
        "quantity": None,
        "unit_price": 20,
        "transaction_date": "2026-12-01",
        "status": "completed",
        "country": "Italy"
    }])

    valid_data, rejected_data = transform_data(df)

    assert len(valid_data) == 0
    assert len(rejected_data) == 1


def test_missing_price_is_rejected():

    df = pd.DataFrame([{
        "transaction_id": "T005",
        "customer_id": "C105",
        "product": "Keyboard",
        "quantity": 1,
        "unit_price": None,
        "transaction_date": "2026-12-01",
        "status": "completed",
        "country": "Italy"
    }])

    valid_data, rejected_data = transform_data(df)

    assert len(valid_data) == 0
    assert len(rejected_data) == 1


def test_total_amount_calculation():

    df = pd.DataFrame([{
        "transaction_id": "T006",
        "customer_id": "C106",
        "product": "Laptop",
        "quantity": 3,
        "unit_price": 100,
        "transaction_date": "2026-12-01",
        "status": "completed",
        "country": "Italy"
    }])

    valid_data, rejected_data = transform_data(df)

    assert len(valid_data) == 1
    assert len(rejected_data) == 0
    assert valid_data.iloc[0]["total_amount"] == 300
