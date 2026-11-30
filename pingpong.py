from pygame import *

class GameSprite(sprite.Sprite):
    def __init__(self, player_img, player_x, player_y, player_speed, player_w, player_h):
        super().__init__()
        self.image = transform.scale(image.load(player_img),(player_w, player_h))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update_r(self):
        keys = key.get_pressed()
        if keys[K_UP] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[K_DOWN] and self.rect.y < 420:
            self.rect.y += self.speed
        
    def update_l(self):
        keys = key.get_pressed()
        if keys[K_w] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[K_s] and self.rect.y < 420:
            self.rect.y += self.speed

back = (200, 255, 255)
win_w = 600
win_h = 500
window = display.set_mode((win_w, win_h))
window.fill(back)

game = True
finish = False
clock = time.Clock()
fps = 60

rocket1 = Player('wall.jpg', 30, 200, 4, 50, 150)
rocket2 = Player('wall.jpg', 520, 200, 4, 50, 150)
ball = GameSprite('ball.png', 200, 200, 4, 50, 50)

font.init()
font = font.Font(None, 45)
lose_r = font.render('Правый игрок проиграл!', True, (180, 0, 0))
lose_l = font.render('Левый игрок проиграл!', True, (180, 0, 0))

mixer.init()
mixer.music.load('весёлая-фоновая-музыка.ogg')
mixer.music.play()

speed_x = 3
speed_y = 3
while game:
    for e in event.get():
        if e.type == QUIT:
            game = False
    if finish != True:
        window.fill(back)
        rocket1.update_l()
        rocket2.update_r()
        ball.rect.x += speed_x
        ball.rect.y += speed_y

        if sprite.collide_rect(rocket1, ball) or sprite.collide_rect(rocket2, ball):
            speed_x *= -1
            speed_y *= -1

        if ball.rect.y > 450 or ball.rect.x < 0:
            speed_y *= -1

        if ball.rect.x < 0:
            finish = True
            window.blit(lose_l, (200, 200))
            game_over = True
        if ball.rect.x > 600:
            finish = True
            window.blit(lose_r, (200, 200))
            game_over = True

        rocket1.reset()
        rocket2.reset()
        ball.reset()
    display.update()
    clock.tick(fps)