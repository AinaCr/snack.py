import pygame

pygame.init()

window = pygame.display.set_mode((800, 800))
pygame.display.set_caption("My Game")

clock = pygame.time.Clock()

running = True
move = False
direction = "right"

block = 40


class Snake:
    def __init__(self, tail1, tail2, tail3):
        self.__posX = 120
        self.__posY = 0
    
        self.__head = pygame.Rect(self.__posX, self.__posY, block, block)
        self.__tail1 = pygame.Rect(tail1, 0, block, block)
        self.__tail2 = pygame.Rect(tail2, 0, block, block)
        self.__tail3 = pygame.Rect(tail3, 0, block, block)

    def drawHead(self):
        pygame.draw.rect(window, (251, 43, 45), self.__head)

    def drawTail(self):
        pygame.draw.rect(window, (43, 95, 251), self.__tail1)
        pygame.draw.rect(window, (43, 95, 251), self.__tail2)
        pygame.draw.rect(window, (43, 95, 251), self.__tail3)

    def moveHead(self):
        self.__posX += block
        self.__head.x = self.__posX

    def downMove(self):
        self.__posY += block
        self.__head.y = self.__posY
    def upMove(self):
        self.__posY -= block
        self.__head.y = self.__posY

    def leftMove(self):
        self.__posX -= block
        self.__head.x = self.__posX

    def moveTail(self):
        self


    def resetPos(self):
        if self.__head.x >= 800:
            self.__posX = 0
            self.__head.x = self.__posX
        if self.__head.y >= 800:
            self.__posY = 0
            self.__head.y = self.__posY
        if self.__head.x < 0:
            self.__posX = 800 - 40
            self.__head.x = self.__posX
        if self.__head.y < 0:
            self.__posY = 800 - 40
            self.__head.y = self.__posY


snake1 = Snake(0, 40, 80)


while running:
    if move and direction == "right":
        snake1.moveHead()
        snake1.resetPos()

    if move and direction == "down":
        snake1.downMove()
        snake1.resetPos()

    if move and direction == "up":
        snake1.upMove()
        snake1.resetPos()
    if move and direction == "left":
        snake1.leftMove()
        snake1.resetPos()


    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                move = True
                direction = "left"
            if event.key == pygame.K_UP:
                move = True
                direction = "up"
            if event.key == pygame.K_RIGHT:
                move = True
                direction = "right"
            if event.key == pygame.K_DOWN:
                move = True
                direction = "down"

    window.fill((0, 0, 0))

    snake1.drawHead()
    snake1.drawTail()

    pygame.display.update()
    clock.tick(10)