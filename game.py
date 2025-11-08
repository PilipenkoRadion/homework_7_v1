from random import randint
import turtle
class Point():
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def __str__(self):
        return f"({self.x}, {self.y})"
    def falls_in_rectangle(self, lowleft, upright):
        return  lowleft.x < self.x < upright.x and lowleft.y < self.y < upright.y 
class Rectangle:
    def __init__(self, lowleft: Point, upright: Point):
        self.lowleft_point = lowleft
        self.upright_point = upright
def draw_with_turtle(lowleft, upright, points_with_colors):
    turtle.clearscreen()
    t = turtle.Turtle()
    t.speed(0)
    t.hideturtle()
    t.penup()
    t.goto(lowleft.x * 20, lowleft.y * 20)
    t.pendown()
    t.goto(upright.x * 20, lowleft.y * 20)
    t.goto(upright.x * 20, upright.y * 20)
    t.goto(lowleft.x * 20, upright.y * 20)
    t.goto(lowleft.x * 20, lowleft.y * 20)
    t.penup()
    for point, color in points_with_colors:
        t.goto(point.x * 20, point.y * 20)
        t.dot(12, color)


# user_point_1 = Point(3, 9)
# print(user_point_1.x)
# print(user_point_1.y)
# print("point", user_point_1)
print("Добро пожаловать в игру прямоугольник")
print("Легкий 1.\n2 Средний\n3 Сложный")
level = int(input("Выберите уровень: "))
if level == 1:
    min_low, max_low = 0, 5
    min_high, max_high = 8, 15
elif level == 2:
    min_low, max_low = 0, 5
    min_high, max_high = 6, 10
elif level == 3:
    min_low, max_low = 0, 5
    min_high, max_high = 9, 11
else:
    print("Выберите уровень")
players_count = int(input("Введите количесвтво игроков: "))
players = [input(f"Имя игрока {i+1} ") for i in range(players_count)]

scores = {name: 0 for name in players}
history = {name: [] for name in players}

rounds = int(input("Введите количество раундов: "))
x1, y1 = randint(min_low, max_low), randint(min_low, max_low)
x2, y2 = randint(min_high, max_high), randint(min_high, max_high)
rec_point_lowleft = Point(min(x1, x2), min(y1, y2))
rec_point_upright = Point(max(x1, x2), max(y1, y2))
print(f"\nПрямоугольник ({rec_point_lowleft}) — ({rec_point_upright})")
rectangle = Rectangle(lowleft=rec_point_lowleft, upright=rec_point_upright)

colors = ["red", "blue", "green", "orange", "purple", "black"]
point_with_color = []

for round_number in range(1, rounds + 1):
    print(f"Раунд: {round_number}")
    for name in players:
        print(f"\nХід гравця: {name}")
        x = int(input("Введите координаты точки по x:"))
        y = int(input("Введите координаты точки по y:"))
        user_point_2 = Point(x, y)
        if user_point_2.falls_in_rectangle(rec_point_lowleft, rec_point_upright):
            print(" Попал!")
            scores[name] += 1
            result = "Попал"
            color = "green"
        else:
            print("Промах")
            result = "Промах"
            color = "red"
        history[name].append((x, y, result))
        point_with_color.append((user_point_2, color))
        draw_with_turtle(rec_point_lowleft, rec_point_upright, point_with_color)


print("Підсумковий результат")
winner = max(scores, key=scores.get)
print(f"Победитель {winner} {scores[winner]} баллів")
if user_point_2.falls_in_rectangle(rec_point_lowleft, rec_point_upright):
    print("Точка находиться в середине прямоугольника ты попал!")
    scores[name] += 1
    print(f"Количество ваших баллов: {scores[name]}")
else:
    print("Точка находиться за прямоугольником ты не попал, попробуй ещё раз!")


print("Історія спроб")
for name, attempts in history.items():
    print(f"\n Гравець {name}:")
    for x, y, result in attempts:
        print(f"Точка ({x} {y}) -- {result}")
turtle.done()

# x1, y1 = randint(min_low, max_low), randint(min_low, max_low)
# x2, y2 = randint(min_high, max_high), randint(min_high, max_high)
# rec_point_lowleft = Point(min(x1, x2), min(y1, y2))
# rec_point_upright = Point(max(x1, x2), max(y1, y2))
# rectangle = Rectangle(lowleft=rec_point_lowleft, upright=rec_point_upright)
# print(f"Прямоугольник, уровень сложности {level}")
# print("Левая нижняя точка", rec_point_lowleft)
# print("Правая верхняя точка", rec_point_upright)


# for round in range(1,6):
#     print(f"\nРаунд номер: {round}")
#     x = int(input("Введите координаты точки по x:"))
#     y = int(input("Введите координаты точки по y:"))
#     user_point_3 = Point(x, y)
#     color = colors[round % len(colors)]
#     point_with_color.append((user_point_3, color))
#     draw_with_turtle(rec_point_lowleft, rec_point_upright, point_with_color)
#     user_point_2 = Point(x, y)
#     print("Точка:", user_point_2)
#     if user_point_2.falls_in_rectangle(rec_point_lowleft, rec_point_upright):
#         print("Точка находиться в середине прямоугольника ты попал!")
#         scores[name] += 1
#         history[name].append((x, y, "Попал"))
#         print(f"Количество ваших баллов {save_point}")
#     else:
#         print("Точка находиться за прямоугольником ты не попал, попробуй ещё раз!")
#         history[name].append((x, y, "Промах"))
