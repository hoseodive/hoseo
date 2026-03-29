import pygame
import sys

pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("My First Pygame")
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
BLACK = (0, 0, 0) # 1. 텍스트용 검은색 추가

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36) # 2. 글씨를 쓸 폰트 객체 생성 (기본 폰트, 크기 36)

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
    screen.fill(WHITE)
    pygame.draw.circle(screen, BLUE, (400, 300), 50)
    
    # 3. FPS 계산 및 화면에 그리기
    fps = str(int(clock.get_fps())) # 현재 FPS를 정수로 만든 뒤 문자열로 변환
    fps_text = font.render(fps, True, BLACK) # 문자열을 검은색 이미지(Surface)로 렌더링
    screen.blit(fps_text, (10, 10)) # 화면의 (x:10, y:10) 위치에 텍스트 이미지 복사
    
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()