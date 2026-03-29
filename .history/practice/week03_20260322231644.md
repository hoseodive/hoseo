# Week 3 실습 기록

## 목표
플레이어 캐릭터인 원을 키보드에 있는 방향키로 움직이게 구현하는 것

## AI에게 물어본 질문

### 프롬프트

import pygame
import sys
pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("My First Pygame")
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
clock = pygame.time.Clock()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill(WHITE)
    pygame.draw.circle(screen, BLUE, (400, 300), 50)
    pygame.display.flip()
    clock.tick(60)
pygame.quit()
sys.exit()

위 코드에 최소한으로 코드를 변경해서 화면에 fps 값을 표시에줘

----------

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

이 코드에 방향키를 누르고 있으면 방향키의 방향대로 루프당 2픽셀씩 도형을 움직일 수 있게 수정해줘

## 시행착오 및 해결과정
AI에게 받은 모든 코드가 잘 실행되었다.

## 배운 점
생각보다 AI가 코드를 잘 만들어 준다는 점을 배웠다