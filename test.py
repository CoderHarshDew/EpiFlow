from src.model import EpiFlowModel

model = EpiFlowModel(width = 10, height=10, max_hospital_capacity=12, max_house_capacity=4, citizen_count=150, hospital_count=8, supply_vehicle_count=3)

model.display_grid()
# model.test_fn()

# print(list(model.city_grid))