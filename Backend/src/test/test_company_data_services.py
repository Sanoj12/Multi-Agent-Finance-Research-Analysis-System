from src.services.company_data_services import CompanyDataService

service = CompanyDataService()

company = service.check_company_exists("GOOGL")


if company is not None:

    print("company found")
    print(company.symbol)
    print(company.longName)

else:

    print("company not found")
