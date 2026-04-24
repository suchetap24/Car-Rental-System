from openapi_client import ApiClient, Configuration
from openapi_client.api.cars_api import CarsApi

# Set backend URL
config = Configuration(host="http://127.0.0.1:8000")

client = ApiClient(config)
cars_api = CarsApi(client)

cars = cars_api.get_cars_cars_get()
print(cars)