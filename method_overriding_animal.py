class Dog(Animal):
    def sounds(self):
        print("bark")
class lion(Animal):
    def sounds(self):
        print("roar")

L1= lion()
L1.sounds()
D=Dog()
D.sounds()