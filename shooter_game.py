from pygame import *
from random import randint
from time import time as timer

image_hero = "rocket.png"
image_enemy = "ufo.png"
image_bullet = "bullet.png"
image_asteroid= "asteroid.png"


#music
mixer.init()
mixer.music.load('space.ogg')
mixer.music.play()
fire_sound = mixer.Sound("fire.ogg")
#window
win_width = 700
win_height = 500
window = display.set_mode((win_width, win_height))
display.set_caption('Shooter')

score = 0
lost = 0
max_lost = 10
life = 3

font.init()
font2 = font.Font(None, 36)
font1 = font.Font(None, 80)
win = font1.render('YOU WIN', True, (0, 255, 0))
lose = font1.render('YOU LOSE', True, (255, 0, 0))

#background 
background = transform.scale(image.load('galaxy2.jpg'), (win_width, win_height))

class Gamesprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, size_x, size_y ,player_speed):
        sprite.Sprite.__init__(self)
        self.image = transform.scale(image.load(player_image), (size_x,size_y))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(Gamesprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K_RIGHT] and self.rect.x < win_width-50:
            self.rect.x += self.speed

    def fire(self):
        bullet = Bullet(image_bullet, self.rect.centerx, self.rect.top, 15, 20, -15)
        bullets.add(bullet)

class Enemy(Gamesprite):
    def update(self):
        self.rect.y += self.speed
        global lost
        if self.rect.y > win_height:
            self.rect.x = randint(80, win_width - 80)
            self.rect.y = 0
            lost = lost + 1

class Bullet(Gamesprite):
    def update(self):
        self.rect.y += self.speed
        if self.rect.y < 0:
            self.kill()

ship = Player(image_hero, 5, win_height - 100, 80, 100, 10)

asteroids = sprite.Group()
for i in range(1,3):
    asteroid = Enemy(image_asteroid, randint(80, win_width - 80), -40, 80, 50, randint(1, 5))
    asteroids.add(asteroid)

monsters = sprite.Group()
for i in range(1, 6):
    monster = Enemy(image_enemy, randint(80, win_width - 80), -40, 80, 50, randint(1, 5))
    monsters.add(monster)

bullets = sprite.Group()


finish = False
rel_time = False
num_fire = 0
run = True
while run:
    for e in event.get(): 
        if e.type == QUIT:
            run = False
        
        elif e.type == KEYDOWN:
            if e.key ==  K_SPACE:
                if num_fire < 5 and rel_time == False:
                    ship.fire()
                    fire_sound.play
                    num_fire += 1

                if num_fire >= 5 and rel_time == False:
                    rel_time = True
                    last_time = timer()

    
    if not finish:

        window.blit(background, (0,0))
        text = font2.render("Score: " + str(score), 1, (255, 255, 255))
        window.blit(text, (10, 20))
        text_lose = font2.render("Missed: " + str(lost), 1, (255, 255, 255))
        window.blit(text_lose, (10, 50))

        ship.update()
        monsters.update()
        bullets.update()
        asteroids.update()

        ship.reset()
        monsters.draw(window)
        bullets.draw(window)
        asteroids.draw(window)

        collides = sprite.groupcollide(monsters, bullets, True, True)
        for c in collides:
            score += 1
            monster = Enemy(image_enemy, randint(80, win_width-80), -40, 80, 50, randint(1, 5))
            monsters.add(monster)

            if sprite.spritecollide(ship, asteroids, True) or sprite.spritecollide(ship, monsters, True):
                life -= 1


        if life == 0 or lost >= 3:
            finish = True
            window.blit(lose, (200, 200))

        if score >= 10:
            finish = True
            window.blit(win, (200, 200))

        if rel_time == True:
            now_time = timer()

            if now_time - last_time < 3:
                reload = font2.render('wait, reload...', 1, (150, 0, 0))
                window.blit(reload, (260, 450))

            else:
                num_fire = 0
                rel_time = False
        
        text_life = font1.render(str(life), 1, (0, 150, 0))
        window.blit(text_life, (650, 10 ))
        display.update()
    time.delay(50)  


