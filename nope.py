import pygame
import random

pygame.init()


SPRITE1_COLOR_CHANGE_EVENT = pygame.USEREVENT + 1
SPRITE2_COLOR_CHANGE_EVENT = pygame.USEREVENT + 2
BACKGROUND1_COLOR_CHANGE_EVENT = pygame.USEREVENT + 3
BACKGROUND2_COLOR_CHANGE_EVENT = pygame.USEREVENT + 4
pygame.display.set_caption("Manual and automatic squares :)")

BLUE, LIGHTBLUE, DARKBLUE, PURPLE = pygame.Color('blue'), pygame.Color('lightblue'), pygame.Color('darkblue'), pygame.Color('purple')
YELLOW, MAGENTA, ORANGE, WHITE, RED = pygame.Color('yellow'), pygame.Color('magenta'), pygame.Color('orange'), pygame.Color('white'), pygame.Color('red')

class Sprite(pygame.sprite.Sprite):
    def __init__(self, color, height, width, bounds_rect, sprite_event, bg_event, manual=False):
        super().__init__()
        self.image = pygame.Surface([width, height])
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.velocity = [random.choice([-2, 2]), random.choice([-2, 2])]
        self.bounds = bounds_rect
        self.sprite_event = sprite_event
        self.bg_event = bg_event
        self.manual = manual

    def update(self):
        hit = False
        if self.manual:
            keys = pygame.key.get_pressed()
            if keys[pygame.K_LEFT]: self.rect.x -= 3
            if keys[pygame.K_RIGHT]: self.rect.x += 3
            if keys[pygame.K_UP]: self.rect.y -= 3
            if keys[pygame.K_DOWN]: self.rect.y += 3
            
            if self.rect.left <= self.bounds.left or self.rect.right >= self.bounds.right or \
               self.rect.top <= self.bounds.top or self.rect.bottom >= self.bounds.bottom:
                if self.rect.left <= self.bounds.left or self.rect.right >= self.bounds.right:
                    hit = True
                if self.rect.top <= self.bounds.top or self.rect.bottom >= self.bounds.bottom:
                    hit = True
            self.rect.clamp_ip(self.bounds)
        else:
            self.rect.x += self.velocity[0]
            self.rect.y += self.velocity[1]
            if self.rect.left <= self.bounds.left or self.rect.right >= self.bounds.right:
                self.velocity[0] *= -1
                hit = True
            if self.rect.top <= self.bounds.top or self.rect.bottom >= self.bounds.bottom:
                self.velocity[1] *= -1
                hit = True
        
        if hit:
            pygame.event.post(pygame.event.Event(self.sprite_event))
            pygame.event.post(pygame.event.Event(self.bg_event))

    def change_color(self):
        self.image.fill(random.choice([YELLOW, MAGENTA, ORANGE, WHITE, RED]))

def change_background_color():
    return random.choice([BLUE, LIGHTBLUE, DARKBLUE, PURPLE])

WIDTH, HEIGHT = 500, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

left_rect = pygame.Rect(0, 0, WIDTH // 2, HEIGHT)
right_rect = pygame.Rect(WIDTH // 2, 0, WIDTH // 2, HEIGHT)

bg_color1, bg_color2 = BLUE, DARKBLUE

sp1 = Sprite(WHITE, 20, 20, left_rect, SPRITE1_COLOR_CHANGE_EVENT, BACKGROUND1_COLOR_CHANGE_EVENT, manual=True)
sp2 = Sprite(RED, 20, 20, right_rect, SPRITE2_COLOR_CHANGE_EVENT, BACKGROUND2_COLOR_CHANGE_EVENT, manual=False)

sp1.rect.center = (left_rect.width // 2, left_rect.height // 2)
sp2.rect.center = (right_rect.left + right_rect.width // 2, right_rect.height // 2)

all_sprites = pygame.sprite.Group(sp1, sp2)

run = True
while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        elif event.type == SPRITE1_COLOR_CHANGE_EVENT:
            sp1.change_color()
        elif event.type == SPRITE2_COLOR_CHANGE_EVENT:
            sp2.change_color()
        elif event.type == BACKGROUND1_COLOR_CHANGE_EVENT:
            bg_color1 = change_background_color()
        elif event.type == BACKGROUND2_COLOR_CHANGE_EVENT:
            bg_color2 = change_background_color()

    all_sprites.update()
    screen.fill(bg_color1, left_rect)
    screen.fill(bg_color2, right_rect)
    pygame.draw.line(screen, WHITE, (WIDTH // 2, 0), (WIDTH // 2, HEIGHT), 2)
    all_sprites.draw(screen)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()