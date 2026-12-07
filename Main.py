'''
1. Basic background
2. Enemy with animation
3. Basic collision
4. Player with movement and different animation states corresponding to actions like idle, walking and attacking
5. Player's attacks now have cooldown effect and can't be spammed
6. Player now stays facing left when pressed left.
7. Soundtracks installed
8. The zombie now approaches and follows the player
9. Basic combat done
10. Player can now face both ways and attack


Currently working on: fix combat sound that's broken. Make zombie turn when following player
'''


import pygame

# Screen Dimensions
SCREEN_WIDTH = 1320
SCREEN_HEIGHT = 700
screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
pygame.display.set_caption('Self made game')


game_active = True
clock = pygame.time.Clock()


# Music
pygame.mixer.init()
pygame.mixer.music.load('Music/ZombieSlicerThemeMusic.mp3')
pygame.mixer.music.play(-1)
pygame.mixer.music.set_volume(0.4)

# Attack sounds
attack1_sound = pygame.mixer.Sound('Music/SharpSwordSound.mp3')
attack2_sound = pygame.mixer.Sound('Music/SwordHack1.mp3')
attack3_sound = pygame.mixer.Sound('Music/SwordHack2.mp3')
attack_zomsound = pygame.mixer.Sound('Music/ZombieSliced.mp3')

# Zombie sounds





