import pygame
import random

SIZE = 4
TILE_SIZE = 120
WINDOW_SIZE = SIZE * TILE_SIZE

pygame.init()
screen = pygame.display.set_mode((WINDOW_SIZE, WINDOW_SIZE))
pygame.display.set_caption("pig 2048")

tile_images = {
    0: pygame.image.load("/Users/chloe/Desktop/pig_2048/images/blank_white.jpg"),
    2: pygame.image.load("/Users/chloe/Desktop/pig_2048/images/cute_pig.jpeg"),
    4: pygame.image.load("/Users/chloe/Desktop/pig_2048/images/peppa_guitar.jpeg"),
    8: pygame.image.load("/Users/chloe/Desktop/pig_2048/images/pig_flute.webp"),
    16: pygame.image.load("/Users/chloe/Desktop/pig_2048/images/chris_p_bacon.webp"),
    32: pygame.image.load("/Users/chloe/Desktop/pig_2048/images/cute_pig.jpg"),
    64: pygame.image.load("/Users/chloe/Desktop/pig_2048/images/mlp_pig.webp"),
    128: pygame.image.load("/Users/chloe/Desktop/pig_2048/images/evie_pig.webp"),
    256: pygame.image.load("/Users/chloe/Desktop/pig_2048/images/boba_pig.jpeg"),
    512: pygame.image.load("/Users/chloe/Desktop/pig_2048/images/banana_pig.jpeg"),
    1024: pygame.image.load("/Users/chloe/Desktop/pig_2048/images/spoink_pig.jpeg"),
    2048: pygame.image.load("/Users/chloe/Desktop/pig_2048/images/lil miss piggy.jpeg")
}

for key in tile_images:
    tile_images[key] = pygame.transform.scale(tile_images[key], (TILE_SIZE, TILE_SIZE))

grid = [[0] * SIZE for _ in range(SIZE)]

def spawn_tile():
    empty = [(r,c) for r in range(SIZE) for c in range(SIZE) if grid[r][c] == 0]
    if empty:
        r, c = random.choice(empty)
        grid[r][c] = random.choice([2,2,2,4])

spawn_tile()
spawn_tile()

def compress(row):
    # Move non-zero numbers left
    new = [i for i in row if i != 0]
    new += [0] * (SIZE - len(new))
    return new

def merge(row):
    # Merge equal neighbors
    for i in range(SIZE-1):
        if row[i] == row[i+1] and row[i] != 0:
            row[i] *= 2
            row[i+1] = 0
        if row[i] == 2048:
            pygame.display.set_caption("you won!")
    return row

def move_left():
    global grid
    new_grid = []
    for row in grid:
        c = compress(row)
        m = merge(c)
        new_grid.append(compress(m))
    grid = new_grid

def move_right():
    global grid
    grid = [list(reversed(r)) for r in grid]
    move_left()
    grid = [list(reversed(r)) for r in grid]

def move_up():
    global grid
    grid = list(map(list, zip(*grid)))
    move_left()
    grid = list(map(list, zip(*grid)))

def move_down():
    global grid
    grid = list(map(list, zip(*grid)))
    move_right()
    grid = list(map(list, zip(*grid)))

def draw():
    screen.fill((30,30,30))
    for r in range(SIZE):
        for c in range(SIZE):
            img = tile_images.get(grid[r][c], tile_images[0])
            screen.blit(img, (c*TILE_SIZE, r*TILE_SIZE))
    pygame.display.flip()

running = True
while running:
    draw()
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
        if event.type == pygame.KEYDOWN:
            moved = False

            if event.key == pygame.K_LEFT:
                move_left()
                moved = True
            if event.key == pygame.K_RIGHT:
                move_right()
                moved = True
            if event.key == pygame.K_UP:
                move_up()
                moved = True
            if event.key == pygame.K_DOWN:
                move_down()
                moved = True
            
            if moved:
                spawn_tile()

pygame.quit()

