from src.simulation.model import EpiFlowModel
from src.core.utils import to_camel_case, to_snake_case
model = EpiFlowModel(width = 10, height=10, maxHospitalCapacity=12, maxHouseCapacity=4, citizenCount=150, hospitalCount=8, supplyVehicleCount=3)

model.display_grid()
# model.test_fn()

# print(list(model.city_grid))
#
# s = "Max House Capacity"
#
# print(to_snake_case(s))