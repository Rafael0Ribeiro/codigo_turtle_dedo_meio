import turtle as t

# Configurações iniciais
t.colormode(255)
t.bgcolor("black")

hand = t.Turtle()
hand.hideturtle()
hand.speed(0)
hand.pensize(3)

COR_CONTOUR = (230, 180, 140)
COR_PELE = (255, 224, 189)

def rounded_rect(x, y, w, h, r):
    """
    Desenha um retângulo de cantos arredondados.
    x, y = canto inferior esquerdo
    w = largura
    h = altura
    r = raio da curva dos cantos
    """
    hand.penup()
    hand.goto(x, y)
    hand.setheading(0)
    hand.pendown()

    for _ in range(2):
        hand.forward(w - 2 * r)
        hand.circle(r, 90)
        hand.forward(h - 2 * r)
        hand.circle(r, 90)

# Desenha a palma
hand.color(COR_CONTOUR, COR_PELE)
hand.begin_fill()
rounded_rect(-60, -100, 120, 120, 30)
hand.end_fill()

# Desenha os quatro dedos (indicador ao mindinho)
n_dedos = 4
larg_dedo = 22
alt_dedo = 80
alt_dedo_meio = 100
espaco = 28
y_dedo = -38
y_dedo_meio = 16
x_inicio = -75

for i in range(n_dedos):
    x = x_inicio + i * espaco
    hand.begin_fill()
    if i != 1:
        rounded_rect(x, y_dedo, larg_dedo, alt_dedo, 10)
    else:
        rounded_rect(x, y_dedo_meio, larg_dedo, alt_dedo_meio, 10)
    hand.end_fill()

# Desenha o polegar (forma simples, arredondada)
hand.penup()
hand.goto(-65, -40)
hand.setheading(150)
hand.pendown()
hand.begin_fill()
hand.circle(30, 200)
hand.setheading(300)
hand.circle(10, 140)
hand.end_fill()

t.done()



