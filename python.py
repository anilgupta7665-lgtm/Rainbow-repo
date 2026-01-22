# for i in range(2,5):
#     print("-----------------------")
#     for j in range(1,11):
#         #print(f"{i} *  {j} = {i * j}")
        
# class student:
#      def __init__(self,name,age):
#         self.name=name
#         self.age=age
      

# s1= student('Anil',28)
# print(s1.name)


# class Car():
#     def __init__(self,brand,model,year):
#         self.brand=brand
#         self.model=model
#         self.year=year
#     def display_info(self):
#         print('f {self.year} {self.model} {self.brand}')

# c1 = Car("TATA", 'Nexon FaceLift',2026)
# print(c1.brand)


# class Person:
#         def __init__(self,fname,lname):
#                 self.fname=fname
#                 self.lname=lname
#         def printmethod(self):
#               print(self.fname +' '+self.lname )
              
# class Student(Person):
#         x= Person('Ajay','Gupta')
#         x.printmethod()

#Polymorphism

# class Animal():
#         def sound(self):
#                 pass

# class Dog(Animal):
#         def sound(self):
#                 print('Bark Bark......')
# class Cat(Animal):
#         def sound(self):
#                 print('Meow Meow..........')   
# d=Dog()
# c=Cat()
# A=Animal()

# d.sound()

#Encapsulation

class Person:
      def __init__(self,name,age,gender):
        self.name=name
        self.age=age
        self.__gender=gender
     
      @property
      def gender(self):
          return self.__gender
      @gender.setter
      def gender(self,value):
        self.__gender = value

   
p1= Person('Ajay',30,'Male')
p1.gender='Male'
print(p1.gender) 


      






         
