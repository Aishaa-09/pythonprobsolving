# - Hiding internal implementation
# - but showing only the necessary features.

from abc import ABC, abstractmethod

class Vehicle(ABC):
    @abstractmethod 
    def start(self):
        pass
class Car(Vehicle):
    def start(self):
     print("Vehicle is car11")

C=Car()
C.start()