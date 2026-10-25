# Parent class
class Animal:
  def __init__ (self,name,colour): # Initialise different attributes
    self.name = name
    self.colour = colour

  def callIntro(self): # Prints attributes of the class
    print("Name: " + self.name)
    print("Colour: "+self.colour)

# Child class
class Dog(Animal): 
  def __init__(self,name,colour,breed): #Initialise different attributes with super()
    super().__init__(name,colour)
    self.breed = breed

  def callIntro(self): # Overrides callIntro method of Parent class
    super().callIntro()
    print("Breed: " + self.breed)
    
 

# Create object of Dog class and calls method
dog1 = Dog("John","black","Golden Retriever")
dog1.callIntro()