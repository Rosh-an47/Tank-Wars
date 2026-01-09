import pygame
import sys
pygame.init()
window = pygame.display.set_mode((1000,680))
pygame.display.set_caption("Tank Wars!")
icon = pygame.image.load('logo.jpg')
pygame.display.set_icon(icon)
backgroundImg = pygame.image.load('back.png')
tank1Img = pygame.image.load('tank1.png')
tank2Img = pygame.image.load('tank2.png')
gameOverB1 = pygame.image.load('GameOverT1.webp')
gameOverB2 = pygame.image.load('GameOverT2.png')
class Tank:
    def __init__(self,x,y,width,height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.vel = 25
        self.hitbox = (self.x, self.y, 64, 64)
        self.health = 100
    
class Bullet:
    def __init__(self,x,y,radius,color,direction):
        self.x = x
        self.y = y
        self.radius = radius
        self.color = color
        self.vel = 18 * direction
    def draw(self,window):
        pygame.draw.circle(window, self.color, (self.x,self.y), self.radius)
    def move(self):
        self.x += self.vel

def reScreen():
    window.blit(backgroundImg, (0,0))
    tank1.hitbox = (tank1.x , tank1.y, 64, 60)
    tank2.hitbox = (tank2.x , tank2.y, 64, 60)
    window.blit(tank1Img, (tank1.x, tank1.y))
    window.blit(tank2Img, (tank2.x, tank2.y))
    pygame.draw.rect(window, (0,0,0), (20,20,200,40)) 
    pygame.draw.rect(window, (255,255,255), (20,20,200,40), 2)  
    pygame.draw.rect(window, (0,0,0), (790,20,200,40)) 
    pygame.draw.rect(window, (255,255,255), (790,20,200,40), 2)
    text = font.render(f"Health: {tank1.health}", 1, (255,255,255))
    window.blit(text, (30,20))
    text = font.render(f"Health: {tank2.health}", 1, (255,255,255))
    window.blit(text, (800,20))
    for bullet in bullets1:
        bullet.draw(window)
    for bullet in bullets2:
        bullet.draw(window)
    pygame.display.update()

font = pygame.font.SysFont('comicsans',30,True)
bullets1 = []
bullets2 = []
shoot1 = 0
shoot2 = 0
tank1 = Tank(80,440,64,64)
tank2 = Tank(900,240,64,64)
run = True
def gameOver(winner):
    if winner == "Tank 1":
        window.blit(gameOverB1, (0, 0)) 
    else:
        window.blit(gameOverB2, (0, 0))
    pygame.display.update()     
    tank1.health = 100
    tank2.health = 100 
    tank1.x = 80
    tank1.y = 440
    tank2.x = 900
    tank2.y = 240  
    t = 9
    while t > 0:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
        pygame.draw.rect(window, (0,0,0), (380,625,250,50))  
        pygame.draw.rect(window, (255,255,255), (380,625,250,50), 2)
        text = font.render(f"Restarts in: {t}", 1, (255,255,255))
        textRect = text.get_rect(center=(500,650))
        window.blit(text, textRect)
        t -= 1
        pygame.display.update() 
        pygame.time.delay(1000)
        if t == 0:
            bullets1.clear()
            bullets2.clear()
            return True

def gamePlay(run):
    global bullets1 
    global bullets2 
    global shoot1 
    global shoot2 
    global tank1 
    global tank2 
    while run:
        pygame.time.delay(100)
        window.fill("black")
        if shoot1 > 0:
            shoot1 += 1
        if shoot1 > 3:
            shoot1 = 0
        if shoot2 > 0:
            shoot2 += 1
        if shoot2 > 3:
            shoot2 = 0
        keys = pygame.key.get_pressed()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

        for bullet in bullets1:
            try:
                if bullet.y - bullet.radius < tank2.hitbox[1] + tank2.hitbox[3] and bullet.y + bullet.radius > tank2.hitbox[1]:
                    if len(bullets1) > 0:
                        if bullet.x + bullet.radius > tank2.hitbox[0]:
                            bullets1.pop(bullets1.index(bullet))
                            tank2.health -= 10
                            if tank2.health <= 0:
                                gameOver("Tank 1")
                if not 10 < bullet.x < 990:
                    if len(bullets2) > 0:
                        bullets1.pop(bullets1.index(bullet))
                bullet.move()
            except ValueError:
                continue
        for bullet in bullets2:
            try:
                if bullet.y - bullet.radius < tank1.hitbox[1] + tank1.hitbox[3] and bullet.y + bullet.radius > tank1.hitbox[1]:
                    if bullet.x < tank1.hitbox[0] + tank1.hitbox[2] :
                        if len(bullets2) > 0:
                            bullets2.pop(bullets2.index(bullet))
                            tank1.health -= 10
                            if tank1.health <= 0:
                                gameOver("Tank 2")                

                if not 10 < bullet.x < 990:
                    if len(bullets2) > 0:
                        bullets2.pop(bullets2.index(bullet))
                bullet.move()
            except ValueError:
                continue

        if keys[pygame.K_LEFT] and tank2.x > tank2.vel:
            tank2.x -= tank2.vel
        if keys[pygame.K_RIGHT] and  tank2.x < 1000 - tank2.width - tank2.vel:
            tank2.x += tank1.vel
        if keys[pygame.K_UP] and tank2.y > tank2.vel:
            tank2.y -= tank2.vel
        if keys[pygame.K_DOWN] and tank2.y < 680 - tank2.height - tank2.vel:
            tank2.y += tank2.vel

        if keys[pygame.K_a] and tank1.x > tank1.vel:
            tank1.x -= tank1.vel
        if keys[pygame.K_d] and  tank1.x < 1000  - tank1.width - tank1.vel:
            tank1.x += tank1.vel
        if keys[pygame.K_w] and tank1.y > tank1.vel:
            tank1.y -= tank1.vel
        if keys[pygame.K_s] and tank1.y < 680 - tank1.height - tank1.vel:
            tank1.y += tank1.vel
        
        if keys[pygame.K_LSHIFT] and shoot1 == 0:
            if (len(bullets1)<7):
                bullets1.append(Bullet(tank1.x + tank1.width // 2, tank1.y + tank1.height // 2, 7, (255, 0, 0), 1))
            shoot1 = 1
        if keys[pygame.K_RCTRL] and shoot2 == 0:
            if (len(bullets2) < 7):
                bullets2.append(Bullet(tank2.x + tank2.width // 2, tank2.y + tank2.height // 2, 7, (0, 0, 255), -1))
            shoot2 = 1

        reScreen()
        pygame.display.update()
gamePlay(run)
pygame.quit()