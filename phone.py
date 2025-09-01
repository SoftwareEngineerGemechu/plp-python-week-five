# Base class
class Smartphone:
    def __init__(self, brand, model, storage, battery):
        self.brand = brand
        self.model = model
        self.storage = storage  # in GB
        self.battery = battery  # in mAh

    def make_call(self, number):
        print(f"{self.model} is calling {number}... 📞")

    def take_photo(self):
        print(f"{self.model} took a photo! 📸")

# Subclass to demonstrate inheritance
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, battery, gpu):
        super().__init__(brand, model, storage, battery)
        self.gpu = gpu

    def play_game(self, game):
        print(f"Playing {game} on {self.model} with GPU {self.gpu} 🎮")

# Create objects
phone1 = Smartphone("Apple", "iPhone 15", 256, 3500)
phone2 = GamingPhone("Asus", "ROG Phone 7", 512, 6000, "Adreno 730")

# Test methods
phone1.make_call("123-456-7890")
phone1.take_photo()

phone2.make_call("987-654-3210")
phone2.play_game("Genshin Impact")
