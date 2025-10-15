class dog:
    species = "animal"
    def __init__(self, height, name, breed, colour):
        self.height = height
        self.name = name
        self.breed = breed
        self.colour = colour
a = dog(12, "Buddy", "Australian Shepherd", "Calico")
b = dog(15, "Jenna", "Golden Retriever", "Yellow")
print("DOG 1 DETAILS: Name = {}, Species = {}, Height = {}, Colour = {}".format(a.name, a.species, a.height, a.colour))
print("DOG 2 DETAILS: Name = {}, Species = {}, Height = {}, Colour = {}".format(b.name, b.species, b.height, b.colour))



        