from src.database.database_manager import TableManager


def test_create_tables():

    db = TableManager()

    try:
        result = db.creat_tables()
        

        assert result is True


    finally:
        db.close_connection()

