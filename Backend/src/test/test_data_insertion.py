from src.database.database_operations import DatabaseOperations


def test_insert_company_info():

    db = DatabaseOperations()

    try:

        company_data = {
    "symbol": "GOOGL",
    "longName": "Alphabet Inc.",
    "sector": "Technology",
    "industry": "Internet Content & Information"
}

        result = db.insert_company_info(company_data)

        assert result is True

    finally:
        db.close_connection()