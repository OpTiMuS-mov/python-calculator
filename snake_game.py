#!/usr/bin/env python3
"""
2D Snake Game
=============
A classic snake game built with pygame.

Controls:
  Arrow Keys / WASD  - Move
  SPACE              - Pause
  ENTER              - Restart (on game over)
  ESC / Q            - Quit

Install dependency:
  pip install pygame
"""

import pygame
import random
import sys

# ─── Config ──────────────────────────────────────────────────────────────────

CELL       = 20
COLS       = 30
ROWS       = 25
WIDTH      = COLS * CELL
HEIGHT     = ROWS * CELL
FPS        = 10

# Colors
BLACK      = (0, 0, 0)
DARK_GRAY  = (20, 20, 20)
GRAY       = (40, 40, 40)
WHITE      = (255, 255, 255)
GREEN      = (0, 200, 0)
DARK_GREEN = (0, 155, 0)
RED        = (220, 40, 40)
YELLOW     = (255, 215, 0)
CYAN       = (0, 200, 200)

UP    = (0, -1)
DOWN  = (0, 1)
LEFT  = (-1, 0)
RIGHT = (1, 0)

DIRECTIONS = {
    pygame.K_UP: UP,    pygame.K_w: UP,
    pygame.K_DOWN: DOWN,  pygame.K_s: DOWN,
    pygame.K_LEFT: LEFT,  pygame.K_a: LEFT,
    pygame.K_RIGHT: RIGHT, pygame.K_d: RIGHT,
}

OPPOSITE = {UP: DOWN, DOWN: UP, LEFT: RIGHT, RIGHT: LEFT}


# ─── Game State ──────────────────────────────────────────────────────────────

