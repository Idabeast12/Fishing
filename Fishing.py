import pygame as pg, random, sys

pg.init()


ww = 800
wh = 600

window = pg.display.set_mode((ww, wh))
window.fill((40,100,123))

fishbuttonsurf = pg.Surface((300,50))
fishbuttonrect = pg.Rect(250, 400, 150, 50)
fishbuttonsurf.fill((70,200,140))

font = pg.font.Font("arial.ttf", 24)
buttontext = font.render("Fish", True, (0,0,0))
textrect = buttontext.get_rect(center=(fishbuttonsurf.get_width() / 2, fishbuttonsurf.get_height() /2))
progresssurf = pg.Surface((300, 50))
prohressrect = pg.Rect(250, 400, 150, 50)
progresssurf.fill((255,255,255))
progresssurf.set_alpha(40)

fps = pg.time.Clock()

fishcooldown = 300
currentime = 0

## player setup

pSurf = pg.Surface((75, 50))
pRect = pg.Rect(350, 250, 75, 50)
pSurf.fill((161, 90, 0))

sprites = pg.image.load("shipsprites.png").convert_alpha()

FrameW = 100
FrameH = 100
NumFrames = 6

cols = 2
rows = 3

frames = []

for i in range(NumFrames):
    col = i % cols
    row = i // cols
    x = col * FrameW
    y = row * FrameH
    rect = pg.Rect(x, y, FrameW, FrameH)
    frames.append(sprites.subsurface(rect))
    
current = 0
timer = pg.time.Clock()
fps = pg.time.Clock()

## new fish text
outputfont = pg.font.Font("arial.ttf", 18)


### money setup
money = 0 


moneytext = font.render(str(money), True, (0,0,0))
moneyrect = moneytext.get_rect(center=(40, 40))

fished = None

## fish setup
fish = [("Cod", 10), ("mackeral", 5), ("bream", 15), ("giant fuck off tuna", 100)]
caught = []

def fishing(currentime, time, fished):
    qualitynum = random.randint(0,100)
    fishnum = random.randint(0,2)
    if qualitynum < 90:
        # print(fish[fishnum])
        return fish[fishnum]
    else:
        # print(fish[fishnum])
        return fish[3]

    

#'caught output setup

outputsurf = pg.Surface((500, 350))
outputrect = pg.Rect(150, 50, 300, 350)
outputsurf.fill((50,110,160))

lines = []
lineSpace = 30
whereweat = 45

def output(lines):
    fisheed = fishing(currentime, time, fished)
    
    newtext = outputfont.render(f"You caught a: {fisheed[0]}! That is worth: £ {fisheed[1]}", True, (0,0,0))
    ypos = pRect.y - 100
    newtextrect = newtext.get_rect(center=(pRect.topright[0] / 2, ypos ))
    lines.append((newtext, newtextrect))

    return fisheed[1]


## movement, probably shift this up but im lazy
xvel = 0
yvel = 0
resistance = 0.95
speed = 1


## animation timer
animationtime = 0
framecooldown = 83


while True:

    time = pg.time.get_ticks()
    animationnow = pg.time.get_ticks()

    for event in pg.event.get():
        if event.type == pg.QUIT:
            pg.quit()
            sys.exit()

        if event.type == pg.MOUSEBUTTONDOWN:
            if fishbuttonrect.collidepoint(pg.mouse.get_pos()):
                if time - currentime > fishcooldown:    
                    outputsurf.fill((50,110,160))
                    lines.clear()
                    gainedQM = output(lines)
                    money += gainedQM
                    moneytext = font.render(str(money), True, (0,0,0))
                    print("yep")
                    currentime = time

    key = pg.key.get_pressed()

    if key[pg.K_w]:
        yvel -= speed
    if key[pg.K_s]:
        yvel += speed
    if key[pg.K_d]:
        xvel += speed
    if key[pg.K_a]:
        xvel -= speed


    xvel *= resistance

    yvel *= resistance
    
    pRect.x += xvel
    pRect.y += yvel


    


    window.fill((40,100,123))       

    # # fishbuttonsurf.fill((70,200,140))
    fishbuttonsurf.blit(buttontext, textrect)  
    window.blit(outputsurf, outputrect)

    

    window.blit(fishbuttonsurf, fishbuttonrect)

    

    window.blit(moneytext, moneyrect)

    for lineS, lineR in lines:
        outputsurf.blit(lineS, lineR)
    
    # if len(lines) >= 9:
    #     lines.clear()
    #     outputsurf.fill((50,110,160))

    if animationnow - animationtime > framecooldown:
        current = (current + 1) % NumFrames
        animationtime = animationnow  

    window.blit(frames[current], (pRect.x,pRect.y))
    

    if fishbuttonrect.collidepoint(pg.mouse.get_pos()):
      window.blit(progresssurf, prohressrect)

    

    pg.display.update()
    fps.tick(60)    