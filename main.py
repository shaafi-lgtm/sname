
from kivy.app import App
from kivy.uix.widget import Widget
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.clock import Clock
from kivy.graphics import Color, Rectangle
from kivy.core.window import Window
from random import randint

class SnakeGame(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.snake = [(5, 5), (4, 5), (3, 5)]
        self.direction = (1, 0)
        self.food = (10, 10)
        self.over = False
        self.cell = 25
        self.score = 0

        self.info = Label(text="Score: 0", size_hint=(1, None),
                          height=45, pos_hint={"top": 1})
        self.add_widget(self.info)

        controls = [
            ("UP", (0, 1), 0.72, 0.13),
            ("DOWN", (0, -1), 0.72, 0.01),
            ("LEFT", (-1, 0), 0.61, 0.07),
            ("RIGHT", (1, 0), 0.83, 0.07)
        ]

        for name, direction, x, y in controls:
            btn = Button(text=name, size_hint=(0.16, 0.09),
                         pos_hint={"x": x, "y": y})
            btn.bind(on_press=lambda b, d=direction: self.turn(d))
            self.add_widget(btn)

        Clock.schedule_interval(self.update, 0.16)

    def turn(self, d):
        if (d[0] != -self.direction[0] or
                d[1] != -self.direction[1]):
            self.direction = d

    def update(self, dt):
        if self.over:
            return

        w = max(1, int(self.width / self.cell))
        h = max(1, int((self.height - 150) / self.cell))

        head = self.snake[0]
        new = (head[0] + self.direction[0],
               head[1] + self.direction[1])

        if (new[0] < 0 or new[0] >= w or
                new[1] < 0 or new[1] >= h or
                new in self.snake[:-1]):
            self.over = True
            self.info.text = "GAME OVER - Score: " + str(self.score)
            return

        self.snake.insert(0, new)

        if new == self.food:
            self.score += 1
            self.info.text = "Score: " + str(self.score)
            self.food = (randint(1, max(1, w-2)),
                         randint(1, max(1, h-2)))
        else:
            self.snake.pop()

        self.draw_game()

    def draw_game(self):
        self.canvas.clear()
        with self.canvas:
            Color(0.03, 0.03, 0.03, 1)
            Rectangle(pos=self.pos, size=self.size)

            for x, y in self.snake:
                Color(0.1, 0.9, 0.2, 1)
                Rectangle(pos=(x*self.cell, y*self.cell+130),
                          size=(self.cell-2, self.cell-2))

            Color(1, 0.1, 0.1, 1)
            Rectangle(pos=(self.food[0]*self.cell,
                           self.food[1]*self.cell+130),
                      size=(self.cell-2, self.cell-2))

class SnakeApp(App):
    def build(self):
        Window.fullscreen = "auto"
        return SnakeGame()

SnakeApp().run()
