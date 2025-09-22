import pygame

def main():
    pygame.init()
    screen_width , screen_height = 500,500
    screen = pygame.display.set_mode((screen_width,screen_height))
    pygame.display.set_caption('color changing sprite')

    sprite_width,sprite_height =60,60

    #Sprite 1
    x1,y1=30,30
    #sprite 2
    x2,y2=180,180
    
    clock = pygame.time.Clock()
    done = False
    
    while not done:
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                done=True

        keys = pygame.key.get_pressed()

        #Sprite 1(up_arrow,down_arrow,right_arrow,left_arrow)
        if keys[pygame.K_LEFT]:  x1 -= 1
        if keys[pygame.K_RIGHT]: x1 += 1
        if keys[pygame.K_UP]:    y1 -= 1
        if keys[pygame.K_DOWN]:  y1 += 1

        # Sprite 2(WASD)
        if keys[pygame.K_a]: x2 -= 1
        if keys[pygame.K_d]: x2 += 1
        if keys[pygame.K_w]: y2 -= 1
        if keys[pygame.K_s]: y2 += 1



        x1 = max(0, min(x1, screen_width - sprite_width))
        y1 = max(0, min(y1, screen_height - sprite_height))
        x2 = max(0, min(x2, screen_width - sprite_width))
        y2 = max(0, min(y2, screen_height - sprite_height))
        

        screen.fill((0, 0, 0))  # Black background
        pygame.draw.rect(screen, (255, 0, 0), (x1, y1, sprite_width, sprite_height))  # Red square
        pygame.draw.rect(screen, (0, 0, 255), (x2, y2, sprite_width, sprite_height))

        
        pygame.display.flip()
        clock.tick(120)

    pygame.quit()

if __name__ == "__main__":
    main()