# from turtle import Turtle, Screen
# timmy = Turtle()
# timmy.shape("turtle")
# timmy.color("blue")
# timmy.forward(100)
# my_screen = Screen()
# print(my_screen.canvheight)
# print(timmy)
# my_screen.exitonclick()

from prettytable import PrettyTable
table = PrettyTable()
table.add_column("Pokemon Name", ["Pikachu", "Squirtle", "Charmander"])
table.add_column("Type", ["Eletric", "Water", "Fire"])
table.add_row(["Therm", "Fire"])
print(table)["City name", "Area", "Population", "Annual Rainfall"]