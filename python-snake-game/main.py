import random
import sys
import os
import math
import pygame

WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
CELL_SIZE = 20
FPS = 12

BG_COLOR = (36, 48, 75)
GRID_COLOR = (45, 60, 95)

SNAKE_COLOR = (102, 255, 178)
SNAKE_HEAD = (0, 180, 120)
FOOD_COLOR = (255, 120, 120)

CREATOR_NAME = "Rodrigo Victor Beltran"


class Particle:
    def __init__(self, pos, vel, color, lifetime):
        self.pos = list(pos)
        self.vel = list(vel)
        self.color = color
        self.lifetime = lifetime
        self.age = 0

    def update(self, dt):
        self.age += dt
        self.pos[0] += self.vel[0] * dt
        self.pos[1] += self.vel[1] * dt
        self.vel[1] += 60 * dt

    def draw(self, surf):
        alpha = max(0, 255 * (1 - self.age / self.lifetime))
        if alpha <= 0:
            return
        s = pygame.Surface((6, 6), pygame.SRCALPHA)
        pygame.draw.circle(s, (*self.color, int(alpha)), (3, 3), 3)
        surf.blit(s, (self.pos[0] - 3, self.pos[1] - 3))


def grid_to_pixels(grid_x, grid_y):
    x = grid_x * CELL_SIZE
    y = grid_y * CELL_SIZE
    return x, y


def random_food_position(snake):
    cols = WINDOW_WIDTH // CELL_SIZE
    rows = WINDOW_HEIGHT // CELL_SIZE
    while True:
        x = random.randrange(cols)
        y = random.randrange(rows)
        if (x, y) not in snake:
            return x, y


def draw_grid(surface):
    cols = WINDOW_WIDTH // CELL_SIZE
    rows = WINDOW_HEIGHT // CELL_SIZE
    for x in range(cols):
        pygame.draw.line(surface, GRID_COLOR, (x * CELL_SIZE, 0), (x * CELL_SIZE, WINDOW_HEIGHT))
    for y in range(rows):
        pygame.draw.line(surface, GRID_COLOR, (0, y * CELL_SIZE), (WINDOW_WIDTH, y * CELL_SIZE))


def start_screen(screen, clock, fonts):
    title_font = fonts['big']
    small = fonts['small']
    frame = 0.0
    while True:
        dt = clock.tick(60) / 1000.0
        frame += dt
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    return

        screen.fill(BG_COLOR)

        title = title_font.render("Happy Snake", True, (255, 230, 180))
        bob = math.sin(frame * 2.0) * 12
        title_rect = title.get_rect(center=(WINDOW_WIDTH // 2, 120 + bob))
        screen.blit(title, title_rect)

        center_x = WINDOW_WIDTH // 2
        cx = center_x
        cy = 220 + math.sin(frame * 4.0) * 8
        for i in range(5):
            r = 18 - i * 3
            pygame.draw.circle(screen, (120, 240 - i * 20, 200 - i * 10), (cx - i * 18, int(cy)), r)
        pygame.draw.circle(screen, (255, 255, 255), (cx + 10, int(cy - 6)), 6)

        credit = small.render(f"Created by {CREATOR_NAME}", True, (200, 200, 220))
        credit_rect = credit.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT - 60))
        screen.blit(credit, credit_rect)

        inst = small.render("Press SPACE to start — Arrow keys to move", True, (220, 220, 255))
        inst_rect = inst.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT - 100))
        screen.blit(inst, inst_rect)

        fx = WINDOW_WIDTH // 2 + math.cos(frame * 1.5) * 180
        fy = 360 + math.sin(frame * 2.0) * 10
        pygame.draw.circle(screen, FOOD_COLOR, (int(fx), int(fy)), 12)
        pygame.draw.circle(screen, (255, 200, 200), (int(fx - 4), int(fy - 4)), 4)

        pygame.display.flip()


