#Создай собственный Шутер!

from pygame import *
from random import *
import time as t

win_width = 700
win_height = 500

FPS = 120


lost = 0
kills = 0
lives = 3

clock = time.Clock()
window = display.set_mode((win_width, win_height))
display.set_caption("Shooter")
background = transform.scale(image.load("galaxy.jpg"), (win_width, win_height))

bullets = sprite.Group()


class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, width, height, player_speed, file_name):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (width, height))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
        self.width = width
        self.height = height
        self.file_name = file_name
    
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Bullet(GameSprite):

    def update(self):
        self.rect.y -= self.speed
        if self.rect.y <= 0:
            pass
            
    

class Player(GameSprite):

    def moving(self):
        keys = key.get_pressed()
        if keys[K_a] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K_d] and self.rect.x < 595:
            self.rect.x += self.speed

    def shoot(self):
        bullet = Bullet("bullet.png", self.rect.centerx, self.rect.top, 15, 20, 3, "bullet.png")
        bullets.add(bullet)
        

class Enemy(GameSprite):

    def update(self):
        self.rect.y += self.speed
        global lost
        if self.file_name == "ufo.png":
            if self.rect.y >= 500:
                self.rect.y = randint(0, 100)
                self.rect.x = randint(50,650)
                global lost
                lost += 1
            



font.init()

font1 = font.Font(None, 70)
font2 = font.Font(None, 36)



monsters = sprite.Group()
asteroids = sprite.Group()
ship = Player("rocket.png", 325, 400, 65, 100, 10, "rocket.png")

for i in range(5):
    monster = Enemy("ufo.png", randint(50,650), 0, 100, 50, randint(1, 2), "ufo.png")
    monsters.add(monster)

for i in range(2):
    asteroid = Enemy("asteroid.png", randint(50,650), 0, 50, 50, randint(1,2), "asteroid.png")
    asteroids.add(asteroid)

mixer.init()
mixer.music.load("space.ogg")
mixer.music.play()
fire = mixer.Sound("fire.ogg")

game = True
finish = False

color_live = (255, 255, 255)

bullets_num = 0
reloading = False


while game:

    if finish != True:
        window.blit(background, (0,0))
        ship.reset()
        ship.moving()
        monsters.draw(window)
        monsters.update()
        bullets.update()
        bullets.draw(window)
        asteroids.draw(window)
        asteroids.update()

        text_lose = font2.render("Пропущено:" + str(lost), 1, (255, 255, 255))
        window.blit(text_lose, (0,50))


        text_lives = font2.render(str(lives), 1, color_live)
        window.blit(text_lives, (650,50))


        if reloading == True:
            now = t.time()
            if now - rel_start <3:
                reloadt = font2.render("Wait, reload...", 1, (150,0,0))
                window.blit(reloadt, (260,460))
            else:
                bullets_num = 0
                reloading = False

        if lives == 2:
            color_live = (255, 200, 0)
        elif lives == 1:
            color_live = (255, 0, 0)

        sprites_list = sprite.groupcollide(monsters, bullets, True, True)
        spriteslist = sprite.groupcollide(asteroids, bullets, False, True)
        for sprites in sprites_list:
            kills += 1
            monster = Enemy("ufo.png", randint(50,650), 0, 100, 50, randint(1, 2), "ufo.png")
            monsters.add(monster)
        text_kills = font2.render("Счёт:" + str(kills), 1, (255, 255, 255))
        window.blit(text_kills, (0,20))
            
        if kills >= 10:
            text_win = font1.render("ПОБЕДА!", 1, (255, 255, 255) )
            window.blit(text_win, (250,350))
            finish = True
        
        if sprite.spritecollide(ship, monsters, False) or sprite.spritecollide(ship, asteroids, False):
            sprite.spritecollide(ship, monsters, True)
            sprite.spritecollide(ship, asteroids, True)
            lives -= 1

        
        if lives <= 0 or lost >= 3:
            lives = 0
            text_loser = font1.render("ПОРАЖЕНИЕ!", 1, (255, 255, 255) )
            window.blit(text_loser, (250,350))
            finish = True
            
        
            




    for e in event.get():
        if e.type == QUIT:
            game = False
        if e.type == KEYDOWN and e.key == K_SPACE:
            if bullets_num < 5 and reloading == False:
                ship.shoot()
                fire.play()
                bullets_num += 1
            if bullets_num >= 5 and reloading == False:
                reloading = True
                rel_start = t.time()


    clock.tick(FPS)
    display.update()