class Player():
    def __init__(self):

        # Idle spritesheet
        self.sheet1 = pygame.image.load('Samurai Assets/Samurai/Idle.png').convert_alpha()

        # Movement spritesheet
        self.sheet2 = pygame.image.load('Samurai Assets/Samurai/Run.png').convert_alpha()

        # Death spritesheet
        self.sheet3 = pygame.image.load('Samurai Assets/Samurai/Dead.png').convert_alpha()

        # Attack spritesheets
        self.sheet4 = pygame.image.load('Samurai Assets/Samurai/Attack_1.png').convert_alpha()
        self.sheet5 = pygame.image.load('Samurai Assets/Samurai/Attack_2.png').convert_alpha()
        self.sheet6 = pygame.image.load('Samurai Assets/Samurai/Attack_3.png').convert_alpha()

        # Frame list containers
        self.idle_right_frames = []
        self.idle_left_frames = []
        self.run_right_frames = []
        self.run_left_frames = []
        self.dead_frames = []
        self.attack1_right_frames = []
        self.attack2_right_frames = []
        self.attack3_right_frames = []
        self.attack1_left_frames = []
        self.attack2_left_frames = []
        self.attack3_left_frames = []

        self.frame_width = 128
        self.frame_height = 128

        # Necessary functions for animation
        self.current_animation = 'idle_right'
        self.current_frame = 0
        self.dead = False
        self.health = 100
        self.facing = 'right'

        # Player attack functions
        self.attack_cooldown = 160
        self.attack_timer = 0

        self.animations = {
            'idle_right': self.idle_right_frames,
            'idle_left': self.idle_left_frames,
            'run right': self.run_right_frames,
            'run left': self.run_left_frames,
            'dead': self.dead_frames,
            'attack1 right': self.attack1_right_frames,
            'attack2 right': self.attack2_right_frames,
            'attack3 right':self.attack3_right_frames,
            'attack1 left': self.attack1_left_frames,
            'attack2 left': self.attack2_left_frames,
            'attack3 left': self.attack3_left_frames

        }

        self.animation_speeds = {
            'idle_right': 0.2,
            'idle_left': 0.2,
            'run right': 0.2,
            'run left': 0.2,
            'dead': 0.2,
            'attack1 right': 0.2,
            'attack2 right': 0.2,
            'attack3 right': 0.2,
            'attack1 left': 0.2,
            'attack2 left': 0.2,
            'attack3 left': 0.2
        }

        ########################################################
        #### All of the animation loops are executed here'''####
        ########################################################

        # Idle right state loop
        for column in range(6):
            frame = self.sheet1.subsurface(
                column * self.frame_width,
                0,
                self.frame_width,
                self.frame_height
            )

            frame = pygame.transform.scale(frame, (200, 200))
            self.idle_right_frames.append(frame)

        self.animations["idle_right"] = self.idle_right_frames

        # Idle left state loop
        for column in range(6):
            frame = self.sheet1.subsurface(
                column * self.frame_width,
                0,
                self.frame_width,
                self.frame_height
            )

            frame = pygame.transform.flip(frame, True, False)
            frame = pygame.transform.scale(frame, (200, 200))
            self.idle_left_frames.append(frame)

        self.animations["idle_left"] = self.idle_left_frames

        # Running right state loop
        for column in range(8):
            frame = self.sheet2.subsurface(
                column * self.frame_width,
                0,
                self.frame_width,
                self.frame_height
            )

            frame = pygame.transform.scale(frame, (200, 200))
            self.run_right_frames.append(frame)


        self.animations["run right"] = self.run_right_frames

        # Running left state loop
        for column in range(8):
            frame = self.sheet2.subsurface(
                column * self.frame_width,
                0,
                self.frame_width,
                self.frame_height
            )

            frame = pygame.transform.flip(frame, True, False)
            frame = pygame.transform.scale(frame, (200, 200))
            self.run_left_frames.append(frame)

        self.animations["run left"] = self.run_left_frames


        # Dead state loop
        for column in range(3):
            frame = self.sheet3.subsurface(
                column * self.frame_width,
                0,
                self.frame_width,
                self.frame_height
            )

            frame = pygame.transform.scale(frame, (200, 200))
            self.dead_frames.append(frame)

        self.animations["dead"] = self.dead_frames

        # Attack 1 right state loop
        for column in range(6):
            frame = self.sheet4.subsurface(
                column * self.frame_width,
                0,
                self.frame_width,
                self.frame_height
            )

            frame = pygame.transform.scale(frame, (200, 200))
            self.attack1_right_frames.append(frame)

        self.animations["attack1 right"] = self.attack1_right_frames

        # Attack 1 left state loop
        for column in range(6):
            frame = self.sheet4.subsurface(
                column * self.frame_width,
                0,
                self.frame_width,
                self.frame_height
            )

            frame = pygame.transform.flip(frame, True, False)
            frame = pygame.transform.scale(frame, (200, 200))
            self.attack1_left_frames.append(frame)

        self.animations["attack1 left"] = self.attack1_left_frames

        # Attack 2 right state loop
        for column in range(4):
            frame = self.sheet5.subsurface(
                column * self.frame_width,
                0,
                self.frame_width,
                self.frame_height
            )

            frame = pygame.transform.scale(frame, (200, 200))
            self.attack2_right_frames.append(frame)

        self.animations["attack2 right"] = self.attack2_right_frames

        # Attack 2 left state loop
        for column in range(4):
            frame = self.sheet5.subsurface(
                column * self.frame_width,
                0,
                self.frame_width,
                self.frame_height
            )

            frame = pygame.transform.flip(frame, True, False)
            frame = pygame.transform.scale(frame, (200, 200))
            self.attack2_left_frames.append(frame)

        self.animations["attack2 left"] = self.attack2_left_frames

        # Attack 3 right state loop
        for column in range(3):
            frame = self.sheet6.subsurface(
                column * self.frame_width,
                0,
                self.frame_width,
                self.frame_height
            )

            frame = pygame.transform.scale(frame, (200, 200))
            self.attack3_right_frames.append(frame)

        self.animations["attack3 right"] = self.attack3_right_frames

        # Attack 3 left state loop
        for column in range(3):
            frame = self.sheet6.subsurface(
                column * self.frame_width,
                0,
                self.frame_width,
                self.frame_height
            )

            frame = pygame.transform.flip(frame, True, False)
            frame = pygame.transform.scale(frame, (200, 200))
            self.attack3_left_frames.append(frame)

        self.animations["attack3 left"] = self.attack3_left_frames



        # Player dimensions
        self.image = pygame.Surface((45,45))
        self.rect = self.image.get_rect(midbottom=(5,500))

        # Player hitbox
        self.attack_rect = pygame.Rect(0, 0, 60, 60)


    def controls(self):
        # Movement
        keys = pygame.key.get_pressed()
        moving_right = False
        moving_left = False

        if self.dead:
            return

        if self.current_animation in ['attack1 right', 'attack1 left','attack2 right','attack2 left', 'attack3 right','attack3 left']:
            return

        if keys[pygame.K_UP]:
            self.rect.y -= 5

            if self.rect.top < 400:
                self.rect.top = 400

            moving_right = True

        if keys[pygame.K_DOWN]:
            self.rect.y += 5

            if self.rect.bottom > 600:
                self.rect.bottom = 600

            moving_right = True

        if keys[pygame.K_LEFT]:
            self.rect.x -= 5

            if self.rect.left < -80:
                self.rect.left = -80

            moving_left = True
            self.facing = 'left'

        if keys[pygame.K_RIGHT]:
            self.rect.x += 5

            if self.rect.right > 1400:
                self.rect.right = 1400

            moving_right = True
            self.facing = 'right'


        if moving_right:
            self.current_animation = 'run right'
        elif moving_left:
            self.current_animation = 'run left'
        else:
            if self.facing == 'right':
                self.current_animation = 'idle_right'
            else:
                self.current_animation = 'idle_left'





    def animate(self):

        '''1.Look at which animation I'm currently playing,
           find its speed, and advance the frame by that amount."

           2. Check whether we've reached the end of the animation.

           3. If we have, go back to the beginning.

           4. Take the frame we're currently on and make it the player's image.'''
        self.current_frame += self.animation_speeds[self.current_animation]

        if self.current_animation == 'idle_left':

            if self.current_frame >= len(self.animations['idle_left']):
                self.current_frame = 0

        elif self.current_animation == 'dead':

            if self.current_frame >= len(self.animations['dead']):
                self.current_frame = len(self.animations['dead']) - 1

        elif self.current_animation == 'attack1 right':

            if self.current_frame >= len(self.animations['attack1 right']):
                self.current_frame = 0
                self.current_animation = 'idle_left' if self.facing == 'left' else 'idle_right'

        elif self.current_animation == 'attack1 left':

            if self.current_frame >= len(self.animations['attack1 left']):
                self.current_frame = 0
                self.current_animation = 'idle_left' if self.facing == 'left' else 'idle_right'


        elif self.current_animation == 'attack2 right':

            if self.current_frame >= len(self.animations['attack2 right']):
                self.current_frame = 0
                self.current_animation = 'idle_left' if self.facing == 'left' else 'idle_right'


        elif self.current_animation == 'attack2 left':

            if self.current_frame >= len(self.animations['attack2 left']):
                self.current_frame = 0
                self.current_animation = 'idle_left' if self.facing == 'left' else 'idle_right'

        elif self.current_animation == 'attack3 right':

            if self.current_frame >= len(self.animations['attack3 right']):
                self.current_frame = 0
                self.current_animation = 'idle_left' if self.facing == 'left' else 'idle_right'

        elif self.current_animation == 'attack3 left':

            if self.current_frame >= len(self.animations['attack3 left']):
                self.current_frame = 0
                self.current_animation = 'idle_left' if self.facing == 'left' else 'idle_right'

        else:

            if self.current_frame >= len(self.animations[self.current_animation]):
                self.current_frame = 0

        self.image = self.animations[self.current_animation][int(self.current_frame)]


    def attack(self,attack_type):


        if self.dead:
            return


        # Don't attack while another attack is playing
        if self.current_animation in ['attack1 right','attack1 left','attack2 right','attack2 left','attack3 right','attack3 left']:
            return

        # Don't attack while cooldown is attack
        if self.attack_timer > 0:
            return


        self.current_animation = attack_type
        self.current_frame = 0
        self.attack_timer = self.attack_cooldown

        if attack_type in ['attack1 right' , 'attack1 left']:
            attack1_sound.play()

        elif attack_type in ['attack2 right' , 'attack2 left']:
            attack2_sound.play()

        elif attack_type in ['attack3 right', 'attack3 left']:
            attack3_sound.play()


    def update(self):
        if self.attack_timer > 0:
            self.attack_timer -= 4

    def update_attack_hitbox(self):

        if self.facing == 'right':
            self.attack_rect.midleft = self.rect.midright

        else:
            self.attack_rect.midright = self.rect.midleft



