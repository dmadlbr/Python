from abc import ABC,abstractmethod
class Vehicle(ABC): #abstract class
    @abstractmethod
    def start(self): #abstract method
        pass
    
    def stop(self): #concrete method
        print('Vehicle stops')
 