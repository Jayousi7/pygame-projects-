import pygame
import random
class Enemy(pygame.sprite.Sprite):
    def __init__(self, WIDTH, y, sprite_sheet, scale):

        pygame.sprite.Sprite.__init__(self)
        #define variables
        self.animation_list = []
        self.frame_index = 0
        self.update_time = pygame.time.get_ticks()
        self.direction = random.choice([-1, 1])
        if self.direction == -1:
            self.flip = True
        else :
            self.flip = False
        # load images from spritesheet
        animation_steps = 8
        for animation in range(animation_steps):
              image = sprite_sheet.get_image(animation, 80, 60, scale, (0, 0, 0))
              image = pygame.transform.flip(image, self.flip, False)
              image.set_colorkey((0,0,0))
              self.animation_list.append(image)
        # select starting image and create a rectangle from it
        self.image = self.animation_list[self.frame_index]
        self.rect = self.image.get_rect()

        if self.direction == 1:
            self.rect.x = -100
        else :
            self.rect.x = WIDTH+100

        self.rect.y = y

    def update(self, scroll, WIDTH):
        # update animation
        ANIMATION_COOLDOWN = 100
        # updating the image frames
        self.image = self.animation_list[self.frame_index]
        # check if enough time has passed since the last update
        if pygame.time.get_ticks() - self.update_time >= ANIMATION_COOLDOWN:
            self.update_time = pygame.time.get_ticks()
            self.frame_index += 1
        if self.frame_index >= 4:
            self.frame_index = 0
        # move enemy
        self.rect.x += self.direction * 3
        self.rect.y += scroll
        if self.rect.right < -100 or self.rect.left > WIDTH + 100:
           self.kill()
