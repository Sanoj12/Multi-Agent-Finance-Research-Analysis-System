from src.services.company_data_services import CompanyDataService


service = CompanyDataService()

data = service.get_technical_data("GOOGL")

print("number of records:",len(data))
print("first_record:",data[0])