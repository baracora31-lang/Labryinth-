from pygame import *

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, player_speed):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (65, 65))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K_RIGHT] and self.rect.x < win_width - 80:
            self.rect.x += self.speed
        if keys[K_UP] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[K_DOWN] and self.rect.y < win_height - 80: 
            self.rect.y += self.speed

class Enemy(GameSprite):
    direction = 'left'
    def update(self):
        if self.rect.x <= 470:
            self.direction = 'right'
        if self.rect.x >= win_width - 85:
            self.direction = 'left'
        
        if self.direction == 'left':
            self.rect.x -= self.speed
        else:
            self.rect.x += self.speed

class Wall(sprite.Sprite):
    def __init__(self, color_1, color_2, color_3, wall_width, wall_height, wall_x, wall_y):
        super().__init__()
        self.image = Surface((wall_width, wall_height))
        self.image.fill((color_1, color_2, color_3))
        self.rect = self.image.get_rect()
        self.rect.x = wall_x
        self.rect.y = wall_y

    def draw_wall(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

win_width = 700
win_height = 500
window = display.set_mode((win_width, win_height))
display.set_caption('The Great Mizzshaper')
background = transform.scale(image.load('background.jpg'), (win_width, win_height))

player = Player('hero.png', 5, win_height - 80, 4)
enemy = Enemy('cyborg.png', win_width - 80, 280, 3)
target = GameSprite('treasure.png', win_width - 120, win_height - 80, 0)

w1 = Wall(154, 205, 50, 10, 350, 100, 100)
w2 = Wall(154, 205, 50, 10, 350, 300, 10)
w3 = Wall(154, 205, 50, 200, 10, 100, 450)

game = True
finish = False
clock = time.Clock()
FPS = 60

font.init()
f = font.Font(None, 70)
win_text = f.render('!!DU GEWINNS!!', True, (0, 255, 0))
lose_text = f.render('Skill issue 🥀', True, (255, 0, 0))

# Sounds
mixer.init()
# mixer.music.load('jungles.ogg') # Ensure these files exist
# mixer.music.play()
# kick = mixer.Sound('kick.ogg')
# happy = mixer.Sound('happy.ogg')

while game:
    for e in event.get():
        if e.type == QUIT:
            game = False
    
    if not finish:
        window.blit(background, (0, 0))
        
        player.update()
        enemy.update()
        
        player.reset()
        enemy.reset()
        target.reset()

        w1.draw_wall()
        w2.draw_wall()
        w3.draw_wall()

        # Collisions
        if sprite.collide_rect(player, enemy) or sprite.collide_rect(player, w1) or \
           sprite.collide_rect(player, w2) or sprite.collide_rect(player, w3):
            finish = True
            window.blit(lose_text, (200, 200))
            # kick.play() 

        if sprite.collide_rect(player, target):
            finish = True
            window.blit(win_text, (200, 200))
            # happy.play() 

    display.update()
    clock.tick(FPS)