class Player:
  def __init__(self,name):
    self.name = name
    self.score = 0

  def add_points(self,points):
     self.score += points

p = Player("Alex")
p.add_points(20)
print(p.score)