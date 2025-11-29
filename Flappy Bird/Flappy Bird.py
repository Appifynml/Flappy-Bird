import pygame
import random
pygame.init()
import os

WIDTH, HEIGHT = (1000, 500)
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Brid!!!")
pygame.display.set_icon(pygame.image.load(os.path.join("C:\\Users\\Pawan Kumar\\Documents\\Programming Files\\Python\\imgs\\icon.png")))

BG = pygame.image.load(os.path.join("C:\\Users\\Pawan Kumar\\Documents\\Programming Files\\Python\\imgs\\bg.png"))
BASE = pygame.image.load(os.path.join("C:\\Users\\Pawan Kumar\\Documents\\Programming Files\\Python\\imgs\\base.png"))

class Pipe:
    def __init__(self, x):
        self.x = x
        self.vel = 2
        self.bottom = 0
        self.passed = False
        self.y = random.randrange(-290, -10)
        self.lower_pipe = pygame.image.load(os.path.join("C:\\Users\\Pawan Kumar\\Documents\\Programming Files\\Python\\imgs\\pipe.png"))
        self.upper_pipe = pygame.transform.rotate(self.lower_pipe, 180)
        self.image = [self.upper_pipe, self.lower_pipe]
        self.bottom = self.y + 430
    
    def draw(self, window):
        window.blit(self.image[0], (self.x, self.y))
        window.blit(self.image[1], (self.x, self.y + 430))

    def collide(self, bird):
        bird_mask = bird.get_mask()
        top_mask = pygame.mask.from_surface(self.upper_pipe)
        bottom_mask = pygame.mask.from_surface(self.lower_pipe)

        top_offset = (self.x - bird.x, self.y - round(bird.y))
        bottom_offset = (self.x - bird.x, self.bottom - round(bird.y))

        t_point = bird_mask.overlap(top_mask, top_offset)
        b_point = bird_mask.overlap(bottom_mask, bottom_offset)

        if t_point or b_point or bird.y <= 0:
            bird.clicked = False
            return True
        return False

    def move(self):
        self.x -= self.vel

    def pipe_pos(self):
        if int(self.lower_pipe.get_height()) > HEIGHT - 100:
            self.y = self.y - 90

class Bird:
    def __init__(self, x, y, window):
        self.x = x
        self.y = y
        self.index = 0
        self.vel = 7
        self.image = []
        self.counter = 0
        self.clicked = False
        self.passed = True
        self.window = window
        for i in range(1, 4):
            img = pygame.image.load(os.path.join(f"C:\\Users\\Pawan Kumar\\Documents\\Programming Files\\Python\\imgs\\bird{i}.png"))
            self.images = img
            self.image.append(self.images)

    def jump(self):
        self.y += 3
        mouse_pressed = pygame.mouse.get_pressed()
        if mouse_pressed[0]:
            self.y -= self.vel
            self.clicked = True
        else:
            self.clicked = False

    def update(self, score):
        if self.passed:
            self.counter += 1
            cool_down_counter = 35
            if self.counter >= cool_down_counter:
                self.index += 1
                self.counter = 0
            if self.index >= len(self.image):
                self.index = 0

    def draw(self):
        self.window.blit(self.image[self.index], (self.x, self.y))

    def get_mask(self):
        return pygame.mask.from_surface(self.image[self.index])
    
    def score(self, pipe, Score):
        if self.x > pipe.x:
            Score += 1
    
    @staticmethod
    def lost(lost_font):
        lost = lost_font.render("You Lost!", True, (255, 255, 255))
        WIN.blit(lost, (WIDTH//2 - 320, HEIGHT/2 - 150))
      
def main():
    x = 0
    SCORE = 0
    VEL = 2
    passed = True
    run = True
    pipes = [Pipe(WIDTH + 10)]
    bird = Bird(30, HEIGHT//2 - 110, WIN)
    lost_font = pygame.font.SysFont("comicsansms", 150, bold= True, italic= True)
    main_font = pygame.font.SysFont("comicsansms", 50, bold= True, italic= True)

    def redraw(bird, lost_font, win, pipes, passed):   
        #Bird attributes
        bird.draw()
        bird.update(SCORE)
        bird.score(pipes[0], SCORE)

        #Pipe Drawing
        for pipe in pipes:
            pipe.draw(win)

        #Game Over
        if bird.y >= 0 and bird.y <= HEIGHT - 125:
            bird.jump()
        else:
            bird.y += 5
            bird.clicked = False
            bird.vel = 0

        if bird.y >= HEIGHT - 125:
            bird.y = HEIGHT - 125
    
            bird.vel, bird.passed, passed = (0, False, False)
            bird.lost(lost_font)

    while run:     
        #Drawing the Background
        WIN.blit(BG, (0, 0))

        #Game Settings
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                pygame.quit()
        
        #Redraw window
        redraw(bird, lost_font, WIN, pipes, passed)

        #Drawing the score
        score = main_font.render(f"SCORE: {SCORE}", True, (255, 255, 255))
        WIN.blit(score, (WIDTH/2 - 60, 10))

        add_pipe = False
        pac = False
        rem = []
        if passed:
            for pipe in pipes:
                if pipe.collide(bird):
                    VEL = 0
                    if bird.y <= HEIGHT - 100:
                        bird.y += 5
                        bird.vel, bird.passed, passed = (0, False, False)
                    break;
                
                if pipe.x + pipe.upper_pipe.get_width() <= 0:
                    rem.append(pipe)
                if not pipe.passed and pipe.x < WIDTH - 200:
                    pipe.passed = True
                    add_pipe = True

                pipe.move()
                pipe.pipe_pos()

        if add_pipe:
            SCORE += 1
            pipes.append(Pipe(WIDTH + 10))
        for r in rem:
            pipes.remove(r)

        #Adding scrolling base
        WIN.blit(BASE, (x, HEIGHT - 100))
        x -= VEL
        if abs(x) > 25:
            x = 0

        pygame.display.update()

if __name__ == "__main__":
    main()