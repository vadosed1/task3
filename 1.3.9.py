#Варіант 9
class Transport:
    def move(self):
        return "Moving"


class Bicycle(Transport):
    def move(self):
        return "Cycling"


class Airplane(Transport):
    def move(self):
        return "Flying"

transports = [Transport(), Bicycle(), Airplane()]

for transport in transports:
    print(transport.move())