def game_over_screen(screen, clock, fonts, score):
    big = fonts['big']
    small = fonts['small']
    pulse = 0.0
    while True:
        dt = clock.tick(60) / 1000.0
        pulse += dt
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    return 'restart'
                if event.key in (pygame.K_q, pygame.K_ESCAPE):
                    return 'quit'

        screen.fill(BG_COLOR)
        go_text = big.render("Game Over", True, (255, 180, 180))
        go_rect = go_text.get_rect(center=(WINDOW_WIDTH // 2, 140))
        screen.blit(go_text, go_rect)

        score_text = small.render(f"Score: {score}", True, (240, 240, 240))
        screen.blit(score_text, (WINDOW_WIDTH // 2 - score_text.get_width() // 2, 220))

        msg = small.render("Press R to restart or Q to quit", True, (220, 220, 255))
        screen.blit(msg, (WINDOW_WIDTH // 2 - msg.get_width() // 2, 280))

        for i in range(20):
            x = (i * 47 + int(pulse * 100)) % WINDOW_WIDTH
            y = 360 + ((i * 23 + int(pulse * 80)) % 160)
            c = (200 + (i * 5) % 55, 180 + (i * 7) % 75, 220 - (i * 3) % 60)
            pygame.draw.rect(screen, c, (x, y, 6, 6))

        credit = small.render(f"Created by {CREATOR_NAME}", True, (200, 200, 220))
        screen.blit(credit, (20, WINDOW_HEIGHT - 40))

        pygame.display.flip()


def main():
    pygame.init()
    pygame.display.set_caption("Happy Snake - By: rubekuuu")
    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    clock = pygame.time.Clock()

    fonts = {
        'big': pygame.font.SysFont('comicsansms', 64),
        'small': pygame.font.SysFont('comicsansms', 22),
        'ui': pygame.font.SysFont('arial', 18),
    }

    start_screen(screen, clock, fonts)

    while True:
        result = run_game(screen, clock, fonts)
        if result == 'restart':
            continue
        else:
            break

    pygame.quit()


def run_game(screen, clock, fonts):
    cols = WINDOW_WIDTH // CELL_SIZE
    rows = WINDOW_HEIGHT // CELL_SIZE

    snake = [(cols // 2 - i, rows // 2) for i in range(3)]
    direction = (1, 0)
    pending_dir = direction

    food = random_food_position(snake)
    food_pulse = 0.0

    particles = []

    score = 0
    speed = FPS

    paused = False

    while True:
        dt = clock.tick(speed) / 1000.0
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return 'quit'
                if event.key == pygame.K_p:
                    paused = not paused
                if event.key == pygame.K_UP:
                    pending_dir = (0, -1)
                if event.key == pygame.K_DOWN:
                    pending_dir = (0, 1)
                if event.key == pygame.K_LEFT:
                    pending_dir = (-1, 0)
                if event.key == pygame.K_RIGHT:
                    pending_dir = (1, 0)

        if paused:
            overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
            overlay.fill((20, 20, 30, 150))
            screen.blit(overlay, (0, 0))
            text = fonts['ui'].render('Paused - Press P to resume', True, (255, 255, 255))
            screen.blit(text, (WINDOW_WIDTH // 2 - text.get_width() // 2, WINDOW_HEIGHT // 2))
            pygame.display.flip()
            continue

        if (pending_dir[0] * -1, pending_dir[1] * -1) != direction:
            direction = pending_dir

        head = snake[0]
        new_head = (head[0] + direction[0], head[1] + direction[1])

        new_head = (new_head[0] % cols, new_head[1] % rows)

        if new_head in snake:
            return game_over_handler(screen, clock, fonts, score)

        snake.insert(0, new_head)

        if new_head == food:
            score += 1
            hx, hy = grid_to_pixels(new_head[0] + 0.5, new_head[1] + 0.5)
            for i in range(18):
                a = random.random() * math.pi * 2
                v = 100 + random.random() * 120
                vx = math.cos(a) * v
                vy = math.sin(a) * v
                color = (random.randint(200, 255), random.randint(120, 255), random.randint(120, 255))
                p = Particle((hx, hy), (vx, vy), color, 0.8 + random.random() * 0.6)
                particles.append(p)
            food = random_food_position(snake)
            speed = min(24, FPS + score // 4)
        else:
            snake.pop()

        for p in particles[:]:
            p.update(dt)
            if p.age >= p.lifetime:
                particles.remove(p)

        food_pulse += dt * 3.0

        screen.fill(BG_COLOR)
        draw_grid(screen)

        for p in particles:
            p.draw(screen)

        fx, fy = grid_to_pixels(food[0], food[1])
        cx = fx + CELL_SIZE // 2
        cy = fy + CELL_SIZE // 2
        pulse = (math.sin(food_pulse) + 1) / 2 * 6 + 6
        pygame.draw.circle(screen, (255, 230, 230), (cx, cy), int(pulse))
        pygame.draw.circle(screen, FOOD_COLOR, (cx, cy), CELL_SIZE // 2 - 2)

        for i, seg in enumerate(snake):
            x, y = grid_to_pixels(seg[0], seg[1])
            rect = pygame.Rect(x + 1, y + 1, CELL_SIZE - 2, CELL_SIZE - 2)
            color = SNAKE_HEAD if i == 0 else SNAKE_COLOR
            pygame.draw.rect(screen, color, rect, border_radius=6)

        score_surf = fonts['ui'].render(f"Score: {score}", True, (230, 230, 230))
        screen.blit(score_surf, (10, 10))

        credit = fonts['ui'].render(f"{CREATOR_NAME}", True, (190, 190, 210))
        screen.blit(credit, (WINDOW_WIDTH - credit.get_width() - 12, WINDOW_HEIGHT - 24))

        pygame.display.flip()


def game_over_handler(screen, clock, fonts, score):
    pygame.time.delay(300)
    return game_over_screen(screen, clock, fonts, score)


if __name__ == '__main__':
    main()
