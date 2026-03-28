import pygame
import random
import os

# 1. Initialize Pygame and Sound
pygame.init()
pygame.mixer.init()

# 2. Load Music and Frog Sound
try:
    pygame.mixer.music.load("music.mp3")
    pygame.mixer.music.play(-1) 
    catch_sound = pygame.mixer.Sound("catch.mp3") # Your frog croak!
except:
    print("Sound files not found! Check your filenames.")

# 3. Screen Setup
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()
font = pygame.font.SysFont("monospace", 35)

# 4. High Score Logic
if os.path.exists("highscore.txt"):
    with open("highscore.txt", "r") as f:
        high_score = int(f.read())
else:
    high_score = 0

# 5. Game Variables
player_pos = pygame.Vector2(400, 550)
stars = [pygame.Vector2(random.randint(0, 800), 0)] 
score = 0
lives = 3 #
star_speed = 5
running = True
game_over = False

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and game_over:
            if event.key == pygame.K_g: 
                score = 0
                lives = 3
                star_speed = 5
                stars = [pygame.Vector2(random.randint(0, 800), 0)]
                game_over = False
                pygame.mixer.music.play(-1)

    if not game_over:
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and player_pos.x > 0:
            player_pos.x -= 12
        if keys[pygame.K_RIGHT] and player_pos.x < 750:
            player_pos.x += 12

        for star in stars:
            star.y += star_speed
            
            # Catch Logic with Frog Croak
            if star.distance_to(player_pos) < 40:
                score += 1
                catch_sound.play() # The frog croaks here!
                star.y = 0
                star.x = random.randint(0, 800)
                star_speed += 0.1
                if score == 10 and len(stars) < 2:
                    stars.append(pygame.Vector2(random.randint(0, 800), -100))

            if star.y > 600:
                lives -= 1
                star.y = 0
                star.x = random.randint(0, 800)
                if lives <= 0:
                    game_over = True
                    if score > high_score:
                        high_score = score
                        with open("highscore.txt", "w") as f:
                            f.write(str(high_score))

    # 6. Dynamic Background Colors
    if score < 5:
        bg_color = (10, 10, 30)   # Space Blue
    elif score < 10:
        bg_color = (40, 10, 50)   # Nebula Purple
    elif score < 15:
        bg_color = (10, 40, 20)   # Alien Green
    else:
        bg_color = (60, 20, 10)   # Supernova Red
        
    screen.fill(bg_color) 
    
    if not game_over:
        pygame.draw.rect(screen, "cyan", (player_pos.x, player_pos.y, 50, 15)) 
        for star in stars:
            pygame.draw.circle(screen, "yellow", (int(star.x), int(star.y)), 10) 
        
        screen.blit(font.render(f"Score: {score}", True, "white"), (10, 10))
        screen.blit(font.render(f"Best: {high_score}", True, "gold"), (10, 50))
        screen.blit(font.render(f"Lives: {lives}", True, "red"), (600, 10))
    else:
        msg = font.render("GAME OVER! Press G", True, "white")
        screen.blit(msg, (200, 250))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
