from dotenv import load_dotenv

load_dotenv()

from langsmith import traceable

@traceable(name="langsmith_connection_test")
def test_connection():

    print("langsmith tracing test started")

    return{
        "status":"success",
        "message":"langsmith connected successfully"
    }



result = test_connection()
print(result)