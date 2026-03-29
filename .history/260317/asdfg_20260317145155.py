import pygame
import sys

pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("My First Pygame")
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
BLACK = (0, 0, 0) 

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36) 

running = True

# 1. 원의 X, Y 좌표를 변수로 만듭니다. (초기 위치는 화면 중앙)
circle_x = 400
circle_y = 300

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
    # 2. 현재 눌려있는 모든 키의 상태를 가져옵니다.
    keys = pygame.key.get_pressed()
    
    # 3. 방향키가 눌려있다면 좌표를 2픽셀씩 변경합니다.
    if keys[pygame.K_LEFT]:
        circle_x -= 2
    if keys[pygame.K_RIGHT]:
        circle_x += 2
    if keys[pygame.K_UP]:
        circle_y -= 2
    if keys[pygame.K_DOWN]:
        circle_y += 2
            
    screen.fill(WHITE)
    
    # 4. 고정된 숫자 대신 변수(circle_x, circle_y)를 넣어 원을 그립니다.
    pygame.draw.circle(screen, BLUE, (circle_x, circle_y), 50)
    
    fps = str(int(clock.get_fps())) 
    fps_text = font.render("FPS: " + fps, True, BLACK) 
    screen.blit(fps_text, (10, 10)) 
    
    pygame.display.flip()
    clock.tick(240)

pygame.quit()
sys.exit()