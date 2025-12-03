import pygame
import random
import math

# 初始化 Pygame
pygame.init()

# 游戏常量
CELL_SIZE = 30
GRID_WIDTH = 28
GRID_HEIGHT = 31
WINDOW_WIDTH = CELL_SIZE * GRID_WIDTH
WINDOW_HEIGHT = CELL_SIZE * GRID_HEIGHT
FPS = 60

# 颜色定义
BLACK = (0, 0, 0)
YELLOW = (255, 255, 0)
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
PINK = (255, 192, 203)
CYAN = (0, 255, 255)
ORANGE = (255, 165, 0)
WALL_COLOR = (0, 0, 139)

# 游戏地图 (1 = 墙, 0 = 豆子, 2 = 大豆子, 3 = 空)
MAP = [
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
    [1,0,0,0,0,0,0,0,0,0,0,0,0,1,1,0,0,0,0,0,0,0,0,0,0,0,0,1],
    [1,0,1,1,1,1,0,1,1,1,1,1,0,1,1,0,1,1,1,1,1,0,1,1,1,1,0,1],
    [1,2,1,1,1,1,0,1,1,1,1,1,0,1,1,0,1,1,1,1,1,0,1,1,1,1,2,1],
    [1,0,1,1,1,1,0,1,1,1,1,1,0,1,1,0,1,1,1,1,1,0,1,1,1,1,0,1],
    [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
    [1,0,1,1,1,1,0,1,1,0,1,1,1,1,1,1,1,1,0,1,1,0,1,1,1,1,0,1],
    [1,0,1,1,1,1,0,1,1,0,1,1,1,1,1,1,1,1,0,1,1,0,1,1,1,1,0,1],
    [1,0,0,0,0,0,0,1,1,0,0,0,0,1,1,0,0,0,0,1,1,0,0,0,0,0,0,1],
    [1,1,1,1,1,1,0,1,1,1,1,1,3,1,1,3,1,1,1,1,1,0,1,1,1,1,1,1],
    [1,1,1,1,1,1,0,1,1,1,1,1,3,1,1,3,1,1,1,1,1,0,1,1,1,1,1,1],
    [1,1,1,1,1,1,0,1,1,3,3,3,3,3,3,3,3,3,3,1,1,0,1,1,1,1,1,1],
    [1,1,1,1,1,1,0,1,1,3,1,1,1,3,3,1,1,1,3,1,1,0,1,1,1,1,1,1],
    [1,1,1,1,1,1,0,1,1,3,1,3,3,3,3,3,3,1,3,1,1,0,1,1,1,1,1,1],
    [3,3,3,3,3,3,0,3,3,3,1,3,3,3,3,3,3,1,3,3,3,0,3,3,3,3,3,3],
    [1,1,1,1,1,1,0,1,1,3,1,3,3,3,3,3,3,1,3,1,1,0,1,1,1,1,1,1],
    [1,1,1,1,1,1,0,1,1,3,1,1,1,1,1,1,1,1,3,1,1,0,1,1,1,1,1,1],
    [1,1,1,1,1,1,0,1,1,3,3,3,3,3,3,3,3,3,3,1,1,0,1,1,1,1,1,1],
    [1,1,1,1,1,1,0,1,1,3,1,1,1,1,1,1,1,1,3,1,1,0,1,1,1,1,1,1],
    [1,1,1,1,1,1,0,1,1,3,1,1,1,1,1,1,1,1,3,1,1,0,1,1,1,1,1,1],
    [1,0,0,0,0,0,0,0,0,0,0,0,0,1,1,0,0,0,0,0,0,0,0,0,0,0,0,1],
    [1,0,1,1,1,1,0,1,1,1,1,1,0,1,1,0,1,1,1,1,1,0,1,1,1,1,0,1],
    [1,0,1,1,1,1,0,1,1,1,1,1,0,1,1,0,1,1,1,1,1,0,1,1,1,1,0,1],
    [1,2,0,0,1,1,0,0,0,0,0,0,0,3,3,0,0,0,0,0,0,0,1,1,0,0,2,1],
    [1,1,1,0,1,1,0,1,1,0,1,1,1,1,1,1,1,1,0,1,1,0,1,1,0,1,1,1],
    [1,1,1,0,1,1,0,1,1,0,1,1,1,1,1,1,1,1,0,1,1,0,1,1,0,1,1,1],
    [1,0,0,0,0,0,0,1,1,0,0,0,0,1,1,0,0,0,0,1,1,0,0,0,0,0,0,1],
    [1,0,1,1,1,1,1,1,1,1,1,1,0,1,1,0,1,1,1,1,1,1,1,1,1,1,0,1],
    [1,0,1,1,1,1,1,1,1,1,1,1,0,1,1,0,1,1,1,1,1,1,1,1,1,1,0,1],
    [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
]

class Pacman:
    def __init__(self, x, y):
        self.grid_x = x
        self.grid_y = y
        self.pixel_x = x * CELL_SIZE + CELL_SIZE // 2
        self.pixel_y = y * CELL_SIZE + CELL_SIZE // 2
        self.direction = 0  # 0=右, 1=下, 2=左, 3=上
        self.next_direction = 0
        self.speed = 2
        self.mouth_angle = 0
        self.mouth_open = True
        
    def update(self):
        # 动画
        self.mouth_angle += 5
        if self.mouth_angle >= 360:
            self.mouth_angle = 0
            self.mouth_open = not self.mouth_open
        
        # 尝试改变方向
        if self.can_move(self.next_direction):
            self.direction = self.next_direction
        
        # 移动
        if self.can_move(self.direction):
            if self.direction == 0:  # 右
                self.pixel_x += self.speed
            elif self.direction == 1:  # 下
                self.pixel_y += self.speed
            elif self.direction == 2:  # 左
                self.pixel_x -= self.speed
            elif self.direction == 3:  # 上
                self.pixel_y -= self.speed
            
            # 更新网格位置
            self.grid_x = int(self.pixel_x // CELL_SIZE)
            self.grid_y = int(self.pixel_y // CELL_SIZE)
            
            # 隧道效果（左右边界）
            if self.pixel_x < 0:
                self.pixel_x = WINDOW_WIDTH
            elif self.pixel_x > WINDOW_WIDTH:
                self.pixel_x = 0
    
    def can_move(self, direction):
        next_x, next_y = self.grid_x, self.grid_y
        
        if direction == 0:  # 右
            next_x += 1
        elif direction == 1:  # 下
            next_y += 1
        elif direction == 2:  # 左
            next_x -= 1
        elif direction == 3:  # 上
            next_y -= 1
        
        # 边界检查（允许隧道）
        if next_x < 0 or next_x >= GRID_WIDTH:
            return True
        
        if next_y < 0 or next_y >= GRID_HEIGHT:
            return False
        
        # 检查是否为墙
        return MAP[next_y][next_x] != 1
    
    def draw(self, screen):
        radius = CELL_SIZE // 2 - 2
        center = (int(self.pixel_x), int(self.pixel_y))
        
        if self.mouth_open:
            start_angle = 0
            if self.direction == 0:  # 右
                start_angle = 30
            elif self.direction == 1:  # 下
                start_angle = 120
            elif self.direction == 2:  # 左
                start_angle = 210
            elif self.direction == 3:  # 上
                start_angle = 300
            
            pygame.draw.circle(screen, YELLOW, center, radius)
            pygame.draw.polygon(screen, BLACK, [
                center,
                (center[0] + radius * math.cos(math.radians(start_angle)),
                 center[1] - radius * math.sin(math.radians(start_angle))),
                (center[0] + radius * math.cos(math.radians(start_angle + 60)),
                 center[1] - radius * math.sin(math.radians(start_angle + 60)))
            ])
        else:
            pygame.draw.circle(screen, YELLOW, center, radius)

class Ghost:
    def __init__(self, x, y, color):
        self.grid_x = x
        self.grid_y = y
        self.pixel_x = x * CELL_SIZE + CELL_SIZE // 2
        self.pixel_y = y * CELL_SIZE + CELL_SIZE // 2
        self.direction = random.randint(0, 3)
        self.speed = 1.5
        self.color = color
        self.scared = False
        self.scared_timer = 0
        
    def update(self, pacman):
        # 更新受惊状态
        if self.scared:
            self.scared_timer -= 1
            if self.scared_timer <= 0:
                self.scared = False
        
        # 简单的AI：随机移动，偶尔朝向吃豆人
        if random.random() < 0.1 or not self.can_move(self.direction):
            # 选择新方向
            possible_dirs = []
            for d in range(4):
                if self.can_move(d):
                    possible_dirs.append(d)
            
            if possible_dirs:
                if self.scared:
                    # 受惊时远离吃豆人
                    best_dir = possible_dirs[0]
                    max_dist = 0
                    for d in possible_dirs:
                        next_x, next_y = self.grid_x, self.grid_y
                        if d == 0: next_x += 1
                        elif d == 1: next_y += 1
                        elif d == 2: next_x -= 1
                        elif d == 3: next_y -= 1
                        dist = abs(next_x - pacman.grid_x) + abs(next_y - pacman.grid_y)
                        if dist > max_dist:
                            max_dist = dist
                            best_dir = d
                    self.direction = best_dir
                else:
                    # 正常时靠近吃豆人
                    best_dir = possible_dirs[0]
                    min_dist = float('inf')
                    for d in possible_dirs:
                        next_x, next_y = self.grid_x, self.grid_y
                        if d == 0: next_x += 1
                        elif d == 1: next_y += 1
                        elif d == 2: next_x -= 1
                        elif d == 3: next_y -= 1
                        dist = abs(next_x - pacman.grid_x) + abs(next_y - pacman.grid_y)
                        if dist < min_dist:
                            min_dist = dist
                            best_dir = d
                    self.direction = best_dir
        
        # 移动
        if self.can_move(self.direction):
            if self.direction == 0:  # 右
                self.pixel_x += self.speed
            elif self.direction == 1:  # 下
                self.pixel_y += self.speed
            elif self.direction == 2:  # 左
                self.pixel_x -= self.speed
            elif self.direction == 3:  # 上
                self.pixel_y -= self.speed
            
            # 更新网格位置
            self.grid_x = int(self.pixel_x // CELL_SIZE)
            self.grid_y = int(self.pixel_y // CELL_SIZE)
            
            # 隧道效果
            if self.pixel_x < 0:
                self.pixel_x = WINDOW_WIDTH
            elif self.pixel_x > WINDOW_WIDTH:
                self.pixel_x = 0
    
    def can_move(self, direction):
        next_x, next_y = self.grid_x, self.grid_y
        
        if direction == 0:  # 右
            next_x += 1
        elif direction == 1:  # 下
            next_y += 1
        elif direction == 2:  # 左
            next_x -= 1
        elif direction == 3:  # 上
            next_y -= 1
        
        if next_x < 0 or next_x >= GRID_WIDTH:
            return True
        
        if next_y < 0 or next_y >= GRID_HEIGHT:
            return False
        
        return MAP[next_y][next_x] != 1
    
    def draw(self, screen):
        radius = CELL_SIZE // 2 - 2
        center = (int(self.pixel_x), int(self.pixel_y))
        color = (0, 0, 255) if self.scared else self.color
        
        # 身体
        pygame.draw.circle(screen, color, center, radius)
        
        # 底部波浪
        points = []
        for i in range(5):
            x = center[0] - radius + (i * radius * 2 // 4)
            y = center[1] + radius
            if i % 2 == 0:
                y -= 5
            points.append((x, y))
        pygame.draw.polygon(screen, color, [
            (center[0] - radius, center[1] + radius),
            *points,
            (center[0] + radius, center[1] + radius)
        ])
        
        # 眼睛
        eye_size = 3
        pygame.draw.circle(screen, WHITE, (center[0] - 5, center[1] - 3), eye_size)
        pygame.draw.circle(screen, WHITE, (center[0] + 5, center[1] - 3), eye_size)
        pygame.draw.circle(screen, BLACK, (center[0] - 5, center[1] - 3), 1)
        pygame.draw.circle(screen, BLACK, (center[0] + 5, center[1] - 3), 1)

class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT + 50))
        pygame.display.set_caption("吃豆人游戏")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 24)
        
        # 初始化角色
        self.pacman = Pacman(14, 23)
        self.ghosts = [
            Ghost(13, 11, RED),
            Ghost(14, 11, PINK),
            Ghost(13, 12, CYAN),
            Ghost(14, 12, ORANGE)
        ]
        
        self.score = 0
        self.lives = 3
        self.game_over = False
        self.paused = False
        
        # 计算总豆子数
        self.total_dots = sum(row.count(0) + row.count(2) for row in MAP)
        self.dots_eaten = 0
    
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return False
                elif event.key == pygame.K_p:
                    self.paused = not self.paused
                elif event.key == pygame.K_r and self.game_over:
                    self.__init__()  # 重新开始
                elif not self.paused and not self.game_over:
                    if event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                        self.pacman.next_direction = 0
                    elif event.key == pygame.K_DOWN or event.key == pygame.K_s:
                        self.pacman.next_direction = 1
                    elif event.key == pygame.K_LEFT or event.key == pygame.K_a:
                        self.pacman.next_direction = 2
                    elif event.key == pygame.K_UP or event.key == pygame.K_w:
                        self.pacman.next_direction = 3
        return True
    
    def update(self):
        if self.paused or self.game_over:
            return
        
        # 更新吃豆人
        self.pacman.update()
        
        # 检查吃豆子
        if MAP[self.pacman.grid_y][self.pacman.grid_x] == 0:
            MAP[self.pacman.grid_y][self.pacman.grid_x] = 3
            self.score += 10
            self.dots_eaten += 1
        elif MAP[self.pacman.grid_y][self.pacman.grid_x] == 2:
            MAP[self.pacman.grid_y][self.pacman.grid_x] = 3
            self.score += 50
            self.dots_eaten += 1
            # 让所有幽灵受惊
            for ghost in self.ghosts:
                ghost.scared = True
                ghost.scared_timer = 300  # 5秒（60fps * 5）
        
        # 更新幽灵
        for ghost in self.ghosts:
            ghost.update(self.pacman)
        
        # 检查碰撞
        for ghost in self.ghosts:
            if (abs(self.pacman.pixel_x - ghost.pixel_x) < CELL_SIZE // 2 and
                abs(self.pacman.pixel_y - ghost.pixel_y) < CELL_SIZE // 2):
                if ghost.scared:
                    # 吃掉幽灵
                    ghost.grid_x = 13 + random.randint(-1, 1)
                    ghost.grid_y = 11
                    ghost.pixel_x = ghost.grid_x * CELL_SIZE + CELL_SIZE // 2
                    ghost.pixel_y = ghost.grid_y * CELL_SIZE + CELL_SIZE // 2
                    ghost.scared = False
                    self.score += 200
                else:
                    # 被幽灵抓住
                    self.lives -= 1
                    if self.lives <= 0:
                        self.game_over = True
                    else:
                        # 重置位置
                        self.pacman.grid_x = 14
                        self.pacman.grid_y = 23
                        self.pacman.pixel_x = self.pacman.grid_x * CELL_SIZE + CELL_SIZE // 2
                        self.pacman.pixel_y = self.pacman.grid_y * CELL_SIZE + CELL_SIZE // 2
                        for g in self.ghosts:
                            g.grid_x = 13 + random.randint(-1, 1)
                            g.grid_y = 11
                            g.pixel_x = g.grid_x * CELL_SIZE + CELL_SIZE // 2
                            g.pixel_y = g.grid_y * CELL_SIZE + CELL_SIZE // 2
        
        # 检查胜利
        if self.dots_eaten >= self.total_dots:
            self.game_over = True
    
    def draw_map(self):
        for y in range(GRID_HEIGHT):
            for x in range(GRID_WIDTH):
                rect = pygame.Rect(x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
                if MAP[y][x] == 1:
                    pygame.draw.rect(self.screen, WALL_COLOR, rect)
                    pygame.draw.rect(self.screen, BLUE, rect, 1)
                elif MAP[y][x] == 0:
                    pygame.draw.circle(self.screen, YELLOW,
                                     (x * CELL_SIZE + CELL_SIZE // 2,
                                      y * CELL_SIZE + CELL_SIZE // 2), 2)
                elif MAP[y][x] == 2:
                    pygame.draw.circle(self.screen, YELLOW,
                                     (x * CELL_SIZE + CELL_SIZE // 2,
                                      y * CELL_SIZE + CELL_SIZE // 2), 5)
    
    def draw(self):
        self.screen.fill(BLACK)
        
        # 绘制地图
        self.draw_map()
        
        # 绘制角色
        if not self.game_over:
            self.pacman.draw(self.screen)
            for ghost in self.ghosts:
                ghost.draw(self.screen)
        
        # 绘制UI
        score_text = self.font.render(f"得分: {self.score}", True, WHITE)
        lives_text = self.font.render(f"生命: {self.lives}", True, WHITE)
        self.screen.blit(score_text, (10, WINDOW_HEIGHT + 5))
        self.screen.blit(lives_text, (200, WINDOW_HEIGHT + 5))
        
        if self.paused:
            pause_text = self.font.render("暂停 (按P继续)", True, WHITE)
            text_rect = pause_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2))
            self.screen.blit(pause_text, text_rect)
        
        if self.game_over:
            if self.dots_eaten >= self.total_dots:
                game_over_text = self.font.render("恭喜！你赢了！", True, YELLOW)
            else:
                game_over_text = self.font.render("游戏结束！", True, RED)
            restart_text = self.small_font.render("按R重新开始", True, WHITE)
            
            text_rect = game_over_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2))
            restart_rect = restart_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 40))
            
            self.screen.blit(game_over_text, text_rect)
            self.screen.blit(restart_text, restart_rect)
        
        pygame.display.flip()
    
    def run(self):
        running = True
        while running:
            running = self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)
        
        pygame.quit()

if __name__ == "__main__":
    game = Game()
    game.run()


