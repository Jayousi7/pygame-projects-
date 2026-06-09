import pygame
import os
import random
from spritesheet import SpriteSheet
from pygame import mixer
from enemy import Enemy

# imports the random ,pygame , and sys libraries also imports the sprite sheet file and the enemy file
mixer.init()
pygame.init()
# initialise pygamealso visualized with pygame
# ======================================= #
# define colors
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
PURPLE = (128, 0, 128)
CYAN = (0, 255, 255)
ORANGE = (255, 165, 0)
BLACK = (0, 0, 0)
GRAY = (128, 128, 128)
# define font
font_small = pygame.font.SysFont('comicsansms', 18)
font_big = pygame.font.SysFont('comicsansms', 21)
# Game variables
GRAVITY = 1
MAX_PLATFORMS = 7
SCROLL_THRESH = 200
scroll = 0
Game_Over = False
score = 0
fade_counter = 0
bg_scroll = 0
if os.path.exists('score.txt'):
     with open ('score.txt', 'r') as file:
              high_score = int(file.read())
else :
    high_score = 0

# sets the height and width of the game screen
WIDTH = 424
HEIGHT = 720

# creates the game window
GAME_WINDOW = pygame.display.set_mode((WIDTH, HEIGHT))

# just to put the title of the game in the top left corner of the window
pygame.display.set_caption('knight of the skies')
# set frame rate
FPS = 60
clock = pygame.time.Clock()
# load music and sound
pygame.mixer.music.load('music/song1.mp3')
pygame.mixer.music.set_volume(0.3)
pygame.mixer.music.play(-1, 0, 0)

jump_sound = pygame.mixer.Sound('music/jump.mp3')
jump_sound.set_volume(0.05)
death_sound = pygame.mixer.Sound('music/death.mp3')
death_sound.set_volume(0.8)
# loads the images
BackGround = [pygame.image.load('GI/frame_0_delay-0.2s.gif').convert_alpha(), pygame.image.load('GI/frame_1_delay-0.2s.gif').convert_alpha(), pygame.image.load('GI/frame_2_delay-0.2s.gif').convert_alpha(), pygame.image.load('GI/frame_3_delay-0.2s.gif').convert_alpha(), pygame.image.load('GI/frame_4_delay-0.2s.gif').convert_alpha()]
knight_image = pygame.image.load('GI/player.png').convert_alpha()
knightsh_image = pygame.image.load('GI/playersh.png').convert_alpha()
longPL = pygame.image.load('GI/longPL.png').convert_alpha()
panel_setting = pygame.image.load('GI/pan.gif').convert_alpha()
dragon_sheet_img = pygame.image.load('GI/dragon10.png').convert_alpha()
dragon_sheet = SpriteSheet(dragon_sheet_img)
shield_image = pygame.image.load('GI/shield.png').convert_alpha()
jump_boost_image = pygame.image.load('GI/Jump_Boost.png').convert_alpha()
# some methods to reduce redundancy
def draw_txt(text,font,text_col,x, y):
    img = font.render(text,True,text_col)
    GAME_WINDOW.blit(img,(x,y))
def setplayerimage(a,b=(55,65)):
    return pygame.transform.scale(a, b)

