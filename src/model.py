from typing import List

import numpy as np
import pandas as pd
from mesa import Agent, Model
from mesa.discrete_space import CellAgent, OrthogonalMooreGrid
from mesa.discrete_space.cell_agent import HasCell


class Citizen(CellAgent):

    def __init__(self, model):

        super().__init__(model)

        self.status = 0

        # 0 = healthy
        # 1 = infected

        self.stage = 0

        # 0 = healthy
        # 1 = dormant
        # 2 = visible
        # 3 = critical
        
        self.cell = None
        self.house = None

        pass

    def move(self):
        pass

    def go_to_hospital(self):
        pass

    def die(self):
        pass

class Hospital(CellAgent):

    def __init__(self, model, bed_count):
        super().__init__(model)
        self.bed_count = bed_count
        self.cell = None
        pass

    def provide_treatment(self):
        pass


class House(CellAgent):

    def __init__(self, model, capacity):
        super().__init__(model)
        self.capacity = capacity
        self.residents = None
        self.cell = None
        pass

class WareHouse(CellAgent):

    def __init__(self, model):
        super().__init__(model)
        self.cell = None
        self.supply_vehicles = list()

class SupplyVehicle(CellAgent):

    def __init__(self, model):
        super().__init__(model)
        self.cell = None
        self.warehouse = None
        pass

    def drive_to_hospital(self):
        pass

class EpiFlowModel(Model):

    def __init__(self, width, height, max_house_capacity = 7, max_hospital_capacity = 500, citizen_count=100_000, hospital_count = 10,
        supply_vehicle_count = 10, rng = None):
        super().__init__(rng=rng)

        self.citizen_count = citizen_count
        self.hospital_count = hospital_count
        self.supply_vehicle_count = supply_vehicle_count
        self.width = width
        self.height = height
        self.max_house_capacity = max_house_capacity
        self.max_hospital_capacity = max_hospital_capacity
        self.occupancy = None # incomplete
        self.city_grid = OrthogonalMooreGrid(dimensions=(self.width, self.height), torus=True, random=self.random)

        self.citizens = list()
        self.hospitals = list()
        self.houses = list()
        self.supply_vehicles = list()
        self.warehouse = None

        self.make_agents()
        self.place_agents()

    def make_agents(self):
        self.citizens = [Citizen(model=self) for _ in range(self.citizen_count)]
        self.hospitals = [Hospital(model=self, bed_count=self.random.randint(5, self.max_hospital_capacity + 1)) for _ in range(self.hospital_count)]
        self.supply_vehicles = [SupplyVehicle(model=self) for _ in range(self.supply_vehicle_count)]
        self.warehouse = WareHouse(model=self)

        house_occupancies = list()
        citizens_placed = 0

        while citizens_placed != self.citizen_count:
            t = self.random.randint(1, self.max_house_capacity+1)
            if self.citizen_count - citizens_placed >= t:
                house_occupancies.append(t)
                citizens_placed += t
            else:
                house_occupancies.append(self.citizen_count - citizens_placed)
                citizens_placed = self.citizen_count

        self.houses = [House(model=self, capacity=x) for x in house_occupancies]
        self.occupancy = house_occupancies


    def place_agents(self):
        city_grid = list(self.city_grid)
        self.random.shuffle(city_grid)
        random_citizen = list(self.citizens)
        self.random.shuffle(random_citizen)
        i = 0
        for hospital in self.hospitals:
            hospital.cell = city_grid[i]
            i += 1

        citizens_housed = 0
        for house in self.houses:
            house.cell = city_grid[i]
            house.residents = random_citizen[citizens_housed : citizens_housed + house.capacity]
            citizens_housed += house.capacity

            for resident in house.residents:
                resident.house = house
                resident.cell = city_grid[i]

            i += 1
        self.warehouse.cell = city_grid[i]

        for supply_vehicle in self.supply_vehicles:
            self.warehouse.supply_vehicles.append(supply_vehicle)
            supply_vehicle.cell = city_grid[i]
            supply_vehicle.warehouse = self.warehouse


    def display_grid(self):
        for x in range(self.height):
            for y in range(self.width):
                cell = self.city_grid[(x, y)]
                print(len(cell.agents), end=" ")
            print()


    def test_fn(self):
        print(self.random.choices(self.city_grid.all_cells.cells, k=self.hospital_count))

    def step(self):
        pass