class SnakeGame:
    def __init__(self, screen):
        self.screen = screen
        self.font_large = pygame.font.SysFont("consolas", 48, bold=True)
        self.font_med   = pygame.font.SysFont("consolas", 28)
        self.font_small = pygame.font.SysFont("consolas", 18)
        self.reset()

    def reset(self):
        mid = (COLS // 2, ROWS // 2)
        self.snake    = [mid, (mid[0] - 1, mid[1]), (mid[0] - 2, mid[1])]
        self.direction = RIGHT
        self.next_dir  = RIGHT
        self.food      = self._spawn_food()
        self.score     = 0
        self.high_score = getattr(self, "high_score", 0)
        self.game_over = False
        self.paused    = False

    def _spawn_food(self):
        while True:
            pos = (random.randint(0, COLS - 1), random.randint(0, ROWS - 1))
            if pos not in self.snake:
                return pos

    def handle_input(self, event):
        if event.type == pygame.KEYDOWN:
            if self.game_over:
                if event.key in (pygame.K_RETURN, pygame.K_SPACE):
                    self.reset()
                elif event.key in (pygame.K_ESCAPE, pygame.K_q):
                    return False
                return True

            if event.key in (pygame.K_ESCAPE, pygame.K_q):
                return False

            if event.key == pygame.K_SPACE:
                self.paused = not self.paused
                return True

            if self.paused:
                return True

            if event.key in DIRECTIONS:
                new_dir = DIRECTIONS[event.key]
                if new_dir != OPPOSITE.get(self.direction):
                    self.next_dir = new_dir
        return True

    def update(self):
        if self.game_over or self.paused:
            return

        self.direction = self.next_dir
        hx, hy = self.snake[0]
        dx, dy = self.direction
        new_head = (hx + dx, hy + dy)

        # Wall collision
        nx, ny = new_head
        if nx < 0 or nx >= COLS or ny < 0 or ny >= ROWS:
            self._die()
            return

        # Self collision
        if new_head in self.snake:
            self._die()
            return

        self.snake.insert(0, new_head)

        if new_head == self.food:
            self.score += 10
            self.food = self._spawn_food()
        else:
            self.snake.pop()

    def _die(self):
        self.game_over = True
        if self.score > self.high_score:
            self.high_score = self.score

    def draw(self):
        self.screen.fill(BLACK)
        self._draw_grid()

        if self.game_over:
            self._draw_game_over()
        elif self.paused:
            self._draw_paused()
        else:
            self._draw_snake()
            self._draw_food()

        self._draw_hud()
        pygame.display.flip()

    def _draw_grid(self):
        for x in range(0, WIDTH, CELL):
            pygame.draw.line(self.screen, DARK_GRAY, (x, 0), (x, HEIGHT))
        for y in range(0, HEIGHT, CELL):
            pygame.draw.line(self.screen, DARK_GRAY, (0, y), (WIDTH, y))

    def _draw_snake(self):
        for i, (x, y) in enumerate(self.snake):
            rect = pygame.Rect(x * CELL, y * CELL, CELL, CELL)
            color = GREEN if i == 0 else DARK_GREEN
            pygame.draw.rect(self.screen, color, rect, border_radius=4)
            pygame.draw.rect(self.screen, BLACK, rect, 1, border_radius=4)

        # Eyes on head
        hx, hy = self.snake[0]
        cx = hx * CELL + CELL // 2
        cy = hy * CELL + CELL // 2
        dx, dy = self.direction
        eye_offset = 3
        if self.direction in (UP, DOWN):
            e1 = (cx - eye_offset, cy + dy * 2)
            e2 = (cx + eye_offset, cy + dy * 2)
        else:
            e1 = (cx + dx * 2, cy - eye_offset)
            e2 = (cx + dx * 2, cy + eye_offset)
        pygame.draw.circle(self.screen, WHITE, e1, 2)
        pygame.draw.circle(self.screen, WHITE, e2, 2)

    def _draw_food(self):
        x, y = self.food
        cx = x * CELL + CELL // 2
        cy = y * CELL + CELL // 2
        pygame.draw.circle(self.screen, RED, (cx, cy), CELL // 2 - 2)
        # Shine
        pygame.draw.circle(self.screen, YELLOW, (cx - 2, cy - 2), 3)

    def _draw_hud(self):
        score_text = self.font_small.render(f"SCORE: {self.score}", True, WHITE)
        hi_text    = self.font_small.render(f"HIGH: {self.high_score}", True, CYAN)
        self.screen.blit(score_text, (10, 5))
        self.screen.blit(hi_text, (WIDTH - hi_text.get_width() - 10, 5))

    def _draw_center_text(self, lines, color):
        total_height = sum(self.font_large.get_height() if i == 0 else self.font_med.get_height() for i, _ in enumerate(lines))
        y = (HEIGHT - total_height) // 2
        for i, (text, font) in enumerate(lines):
            rendered = font.render(text, True, color)
            x = (WIDTH - rendered.get_width()) // 2
            self.screen.blit(rendered, (x, y))
            y += font.get_height() + 10

    def _draw_game_over(self):
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 150))
        self.screen.blit(overlay, (0, 0))

        lines = [
            ("GAME OVER", self.font_large, RED),
            (f"Score: {self.score}", self.font_med, WHITE),
            ("Press ENTER to restart", self.font_small, YELLOW),
            ("Press ESC to quit", self.font_small, WHITE),
        ]
        total_h = sum(f.get_height() + 10 for _, f, _ in lines)
        y = (HEIGHT - total_h) // 2
        for text, font, col in lines:
            rendered = font.render(text, True, col)
            x = (WIDTH - rendered.get_width()) // 2
            self.screen.blit(rendered, (x, y))
            y += font.get_height() + 10

    def _draw_paused(self):
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 120))
        self.screen.blit(overlay, (0, 0))

        text = self.font_large.render("PAUSED", True, YELLOW)
        x = (WIDTH - text.get_width()) // 2
        y = (HEIGHT - text.get_height()) // 2
        self.screen.blit(text, (x, y))

        sub = self.font_small.render("Press SPACE to resume", True, WHITE)
        self.screen.blit(sub, ((WIDTH - sub.get_width()) // 2, y + 60))


# ─── Main ────────────────────────────────────────────────────────────────────

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Snake Game")
    clock = pygame.time.Clock()

    game = SnakeGame(screen)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if not game.handle_input(event):
                    running = False

        game.update()
        game.draw()
        clock.tick(FPS)

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
