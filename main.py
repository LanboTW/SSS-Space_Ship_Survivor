import pygame
import random
import os
#sprite
#initalize game and create window
pygame.init()
pygame.mixer.init()

White=   (255,255,255)
Black=(0,0,0)
Green = (0,255,0)
Red=(255,0,0)
Yellow=(255,255,0)

window_width = 500
window_height= 600
icon= "all/img/icon.png"
pygame.display.set_caption("Space Ship Survivor")
pygame.display.set_icon(pygame.image.load(icon))
screen = pygame.display.set_mode((window_width,window_height))

#loading game images
background_img = pygame.image.load(os.path.join("all","img","background.png")).convert()
player_img = pygame.image.load(os.path.join("all","img","player.png")).convert()
player_mini_img = pygame.transform.scale(player_img,(25,19))
player_mini_img.set_colorkey(Black)
# rock_img = pygame.image.load(os.path.join("all","img","rock.png")).convert()
bullet_img = pygame.image.load(os.path.join("all","img","bullet.png")).convert()
rock_imgs = []
for i in range(7):
    rock_imgs.append(pygame.image.load(os.path.join("all","img",f"rock{i}.png")).convert())
expl_anim = {}
expl_anim["lg"] = []
expl_anim['sm'] = []
expl_anim['player']=[]
for i in range(9):
    expl_img = (pygame.image.load(os.path.join("all","img",f"expl{i}.png")).convert())
    expl_img.set_colorkey(Black)
    expl_anim['lg'].append(pygame.transform.scale(expl_img,(75,75)))
    expl_anim['sm'].append(pygame.transform.scale(expl_img,(30,30)))
for i in range(9):
    player_expl_img = (pygame.image.load(os.path.join('all','img',f'player_expl{i}.png')))
    player_expl_img.set_colorkey(Black)
    expl_anim['player'].append(player_expl_img)
power_imgs = {}
power_imgs['shield'] = pygame.image.load(os.path.join("all","img","shield.png")).convert()
power_imgs['gun'] = pygame.image.load(os.path.join("all","img","gun.png")).convert()


#loading sounds
shoot_sound = pygame.mixer.Sound(os.path.join("all","sound","shoot.wav"))
shield_sound = pygame.mixer.Sound(os.path.join("all","sound","pow0.wav"))
gun_sound = pygame.mixer.Sound(os.path.join("all","sound","pow1.wav"))
expl_sound = [pygame.mixer.Sound(os.path.join("all","sound","expl0.wav")),\
              pygame.mixer.Sound(os.path.join("all","sound","expl1.wav"))]
die_sound = pygame.mixer.Sound(os.path.join('all','sound','rumble.ogg'))
pygame.mixer.music.load(os.path.join("all","sound","background.ogg"))



font_name = os.path.join("all","font.ttf")
def draw_text(surf,text,size,x,y):
    font = pygame.font.Font(font_name,size)
    text_surface = font.render(text,True,White)
    text_rect = text_surface.get_rect()
    text_rect.centerx = x
    text_rect.top = y
    surf.blit(text_surface,text_rect)



clock = pygame.time.Clock()
game_fps=60




