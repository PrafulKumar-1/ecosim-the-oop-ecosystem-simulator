import random
import matplotlib.pyplot as plt

class Organism:
    def __init__(self, name, species, health=100, energy=100):
        self.name = name
        self.species = species
        self.health = health
        self.energy = energy

    def __str__(self):
        return f"{self.name} ({self.species}): Health={self.health}, Energy={self.energy}"

    def eat(self, food_value):
        self.energy = min(100, self.energy + food_value)
        print(f"{self.name} ate and gained {food_value} energy.")

    def move(self, energy_cost):
        if self.energy >= energy_cost:
            self.energy -= energy_cost
            print(f"{self.name} moved, using {energy_cost} energy.")
        else:
            print(f"{self.name} is too tired to move.")

    def is_alive(self):
        return self.health > 0 and self.energy > 0

class Plant(Organism):
    def __init__(self, name, species="Plant", health=50):
        super().__init__(name, species, health, energy=0)
        self.food_value = 20

    def photosynthesize(self):
        self.health = min(50, self.health + 10)
        print(f"{self.name} photosynthesized and gained 10 health.")

    def __str__(self):
        return super().__str__() + f", Food Value: {self.food_value}"

class Animal(Organism):
    def __init__(self, name, species, health=80, energy=80, attack_power=10):
        super().__init__(name, species, health, energy)
        self.attack_power = attack_power

    def attack(self, other):
        if self.energy >= 15:
            self.energy -= 15
            damage = random.randint(0, self.attack_power)
            other.health -= damage
            print(f"{self.name} attacked {other.name} and dealt {damage} damage.")
            if not other.is_alive():
                print(f"{other.name} has died.")
                return True # Indicate that the target died
            return False
        else:
            print(f"{self.name} is too tired to attack.")
            return False

    def __str__(self):
        return super().__str__() + f", Attack Power: {self.attack_power}"

# Simulation setup
plant1 = Plant("Greeny", "Oak")
plant2 = Plant("Flowery", "Rose")
animal1 = Animal("Simba", "Lion", attack_power=20)
animal2 = Animal("Nala", "Lioness", attack_power=15)

organisms = [plant1, plant2, animal1, animal2]

# Simulation loop
num_steps = 10
plant_health_history = {plant1.name: [], plant2.name: []}
animal_health_history = {animal1.name: [], animal2.name: []}

for step in range(num_steps):
    print(f"\n--- Step {step + 1} ---")
    for organism in organisms:
        if organism.is_alive():
            if isinstance(organism, Plant):
                organism.photosynthesize()
                plant_health_history[organism.name].append(organism.health)
            elif isinstance(organism, Animal):
                organism.move(10)
                if random.random() < 0.3:  # 30% chance to eat
                    available_plants = [p for p in organisms if isinstance(p, Plant) and p.is_alive()]
                    if available_plants:
                        chosen_plant = random.choice(available_plants)
                        organism.eat(chosen_plant.food_value)
                        chosen_plant.health = 0 # Plant dies after being eaten
                        print(f"{chosen_plant.name} was eaten by {organism.name}!")
                elif random.random() < 0.2: # 20% chance to attack
                    available_animals = [a for a in organisms if isinstance(a, Animal) and a != organism and a.is_alive()]
                    if available_animals:
                        chosen_animal = random.choice(available_animals)
                        if organism.attack(chosen_animal):
                            organisms.remove(chosen_animal) # Remove dead animal
                animal_health_history[organism.name].append(organism.health)
        print(organism)

# Plotting the health history
plt.figure(figsize=(10, 6))
for name, health_values in plant_health_history.items():
    plt.plot(health_values, label=f"{name} Health")

for name, health_values in animal_health_history.items():
    plt.plot(health_values, label=f"{name} Health")

plt.xlabel("Simulation Step")
plt.ylabel("Health")
plt.title("Organism Health Over Time")
plt.legend()
plt.grid(True)
plt.show()