player = Player()

class Enemies:
    def __init__(self):

        frame_width = 96
        frame_height = 96

        self.idle_frames = []
        self.walk_frames = []
        self.dead_frames = []
        self.playerkill_frames = []
        self.animations = {
            'idle':self.idle_frames,
            'walk':self.walk_frames,
            'dead':self.dead_frames,
            'player kill': self.playerkill_frames
        }
        self.dead = False

        # Idle state spritesheet
        sheet1 = pygame.image.load(
            'Zombie enemies/Zombie Man/Idle.png').convert_alpha()

        # Going left spritesheet
        sheet2 = pygame.image.load(
            'Zombie enemies/Zombie Man/Walk.png').convert_alpha()

        # Death spritesheet
        sheet3 = pygame.image.load(
            'Zombie enemies/Zombie Man/Dead.png').convert_alpha()

        # Player kill spritesheet
        sheet4 = pygame.image.load('Zombie enemies/Zombie Man/Attack_1.png').convert_alpha()



        # To extract the sprite sheet, loops over each row and column.
        # Idle state
        for column in range(8):
                frame = sheet1.subsurface(
                    column * frame_width,
                    0,
                    frame_width,
                    frame_height
                )

                frame = pygame.transform.flip(frame,True,False)
                frame = pygame.transform.scale(frame, (190,190))
                self.idle_frames.append(frame)

        self.animations["idle"] = self.idle_frames

        # Walk frames
        for column in range(8):
                frame = sheet2.subsurface(
                    column * frame_width,
                    0,
                    frame_width,
                    frame_height
                )

                frame = pygame.transform.flip(frame,True,False)
                frame = pygame.transform.scale(frame, (190,190))
                self.walk_frames.append(frame)

        self.animations['walk'] = self.walk_frames

        # Dead frames
        for column in range(5):
                frame = sheet3.subsurface(
                    column * frame_width,
                    0,
                    frame_width,
                    frame_height
                )

                frame = pygame.transform.flip(frame,True,False)
                frame = pygame.transform.scale(frame, (190,190))
                self.dead_frames.append(frame)

        self.animations['dead'] = self.dead_frames

        for column in range(5):
            frame = sheet4.subsurface(
                column * frame_width,
                0,
                frame_width,
                frame_height
            )

            frame = pygame.transform.flip(frame, True, False)
            frame = pygame.transform.scale(frame, (190, 190))
            self.playerkill_frames.append(frame)

        self.animations["player kill"] = self.playerkill_frames


        # Necessary for the 'animate' function
        self.current_animation = 'idle'
        self.current_frame = 0
        self.animation_speed = 0.10

        # Movement
        self.speed = 1.6

        self.start_delay = 2000
        self.start_time = pygame.time.get_ticks()

        # Chooses the column and row of animation to display
        self.image = self.animations['idle'][0]

        self.rect = pygame.Rect(0, 0, 80, 100)
        self.rect.midbottom = (1200,530)

    def animate(self):
        self.current_frame += self.animation_speed

        if self.current_animation == 'dead':

            if self.current_frame >= len(self.animations['dead']):
                self.current_frame = len(self.animations['dead']) - 1

        if self.current_animation == 'player kill':

            if self.current_frame >= len(self.animations['player kill']):
                self.current_frame = len(self.animations['player kill']) - 1

        else:

            if self.current_frame >= len(self.animations[self.current_animation]):
                self.current_frame = 0

        self.image = self.animations[self.current_animation][int(self.current_frame)]

    def draw(self, screen):
        screen.blit(self.image,self.rect)

    def update(self, player):

        if self.dead:
            return

        current_time = pygame.time.get_ticks()

        # Wait before starting to move
        if current_time - self.start_time < self.start_delay:
            self.current_animation = 'idle'
            return

        # Move towards the player
        if self.rect.x > player.rect.x:
            self.rect.x -= self.speed
            self.current_animation = 'walk'
        

        elif self.rect.centerx < player.rect.centerx:
            self.rect.x += self.speed
            self.current_animation = 'walk'

        else:
            self.current_animation = 'idle'