class Player(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.transform.scale(player_img,(50,38))
        self.image.set_colorkey(Black)
        self.rect = self.image.get_rect()
        self.radius = 20
        #pygame.draw.circle(self.image,Yellow,self.rect.center,self.radius)
        self.rect.centerx = window_width/2
        self.rect.bottom = window_height -10
        self.speedx = 5
        self.health = 100
        self.lives = 3
        self.hidden = False
        self.hide_time = 0
        self.gun = 1
        self.gun_time =0


    def update(self):
        now = pygame.time.get_ticks()
        if self.gun>1 and now - self.gun_time >5000:
            self.gun-=1
            self.gun_time = now
            if self.gun >3:
                self.gun = 3

        if self.hidden and now - self.hide_time >1000:
            self.hidden = False
            self.rect.centerx = window_width/2
            self.rect.bottom = window_height -10
            return

        key_pressed = pygame.key.get_pressed()
        if key_pressed[pygame.K_RIGHT]:
            self.rect.x +=self.speedx
        if key_pressed[pygame.K_LEFT]:
            self.rect.x -=self.speedx   
        if key_pressed[pygame.K_UP]:
            self.rect.y -=self.speedx
        if key_pressed[pygame.K_DOWN]:
            self.rect.y +=self.speedx
        
        if self.rect.right > window_width:
            self.rect.right = window_width
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.top<0:
            self.rect.top=0
        #if self.rect.bottom > window_height:
            #self.rect.bottom = window_height

        # self.rect.x +=2
        # if self.rect.left > window_width:
        #     self.rect.right = 0

    def shoot(self):
        if self.hidden: #or 把下面包進if
            return
        if self.gun == 1:
            bullet = Bullet(self.rect.centerx,self.rect.top)
            all_sprites.add(bullet)
            bullet.add(bullets)
            shoot_sound.play()
        elif self.gun ==2:
            bullet = Bullet(self.rect.centerx,self.rect.top)
            bulletL = Bullet(self.rect.left,self.rect.top)
            all_sprites.add(bullet)
            bullet.add(bullets)
            all_sprites.add(bulletL)
            bulletL.add(bullets)
            shoot_sound.play()
        elif self.gun >=2:
            bullet = Bullet(self.rect.centerx,self.rect.top)
            bulletL = Bullet(self.rect.left,self.rect.centery)
            bulletR = Bullet(self.rect.right,self.rect.centery)
            all_sprites.add(bullet)
            all_sprites.add(bulletL)
            all_sprites.add(bulletR)
            bullet.add(bullets)
            bulletL.add(bullets)
            bulletR.add(bullets)
            shoot_sound.play()
            

    def hide(self):
        self.hidden = True
        self.hide_time = pygame.time.get_ticks()
        self.rect.center = (window_width/2,window_height+500)

    def gunup(self):
        self.gun+=1
        self.gun_time = pygame.time.get_ticks()

    

class Rock(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.image_ori = random.choice(rock_imgs)
        self.image_ori.set_colorkey(Black)
        self.image = self.image_ori.copy()
        self.rect = self.image.get_rect()
        self.radius = int(self.rect.width *0.9/2)
        # pygame.draw.circle(self.image,Red,self.rect.center,self.radius)
        self.rect.x=random.randrange(0,window_width - self.rect.width)
        self.rect.y = random.randrange(-180,-150)
        self.speedy = random.randrange(1,10)
        self.speedx = random.randrange(-3,3)
        self.total_degree = 0
        self.rot_degree = 3
        
    def rotate(self):
        self.total_degree += self.rot_degree
        self.total_degree = self.total_degree % 360
        self.image = pygame.transform.rotate(self.image_ori,self.total_degree)
        center = self.rect.center
        self.rect = self.image.get_rect()
        self.rect.center = center


    def update(self):
        self.rotate()
        self.rect.y +=self.speedy
        self.rect.x +=self.speedx
        if self.rect.top > window_height or self.rect.left > window_width or self.rect.right <0:
            self.rect.x=random.randrange(0,window_width - self.rect.width)
            self.rect.y = random.randrange(-100,-40)
            self.speedy = random.randrange(1,10)
            self.speedx = random.randrange(-3,3)

def new_rock():
    rock = Rock()
    all_sprites.add(rock)
    rocks.add(rock)

def draw_health(surf,hp,x,y):
    if hp<0:
        hp=0
    bar_length = 100
    bar_height = 10
    fill = (hp/100)*bar_length
    outline_rect = pygame.Rect(x,y,bar_length,bar_height) 
    fill_rect = pygame.Rect(x,y,fill,bar_height)
    pygame.draw.rect(surf,Green,fill_rect)
    pygame.draw.rect(surf,White,outline_rect,2)

def draw_lives(surf,lives,img,x,y):
    for i in range(lives):
        img_rect = img.get_rect()
        img_rect.x = x+35*i
        img_rect.y = y
        surf.blit(img,img_rect)

def draw_init():
    screen.blit(background_img,[0,0])
    draw_text(screen,"Space Ship Survivor",40,window_width/2,window_height/4)
    draw_text(screen,"controlpad to control, Space to shoot",28,window_width/2,window_height/2)
    draw_text(screen,"Any key to start!",16,window_width/2,window_height*3/4)
    draw_text(screen,"英文測試版",12,window_width/2,window_height*5/6)
    pygame.display.update()
    waiting = True
    while waiting:
        clock.tick(game_fps)
        #event loop
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return True
            elif event.type == pygame.KEYUP:
                waiting = False
                return False

    

class Bullet(pygame.sprite.Sprite):
    def __init__(self,x,y):
        pygame.sprite.Sprite.__init__(self)
        self.image = bullet_img
        self.image.set_colorkey(Black) 
        self.rect = self.image.get_rect()
        self.rect.centerx = x
        self.rect.bottom = y
        self.speedy = -15
        
    def update(self):
        self.rect.y +=self.speedy
        if self.rect.bottom <0 :
            self.kill()

class Explsion(pygame.sprite.Sprite):
    def __init__(self,center,size):
        pygame.sprite.Sprite.__init__(self)
        self.size = size
        self.image = expl_anim[self.size][0] 
        self.rect = self.image.get_rect()
        self.rect.center = center
        self.frame = 0
        self.last_update = pygame.time.get_ticks()
        self.frame_rate = 50 #control the speed of explosion
        
    def update(self):
        now = pygame.time.get_ticks()
        if now -self.last_update > self.frame_rate:
            self.last_update = now
            self.frame +=1
            if self.frame == len(expl_anim[self.size]):
                self.kill()
            else:
                self.image = expl_anim[self.size][self.frame]
                center = self.rect.center
                self.rect = self.image.get_rect()
                self.rect.center = center

class Power(pygame.sprite.Sprite):
    def __init__(self,center):
        pygame.sprite.Sprite.__init__(self)
        self.type = random.choice(['shield','gun'])
        self.image =power_imgs[self.type]
        self.image.set_colorkey(Black)
        self.rect = self.image.get_rect()
        self.rect.center = center
        self.speedy = 3
        
    def update(self):
        self.rect.y +=self.speedy
        if self.rect.top >window_height :
            self.kill()


pygame.mixer.music.play(-1)
pygame.mixer.music.set_volume(0.05)


#gmme loop
show_init=True
running = True
while running:
    if show_init == True:
        close = draw_init()
        if close :
            break
        draw_init()
        show_init = False
        all_sprites = pygame.sprite.Group()
        rocks = pygame.sprite.Group()
        bullets = pygame.sprite.Group()
        powers = pygame.sprite.Group()

        player=Player()
        all_sprites.add(player)
        for i in range(8):
            new_rock()
        score = 0



    clock.tick(game_fps)
    #event loop
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                player.shoot()
    
    #refresh game
    all_sprites.update()
    #check if bullet hit rock
    hits = pygame.sprite.groupcollide(rocks,bullets,True,True,pygame.sprite.collide_circle)
    for hit in hits:
        random.choice(expl_sound).play()
        score += int(hit.radius)
        expl = Explsion(hit.rect.center,'lg'if hit.radius >30 else 'sm')
        all_sprites.add(expl)
        if random.random()>0.9:
            pow = Power(hit.rect.center)
            all_sprites.add(pow)
            powers.add(pow)
        new_rock()

    hits = pygame.sprite.spritecollide(player,rocks,True,pygame.sprite.collide_circle)
    for hit in hits:
        expl = Explsion(hit.rect.center,'sm')
        all_sprites.add(expl)
        new_rock()
        player.health -=hit.radius
        if player.health <=0 :


            death_expl = Explsion(player.rect.center,'player')
            all_sprites.add(death_expl)
            die_sound.play()
            player.lives -=1
            player.health = 100
            player.hide()
    if player.lives == 0 and not (death_expl.alive()):
        show_init = True

    #check if Power hit player
    hits = pygame.sprite.spritecollide(player,powers,True)
    for hit in hits:
        if hit.type == 'shield':
            player.health+=10
            if player.health >=100:
                player.health = 100
            shield_sound.play()                
        elif hit.type == 'gun':
            player.gunup()
            gun_sound.play()
            


    #refresh display
    screen.fill(Black)
    screen.blit(background_img,[0,0])
    all_sprites.draw(screen)
    draw_text(screen,str(score),18,window_width/2,10)
    draw_health(screen,player.health,6,12)
    draw_lives(screen,player.lives,player_mini_img,window_width -100,15)
    pygame.display.update()

pygame.quit()