class Wallet:
      
        def __init__(self, owner):
                self.balance=0
                self.owner= owner
        def __str__(self):
               return f"{self.owner}: {self.balance}"

        
        def add(self, amount):
                self.balance= amount + self.balance

        def has_enough(self, amount):
                return  self.balance >= amount
        
        def spend(self, amount):
            if self.has_enough(amount):
                    self.balance = self.balance - amount
            else:
                print("not enough")


w = Wallet("Sara")
w.add(100)
w.spend(30)
print(w)
w.spend(500)