def draw_panel():
    GAME_WINDOW.blit( panel_setting ,(0,0))
    draw_txt("SCORE :" + str(score // 10), font_small, BLUE, 0, 0)


# =========================================================================================================
# creating the player class
class player:
    def __init__(self, x, y):
        self.image = setplayerimage(knight_image)
        self.width = 38
        self.height = 56
        self.rect = pygame.Rect(0, 0, self.width - 12, self.height - 5)
        self.rect.center = (x, y)
        self.ve_y = 0
        self.flip = False
        self.shield_active = False
        self.shield_timer = 0
        self.jumpboost_active = False
        self.jumpboost_timer = 0

    def activate_shield(self):
        # shield state
        self.shield_active = True
        self.shield_timer = 600
    def activate_jumpboost(self):
        # jump boost state
        self.jumpboost_active = True
        self.jumpboost_timer = 75
    def move(self):
        # reset variables
        scroll = 0
        dx = 0
        dy = 0
        # process keypress
        key = pygame.key.get_pressed()
        if key[pygame.K_LEFT]:
            dx = -7
            self.flip = True
        if key[pygame.K_RIGHT]:
            dx = 7
            self.flip = False
        # shield activation
        if self.shield_active :
            self.shield_timer -=1
            if self.shield_timer <=0:
                self.shield_active = False

        # jump boost activation
        if self.jumpboost_active :
            self.shield_active = True
            self.jumpboost_timer -=1
            if self.jumpboost_timer <=0:
                self.shield_active = False
                self.jumpboost_active = False
            self.ve_y = -30

        # falling speed setting
        self.ve_y += GRAVITY
        dy += self.ve_y

        # just to make sure that the player doesn't go of the screen
        if self.rect.left + dx < 0:
            dx = -self.rect.left
        if self.rect.right + dx > WIDTH:
            dx = WIDTH-self.rect.right
        # falling logic
        for p in Platform_Group :
            if p.rect.colliderect(self.rect.x, self.rect.y + dy ,self.width, self.height):
                if self.rect.bottom < p.rect.centery:
                    if self.ve_y > 0:
                        self.rect.bottom= p.rect.top
                        dy = 0
                        self.ve_y = -20
                        jump_sound.play()



        # hitting the ground makes the player jump
        #if self.rect.bottom + dy > HEIGHT:
            #dy = 0
            #self.ve_y = -20

        # chick if the player reached the top of the screen
        if self.rect.top <= SCROLL_THRESH:
           if self.ve_y < 0:
            scroll = -dy

        # updates the player position
        self.rect.x += dx
        self.rect.y += dy + scroll
        # update mask
        self.mask = pygame.mask.from_surface(self.image)
        # returns the scroll variable
        return scroll
    def draw(self):
        if self.shield_active or self.jumpboost_active:
            pygame.draw.circle(GAME_WINDOW,CYAN,(self.rect.centerx,self.rect.centery),self.width//2 + 14, 2)
            pygame.draw.circle(GAME_WINDOW, BLUE, (self.rect.centerx, self.rect.centery), self.width // 2 + 15, 1)

        GAME_WINDOW.blit(pygame.transform.flip(self.image, self.flip, False), (self.rect.x - 12, self.rect.y - 8))
        # pygame.draw.rect(GAME_WINDOW, BLACK, self.rect, 1)
    def check_enemy_collision(self,enemy_group):
        global Game_Over
        if not self.shield_active:
            if pygame.sprite.spritecollide(knight, enemy_group, False):
                if pygame.sprite.spritecollide(knight, enemy_group, False, pygame.sprite.collide_mask):
                    Game_Over = True
                    pygame.mixer.music.stop()
                    death_sound.play()


# =============================================================================================================
# creating the platform class
class Platform(pygame.sprite.Sprite):
    def __init__(self, x, y, width, moving):
        pygame.sprite.Sprite.__init__(self)
        self.width = width
        self.image = pygame.transform.scale(longPL, (width, 20))
        self.moving = moving
        self.move_counter = random.randint(0,50)
        self.direction = random.choice([-1, 1])
        self.speed = random.randint(1,2)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.shield_on_platform = None
    def update(self,scroll):
        # moving platform side to side if its a moving platform
        if self.moving :
            self.move_counter += 1
            self.rect.x += self.direction * self.speed
        # change platform direction if it has moved fully or hit a side wall
        if self.move_counter >= random.randint(200,400) or self.rect.left < 0 or self.rect.right > WIDTH:
            self.direction *= -1
            self.move_counter = 0
        # updates platform vertical position
        self.rect.y += scroll
        # check if the platform has gone off the screen
        if self.rect.top > HEIGHT:
            self.kill()
            if self.shield_on_platform:
                self.shield_on_platform.kill()
# =============================================================================================================
# creating the item class
class Shield(pygame.sprite.Sprite):
    def __init__(self, x, y):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.transform.scale(shield_image, (30, 45))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.ve_y = 0
    def update(self,scroll):
        # reset variables

        dy = scroll
        self.ve_y +=dy
        if pygame.sprite.spritecollide(self, Platform_Group, False):
            dy = 0
        else :
            self.rect.y += dy
        if self.rect.top> HEIGHT or self.rect.bottom < 0:
            self.kill()
    def draw(self,surface):
        surface.blit(self.image,self.rect)

# ==============================================================================================================
# creating the jump boost class
class Jump_Boost(pygame.sprite.Sprite):
    def __init__(self, x, y):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.transform.scale(jump_boost_image, (36, 60))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.ve_y = 0
    def update(self,scroll):
        # reset variables
        dy = scroll
        self.ve_y +=dy
        if pygame.sprite.spritecollide(self, Platform_Group, False):
            dy = 0
        else :
            self.rect.y += dy
        if self.rect.top> HEIGHT or self.rect.bottom < 0:
            self.kill()
    def draw(self,surface):
        surface.blit(self.image,self.rect)
# ======================================================================================================
# creating the player
knight = player(WIDTH//2, HEIGHT-200)
# creating a group of platforms
Platform_Group = pygame.sprite.Group()
# creating the enemy group
enemy_group = pygame.sprite.Group()
# creating the shield group
shield_group = pygame.sprite.Group()
#creating the jump boost group
jump_boost_group = pygame.sprite.Group()
# creating the starting platform
platform = Platform(WIDTH // 2 - 70 , HEIGHT -40 , 150 , False)
Platform_Group.add(platform)



# ==============================================================================================================

# game loop
run = True
# counter to make the background move
c = 0
while run:
        # counter increase
     c += 1

     # to make the game run at 60 FPS
     clock.tick(FPS)
        # draw background
     if c < 45:
         GAME_WINDOW.blit(BackGround[c // 9], (0, 0 + bg_scroll))

     else:
         c = 0
     if Game_Over == False:

        # calling the move method to move the player
        scroll = knight.move()
        # pygame.draw.line(GAME_WINDOW,RED,(0,SCROLL_THRESH),(WIDTH,SCROLL_THRESH))
        # generate platforms
        if len(Platform_Group) < MAX_PLATFORMS:
            p_w = random.randint(70, 100)
            p_x = random.randint(20, WIDTH-p_w-20)
            p_y = platform.rect.y - random.randint(140, 150)
            P_type = random.randint(1,2)
            if P_type == 1  and (score // 10) > 1000 :
                p_moving = True
            else :
                p_moving = False

            platform = Platform(p_x, p_y, p_w, p_moving)
            Platform_Group.add(platform)

        # update platforms
        Platform_Group.update(scroll)

        # generate enemies
        if len(enemy_group) < 1 and score > 15000:
            enemy = Enemy(WIDTH, random.randint(-10, 150), dragon_sheet, 1.2)
            enemy_group.add(enemy)

        # update enemies
        enemy_group.update(scroll, WIDTH)
        # generate shields
        if random.randint(1, 100) == 1 and score > 20000 :
            platform_sh = random.choice(list(Platform_Group))
            if platform_sh.moving == False and platform_sh.rect.y< HEIGHT//2 -200:
              shield = Shield(platform_sh.rect.centerx-15, platform_sh.rect.y-45)
              shield_group.add(shield)
              platform.shield_on_platform = shield
        shield_group.update(scroll)
        shield_group.draw(GAME_WINDOW)

        if pygame.sprite.spritecollide(knight, shield_group, True):
            knight.activate_shield()

        # generate jump boost
        if random.randint(1, 100) == 1 and score > 5000 :
            platform_jb = random.choice(list(Platform_Group))
            if platform_jb.moving == False and platform_jb.rect.y< HEIGHT//2 -200:
              jump_boost = Jump_Boost(platform_jb.rect.centerx-15, platform_jb.rect.y-54)
              jump_boost_group.add(jump_boost)
              platform.jumpboost_on_platform = jump_boost
        jump_boost_group.update(scroll)
        jump_boost_group.draw(GAME_WINDOW)
        if pygame.sprite.spritecollide(knight, jump_boost_group, True):
            knight.activate_jumpboost()


        # update score
        if scroll > 0:
            score += scroll

        # draw the line at previous high score
        draw_txt('HIGHEST SCORE', font_small, PURPLE, WIDTH - 140, score  - 10 *high_score + SCROLL_THRESH - 25 )
        pygame.draw.line(GAME_WINDOW, PURPLE, (0, score - 10 * high_score + SCROLL_THRESH), (WIDTH, score - 10 * high_score + SCROLL_THRESH), 5)


        # draw the platforms
        Platform_Group.draw(GAME_WINDOW)
        # draw the score
        draw_panel()
        # draw the player
        knight.draw()

        # draw the dragons
        enemy_group.draw(GAME_WINDOW)

        # check game over
        if knight.rect.top > HEIGHT :
           Game_Over = True
           pygame.mixer.music.stop()
           death_sound.play()
        # check collision with enemies
        knight.check_enemy_collision(enemy_group)

     else :
          if fade_counter <= WIDTH //2:
             fade_counter += 5
             pygame.draw.rect(GAME_WINDOW, BLACK, (0, 0, fade_counter + 10, HEIGHT)) # this statement is out of the if statement cause we have a gif as a background so we draw on the actual game window
             pygame.draw.rect(GAME_WINDOW, BLACK, (WIDTH - fade_counter, 0, fade_counter, HEIGHT))
          else :
            pygame.draw.rect(GAME_WINDOW, BLACK, (0, 0, fade_counter + 10, HEIGHT))  # this statement is out of the if statement cause we have a gif as a background so we draw on the actual game window
            pygame.draw.rect(GAME_WINDOW, BLACK, (WIDTH - fade_counter, 0, fade_counter, HEIGHT))
            draw_txt("YOU LOST THE BATTLE NOT THE WAR ",font_big,RED,10,200)
            draw_txt("TRY AGAIN AND GET A HIGHER SCORE ", font_big, RED, 10, 225)
            draw_txt('          SCORE: ' + str(score // 10), font_big, BLUE, 100, 275)
            draw_txt('HIGHEST SCORE: ' + str(high_score), font_big, PURPLE, 100, 300)
            draw_txt('press space to play again', font_small, WHITE, 110, 350)

            # update high score
            if score > high_score * 10:
              high_score = score // 10
              with open('score.txt', 'w') as file:
                  file.write(str(high_score))

            key = pygame.key.get_pressed()
            if key[pygame.K_SPACE] :
              #reset variables
              Game_Over = False
              score = 0
              scroll = 0
              fade_counter = 0
              pygame.mixer.music.play()
              # reposition the player
              knight.rect.center = (WIDTH//2, HEIGHT-200)
              # reset platforms
              Platform_Group.empty()
              # reset enemies
              enemy_group.empty()
              # reset shields
              shield_group.empty()
              knight.shield_active = False
              # reset jump boost
              jump_boost_group.empty()
              knight.jumpboost_active = False
              # creating the starting platform
              platform = Platform(WIDTH // 2 - 70, HEIGHT - 40, 150, False)
              Platform_Group.add( platform )






        # event handler
     for event in pygame.event.get():
        if event.type == pygame.QUIT:
          run = False
          if score > high_score * 10:
            high_score = score // 10
            with open('score.txt', 'w') as file:
                file.write(str(high_score))
        # updates display
     pygame.display.update()

pygame.quit()