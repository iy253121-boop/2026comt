import turtle

t = turtle.Turtle()
t.shape("turtle")
t.pensize(5)
t.speed(0)

def move(x, y):
    t.pu()
    t.goto(x, y)
    t.pd()
    t.seth(0)

def triangle(c):
    t.color(c)
    t.begin_fill()
    for _ in range(3):
        t.forward(100)
        t.left(120)
    t.end_fill()

def rect(width, height, c):
    t.color(c)
    t.begin_fill()
    for _ in range(2):
        t.forward(width)
        t.left(90)
        t.forward(height)
        t.left(90)
    t.end_fill()

def cir(c):
    t.color(c)
    t.begin_fill()
    t.circle(50)
    t.end_fill()

def star(c):
    t.color(c)
    t.begin_fill()
    for _ in range(5):
        t.forward(30)
        t.right(144)
    t.end_fill()

# --- 기존 풍경 ---
move(0, 0)
rect(100, 100, 'red')
move(0, 100)
triangle('green')

move(-200, 0)
rect(100, 100, 'red')
move(-200, 100)
triangle('green')

move(-300, 0)
rect(50, 200, 'brown')
move(-325, 150)
triangle('green')
move(-325, 200)
triangle('green')

move(150, 0)
rect(50, 200, 'brown')
move(125, 150)
triangle('green')
move(125, 200)
triangle('green')

move(-50, 300)
cir('yellow')
move(-75, 250)
star('yellow')
move(-150, 275)
star('yellow')

H = 48
W = 28
GAP = 12

def draw_M(x, y):
    move(x, y)
    t.goto(x, y + H)
    t.goto(x + W / 2, y + H / 2)
    t.goto(x + W, y + H)
    t.goto(x + W, y)

def draw_E(x, y):
    move(x + W, y + H)
    t.goto(x, y + H)
    t.goto(x, y)
    t.goto(x + W, y)
    move(x, y + H / 2)
    t.goto(x + W * 0.8, y + H / 2)

def draw_R(x, y):
    move(x, y)
    t.goto(x, y + H)
    t.goto(x + W, y + H)
    t.goto(x + W, y + H / 2)
    t.goto(x, y + H / 2)
    t.goto(x + W, y)

def draw_Y(x, y):
    move(x, y + H)
    t.goto(x + W / 2, y + H / 2)
    t.goto(x + W, y + H)
    move(x + W / 2, y + H / 2)
    t.goto(x + W / 2, y)

def draw_X(x, y):
    move(x, y + H)
    t.goto(x + W, y)
    move(x + W, y + H)
    t.goto(x, y)

def draw_dash(x, y):
    move(x + 4, y + H / 2)
    t.goto(x + W - 4, y + H / 2)

def draw_A(x, y):
    move(x, y)
    t.goto(x + W / 2, y + H)
    t.goto(x + W, y)
    move(x + W * 0.2, y + H * 0.4)
    t.goto(x + W * 0.8, y + H * 0.4)

def draw_S(x, y):
    move(x + W, y + H)
    t.goto(x, y + H)
    t.goto(x, y + H / 2)
    t.goto(x + W, y + H / 2)
    t.goto(x + W, y)
    t.goto(x, y)

draw_map = {
    'M': draw_M, 'E': draw_E, 'R': draw_R,
    'Y': draw_Y, 'X': draw_X, '-': draw_dash,
    'A': draw_A, 'S': draw_S
}

word = "MERRY X-MAS"
start_x = -(len(word) * (W + GAP) - GAP) / 2
text_y = -115

t.pensize(5)
for i, ch in enumerate(word):
    if ch == ' ':
        continue
    t.color('red' if i < 5 else 'darkgreen')
    draw_map[ch](start_x + i * (W + GAP), text_y)

t.hideturtle()
turtle.done()