enemies = Enemies()

class Assets:
    # Background
    background_surface = pygame.image.load('Graphic Assets/Nature Assets/nature_1/1.png').convert_alpha()
    zoomed_bs = pygame.transform.scale(background_surface,(SCREEN_WIDTH,SCREEN_HEIGHT))

    # Ground
    ground_surface = pygame.image.load('Graphic Assets/Nature Assets/nature_2/4.png').convert_alpha()
    zoomed_ground = pygame.transform.scale(ground_surface, (1320,500))

    # Cloud
    cloud_surface = pygame.image.load('Graphic Assets/Nature Assets/nature_4/2.png').convert_alpha()
    zoomed_cloud = pygame.transform.scale(cloud_surface,(700,350))




while game_active:

        player.update()
        keys = pygame.key.get_pressed()

        # Check events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_active = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_a:
                    if player.facing != 'left':
                        player.attack('attack1 right')
                    else:
                        player.attack('attack1 left')


                if event.key == pygame.K_s:
                    if player.facing != 'left':
                        player.attack('attack2 right')
                    else:
                        player.attack('attack2 left')


                if event.key == pygame.K_d:
                    if player.facing != 'left':
                        player.attack('attack3 right')
                    else:
                        player.attack('attack3 left')

                if event.key == pygame.K_ESCAPE:
                    game_active = False

        # Drawing the assets
        screen.blit(Assets.zoomed_bs,(0,0))
        screen.blit(Assets.zoomed_cloud,(50,50))
        screen.blit(Assets.zoomed_ground,(0,200))

        # Player animation
        player.controls()
        player.animate()

        screen.blit(player.image, player.rect)

        # Enemy animation
        enemies.update(player)
        enemies.animate()
        enemies.draw(screen)

        # Player attacks zombie
        if player.current_animation in ['attack1 right','attack1 left', 'attack2 right','attack2 left', 'attack3 right','attack3 left']:
            player.update_attack_hitbox()

            if player.attack_rect.colliderect(enemies.rect) and not enemies.dead:
                enemies.dead = True
                enemies.current_animation = 'dead'
                enemies.current_frame = 0

        # Zombie touches player
        if player.rect.colliderect(enemies.rect) and not player.dead and not enemies.dead:
            player.dead = True
            enemies.current_animation = 'player kill'
            enemies.current_frame = 0
            player.current_animation = 'dead'
            player.current_frame = 0




        # Update the display
        pygame.display.update()
        clock.tick(60)

pygame.quit()









