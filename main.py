import asyncio
import os
import random
import sys
import pygame

IS_WEB = sys.platform == "emscripten"


def resource_path(relative_path):
    """Resolve asset paths for normal Python, Pygbag, and PyInstaller --onefile."""
    base_path = getattr(sys, "_MEIPASS", None)
    if base_path is not None:
        return os.path.join(base_path, relative_path)
    return relative_path


pygame.init()
try:
    pygame.mixer.init()
except Exception:
    pass

pygame.display.set_caption("GO UP")

WIDTH, HEIGHT = 1650, 950
fps = 60
player_vel = 6

# In-memory game state (no disk file I/O for web/exe compatibility)
e = 0
y1_score = 854
c = 0  # 0 = audio on, 1 = muted
selected_character = "NinjaFrog"
selected_bg = "Brown"

clock = pygame.time.Clock()

if IS_WEB:
    window = pygame.display.set_mode((WIDTH, HEIGHT))
else:
    window = pygame.display.set_mode((WIDTH, HEIGHT), pygame.SCALED)

font1 = pygame.font.Font(None, 200)
font2 = pygame.font.Font(None, 50)
font3 = pygame.font.Font(None, 85)

text_col1 = (80, 100, 170)
text_col2 = (0, 0, 0)
text_col3 = (255, 20, 20)
text_col4 = (190, 0, 0)
text_col5 = (0, 50, 50)

a_yaxis = []
c_xaxis = []
side1_l = []
y_axis = 854
side1_y = 854

for _ in range(150):
    y_axis -= 192
    a_yaxis.append(y_axis)

for _ in range(400):
    side1_y -= 96
    side1_l.append(side1_y)

for _ in range(150):
    b = [
        random.randint(40, 120),
        random.randint(230, 420),
        random.randint(570, 780),
        random.randint(910, 1070),
        random.randint(1220, 1500),
        random.randint(40, 300),
        random.randint(396, 685),
        random.randint(781, 925),
        random.randint(1121, 1532),
        random.randint(40, 500),
        random.randint(596, 960),
        random.randint(1050, 1500),
    ]
    c_xaxis.append(b)


def load_image(rel_path, size=None):
    img = pygame.image.load(resource_path(rel_path)).convert_alpha()
    if size is not None:
        img = pygame.transform.scale(img, (int(size[0]), int(size[1])))
    return img


def load_sound(rel_path):
    try:
        return pygame.mixer.Sound(resource_path(rel_path))
    except Exception:
        return None


def play_sound(snd):
    if c == 0 and snd is not None:
        try:
            snd.play()
        except Exception:
            pass


jump_sound = load_sound("assets/sound/Jump_s.wav")
over_sound = load_sound("assets/sound/over.wav")
win_sound = load_sound("assets/sound/Win_1.wav")


class Button:
    def __init__(self, x, y, image, scale):
        width = image.get_width()
        height = image.get_height()
        self.image = pygame.transform.scale(
            image, (int((width * scale) * 3 / 2), int((height * scale) * 3 / 2))
        )
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
        self.clicked = False

    def draw(self, surface, click_pos=None):
        surface.blit(self.image, (self.rect.x, self.rect.y))
        return click_pos is not None and self.rect.collidepoint(click_pos)


def draw_b(text, font, text_col, x, y):
    img = font.render(text, True, text_col)
    window.blit(img, (x, y))


# Preload UI & screen images once
logo_img = load_image("assets/images/logo.png", (1650, 950))
wallp_img = load_image("assets/images/Wallp.png", (500, 500))
win_img = load_image("assets/images/winning.png", (512 / 3, 512 / 3))

start_img = load_image("assets/images/start_btn.png", (418.5 / 2, 189 / 2))
options_img = load_image("assets/images/button_options.png")
exit_img = load_image("assets/images/exit_btn.png", (360 / 2, 189 / 2))
back_img = load_image("assets/images/button_back.png")

Blue_img = load_image("assets/images/Blue_k.png", (1612 / 8, 676 / 10))
Yellow_img = load_image("assets/images/Yellow_k.png", (1610 / 8, 677 / 10))
Green_img = load_image("assets/images/Green_k.png", (1611 / 8, 676 / 10))
Pink_img = load_image("assets/images/Pink_k.png", (1609 / 8, 676 / 10))

Back_img = load_image("assets/images/Back_b.png", (435 / 2, 131 / 2))
Audio_img = load_image("assets/images/Audio_b.png", (546 / 2, 133 / 2))
Character_img = load_image("assets/images/Character_b.png", (676 / 2, 133 / 2))
Background_img = load_image("assets/images/Background_b.png", (698 / 2, 131 / 2))

VIRTUAL_img = load_image("assets/images/Virtual_m.png", (594 / 2, 130 / 2))
FROG_img = load_image("assets/images/Frog_m.png", (600 / 2, 133 / 2))
MASK_img = load_image("assets/images/Mask_m.png", (601 / 2, 135 / 2))
PINK_img = load_image("assets/images/Pink_m.png", (598 / 2, 135 / 2))

info_img = load_image("assets/images/button_info.png", (512 / 8, 512 / 8))
Off_img = load_image("assets/images/Off_b1.png", (512 / 5, 512 / 5))
On_img = load_image("assets/images/On_b1.png", (512 / 5, 512 / 5))
Start_img = load_image("assets/images/Start_b.png", (512 // 8, 512 // 8))

# Button instances
start_button = Button(1200, 300, start_img, 1)
options_button = Button(1200, 500, options_img, 1)
exit_button = Button(1200, 700, exit_img, 1)
back_button = Button(1000, 700, back_img, 1)
Blue_button = Button(1100, 200, Blue_img, 1)
Yellow_button = Button(1100, 300, Yellow_img, 1)
Green_button = Button(1100, 400, Green_img, 1)
Pink_button = Button(1100, 500, Pink_img, 1)
Off_button = Button(1100, 400, Off_img, 1)
On_button = Button(1100, 400, On_img, 1)
Back_button = Button(1000, 700, Back_img, 1)
Audio_button = Button(1000, 250, Audio_img, 1)
Character_button = Button(1000, 400, Character_img, 1)
Background_button = Button(1000, 550, Background_img, 1)
VIRTUAL_button = Button(1000, 200, VIRTUAL_img, 1)
FROG_button = Button(1000, 300, FROG_img, 1)
MASK_button = Button(1000, 400, MASK_img, 1)
PINK_button = Button(1000, 500, PINK_img, 1)
Info_button = Button(1530, 0, info_img, 1)


def flip(sprites):
    return [pygame.transform.flip(sprite, True, False) for sprite in sprites]


def load_sprite_sheets(dir1, dir2, width, height, direction=False):
    path = f"assets/{dir1}/{dir2}"
    if dir1 == "MainCharacters":
        images = [
            "idle.png",
            "run.png",
            "jump.png",
            "double_jump.png",
            "hit.png",
            "fall.png",
            "wall_jump.png",
        ]
    else:
        images = ["on.png", "off.png", "hit_fire.png"]

    all_sprites = {}
    for image in images:
        sprite_sheet = pygame.image.load(
            resource_path(f"{path}/{image}")
        ).convert_alpha()
        sprites = []
        for i in range(sprite_sheet.get_width() // width):
            surface = pygame.Surface((width, height), pygame.SRCALPHA, 32)
            rect = pygame.Rect(i * width, 0, width, height)
            surface.blit(sprite_sheet, (0, 0), rect)
            sprites.append(pygame.transform.scale2x(surface))

        key = image.replace(".png", "")
        if direction:
            all_sprites[key + "_right"] = sprites
            all_sprites[key + "_left"] = flip(sprites)
        else:
            all_sprites[key] = sprites
    return all_sprites


class Player(pygame.sprite.Sprite):
    color = (255, 0, 0)
    GRAVITY = 1
    ANIMATON_DELAY = 2
    SPRITES = load_sprite_sheets("MainCharacters", f"{selected_character}.chr", 32, 32, True)

    def __init__(self, x, y, width, height):
        super().__init__()
        self.rect = pygame.Rect(x, y, width, height)
        self.x_vel = 0
        self.y_vel = 0
        self.mask = None
        self.direction = "left"
        self.animation_count = 0
        self.fall_count = 0
        self.jump_count = 0
        self.hit = False
        self.hit_count = 0
        self.sprite = self.SPRITES["idle_left"][0]
        self.update()

    def jump(self):
        self.y_vel = -self.GRAVITY * 8
        self.animation_count = 0
        self.jump_count += 1
        if self.jump_count == 1:
            self.fall_count = 0

    def move(self, dx, dy):
        global y1_score
        self.rect.x += dx
        self.rect.y += dy
        y1_score = self.rect.y

    def make_hit(self):
        self.hit = True
        self.hit_count = 0

    def move_left(self, vel):
        if self.rect.x > -190:
            self.x_vel = -vel
            if self.direction != "left":
                self.direction = "left"
                self.animation_count = 0

    def move_right(self, vel):
        if self.rect.x < 1600:
            self.x_vel = vel
            if self.direction != "right":
                self.direction = "right"
                self.animation_count = 0

    def loop(self, fps_val):
        self.y_vel += min(1, (self.fall_count / fps_val) * self.GRAVITY)
        self.move(self.x_vel, self.y_vel)

        if self.hit:
            self.hit_count += 1
        if self.hit_count > fps_val * 2:
            self.hit = False
            self.hit_count = 0

        self.fall_count += 1
        self.update_sprite()

    def landed(self):
        self.fall_count = 0
        self.y_vel = 0
        self.jump_count = 0

    def hit_head(self):
        self.y_vel *= -1

    def update_sprite(self):
        sprite_sheet = "idle"
        if self.hit:
            sprite_sheet = "hit"

        if self.y_vel < 0:
            if self.jump_count == 1:
                sprite_sheet = "jump"
            elif self.jump_count == 2:
                sprite_sheet = "double_jump"
                self.animation_count += 2
        elif self.y_vel > self.GRAVITY * 2:
            sprite_sheet = "fall"

        if self.x_vel != 0 and 0 <= self.y_vel < (self.GRAVITY * 2):
            sprite_sheet = "run"

        sprite_sheet_name = sprite_sheet + "_" + self.direction
        sprites = self.SPRITES[sprite_sheet_name]
        sprite_index = (self.animation_count // self.ANIMATON_DELAY) % len(sprites)
        self.sprite = sprites[sprite_index]
        self.animation_count += 1
        self.update()

    def update(self):
        self.rect = self.sprite.get_rect(topleft=(self.rect.x, self.rect.y))
        self.mask = pygame.mask.from_surface(self.sprite)

    def draw(self, win, offset_x, offset_y):
        win.blit(self.sprite, (self.rect.x - offset_x, self.rect.y - offset_y))


class Object(pygame.sprite.Sprite):
    def __init__(self, x, y, width, height, name=None):
        super().__init__()
        self.rect = pygame.Rect(x, y, width, height)
        self.image = pygame.Surface((width, height), pygame.SRCALPHA)
        self.width = width
        self.height = height
        self.name = name

    def draw(self, win, offset_x, offset_y):
        win.blit(self.image, (self.rect.x - offset_x, self.rect.y - offset_y))


def get_block(sizex, sizey, x1, y1):
    image = pygame.image.load(resource_path("assets/Terrain/Terrain.png")).convert_alpha()
    surface = pygame.Surface((sizex, sizey), pygame.SRCALPHA, 32)
    rect = pygame.Rect(x1, y1, sizex, sizey)
    surface.blit(image, (0, 0), rect)
    return pygame.transform.scale2x(surface)


class Block(Object):
    def __init__(self, x, y, sizex, sizey, x1, y1):
        super().__init__(x, y, sizex, sizey)
        block = get_block(sizex, sizey, x1, y1)
        self.image.blit(block, (0, 0))
        self.mask = pygame.mask.from_surface(self.image)


class Fire(Object):
    Animation_Delay = 3
    FIRE_SPRITES = None

    def __init__(self, x, y, width, height):
        super().__init__(x, y, width, height, "fire")
        if Fire.FIRE_SPRITES is None:
            Fire.FIRE_SPRITES = load_sprite_sheets("Traps", "Fire", width, height)
        self.fire = Fire.FIRE_SPRITES
        self.image = self.fire["off"][0]
        self.mask = pygame.mask.from_surface(self.image)
        self.animation_count = 0
        self.animation_name = "off"

    def on(self):
        self.animation_name = "on"

    def off(self):
        self.animation_name = "off"

    def loop(self):
        sprites = self.fire[self.animation_name]
        sprite_index = (self.animation_count // self.Animation_Delay) % len(sprites)
        self.image = sprites[sprite_index]
        self.animation_count += 1

        self.rect = self.image.get_rect(topleft=(self.rect.x, self.rect.y))
        self.mask = pygame.mask.from_surface(self.image)

        if self.animation_count // self.Animation_Delay > len(sprites):
            self.animation_count = 0


def get_background(name):
    image = pygame.image.load(resource_path(f"assets/Background/{name}")).convert()
    _, _, width, height = image.get_rect()
    tiles = []
    for i in range(WIDTH // width + 1):
        for j in range(HEIGHT // height + 1):
            tiles.append([i * width, j * height])
    return tiles, image


def get_item(size):
    surface = pygame.Surface((size, size), pygame.SRCALPHA)
    rect = pygame.Rect(0, 0, size, size)
    surface.blit(Start_img, (0, 0), rect)
    return pygame.transform.scale2x(surface)


class Item(pygame.sprite.Sprite):
    def __init__(self, x, y, width, height, name=None):
        super().__init__()
        self.rect = pygame.Rect(x, y, width, height)
        self.image = pygame.Surface((width, height), pygame.SRCALPHA)
        item1 = get_item(128)
        self.image.blit(item1, (0, 0))
        self.width = width
        self.height = height
        self.name = name

    def draw(self, win, offset_x, offset_y):
        win.blit(self.image, (self.rect.x - offset_x, self.rect.y - offset_y))


def draw(win, background, bg_image, player, objects, offset_x, offset_y, item_x1):
    for tile in background:
        win.blit(bg_image, tile)

    for obj in objects:
        screen_y = obj.rect.y - offset_y
        if -150 <= screen_y <= HEIGHT + 150:
            obj.draw(win, offset_x, offset_y)

    item_x1.draw(win, offset_x, offset_y)
    player.draw(win, offset_x, offset_y)


def handle_vertical_collision(player, objects, dy):
    collided_objects = []
    for obj in objects:
        if player.rect.colliderect(obj.rect) and pygame.sprite.collide_mask(player, obj):
            if dy > 0:
                player.rect.bottom = obj.rect.top
                player.landed()
            elif dy < 0:
                player.rect.top = obj.rect.bottom
                player.hit_head()
            collided_objects.append(obj)
    return collided_objects


def collide(player, objects, dx):
    player.move(dx, 0)
    player.update()
    collided_object = None
    for obj in objects:
        if player.rect.colliderect(obj.rect) and pygame.sprite.collide_mask(player, obj):
            collided_object = obj
            break
    player.move(-dx, 0)
    player.update()
    return collided_object


def handle_move(player, objects):
    keys = pygame.key.get_pressed()
    player.x_vel = 0
    collide_left = collide(player, objects, -player_vel * 3)
    collide_right = collide(player, objects, player_vel * 3)

    if (keys[pygame.K_LEFT] or keys[pygame.K_a]) and not collide_left:
        player.move_left(player_vel)
    if (keys[pygame.K_RIGHT] or keys[pygame.K_d]) and not collide_right:
        player.move_right(player_vel)

    vertical_collide = handle_vertical_collision(player, objects, player.y_vel)

    to_check = [collide_left, collide_right, *vertical_collide]
    for obj in to_check:
        if obj and obj.name == "fire":
            play_sound(over_sound)
            player.make_hit()
            return True
    return False


async def screen_splash():
    global e, y1_score
    y1_score = 854
    window.blit(logo_img, (0, 0))
    pygame.display.update()
    if e == 0:
        await asyncio.sleep(2)
        e = 1
    return "menu"


async def screen_menu():
    while True:
        window.fill((230, 250, 200))
        click_pos = None
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit"
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                return "quit"
            if event.type == pygame.MOUSEBUTTONUP and event.button == 1:
                click_pos = event.pos

        if start_button.draw(window, click_pos):
            await asyncio.sleep(0.2)
            return "interval"
        if options_button.draw(window, click_pos):
            return "options"
        if exit_button.draw(window, click_pos):
            return "quit"
        if Info_button.draw(window, click_pos):
            return "info"

        window.blit(wallp_img, (150, 350))
        draw_b("KESHAV", font2, text_col1, 5, 915)
        draw_b("GO UP", font1, text_col1, 150, 150)

        pygame.display.update()
        clock.tick(30)
        await asyncio.sleep(0)


async def screen_options():
    while True:
        window.fill((230, 250, 200))
        click_pos = None
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit"
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return "menu"
                if event.key == pygame.K_b:
                    return "background"
                if event.key == pygame.K_a:
                    return "audio"
                if event.key == pygame.K_c:
                    return "character"
            if event.type == pygame.MOUSEBUTTONUP and event.button == 1:
                click_pos = event.pos

        draw_b("Press A for Audio settings", font2, text_col1, 200, 400)
        draw_b("Press C for Character settings", font2, text_col1, 200, 500)
        draw_b("Press B for Background settings", font2, text_col1, 200, 600)
        draw_b("Press Esc to go Back", font2, text_col1, 200, 700)

        if Audio_button.draw(window, click_pos):
            return "audio"
        if Character_button.draw(window, click_pos):
            return "character"
        if Background_button.draw(window, click_pos):
            return "background"
        if Back_button.draw(window, click_pos):
            return "menu"

        draw_b("GO UP", font1, text_col1, 150, 150)
        pygame.display.update()
        clock.tick(30)
        await asyncio.sleep(0)


async def screen_audio():
    global c
    while True:
        window.fill((230, 250, 200))
        click_pos = None
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit"
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return "options"
                if event.key == pygame.K_m:
                    c = 1
                if event.key == pygame.K_u:
                    c = 0
            if event.type == pygame.MOUSEBUTTONUP and event.button == 1:
                click_pos = event.pos

        if c == 0:
            if On_button.draw(window, click_pos):
                c = 1
        else:
            if Off_button.draw(window, click_pos):
                c = 0

        if back_button.draw(window, click_pos):
            return "options"

        draw_b("Audio Settings", font3, text_col1, 1000, 300)
        draw_b("Press M for mute", font2, text_col1, 200, 400)
        draw_b("Press U for Unmute", font2, text_col1, 200, 500)
        draw_b("GO UP", font1, text_col1, 150, 150)
        pygame.display.update()
        clock.tick(60)
        await asyncio.sleep(0)


async def screen_background():
    global selected_bg
    while True:
        window.fill((230, 250, 200))
        click_pos = None
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit"
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                return "options"
            if event.type == pygame.MOUSEBUTTONUP and event.button == 1:
                click_pos = event.pos

        if back_button.draw(window, click_pos):
            return "options"
        if Blue_button.draw(window, click_pos):
            selected_bg = "Blue"
            return "options"
        if Yellow_button.draw(window, click_pos):
            selected_bg = "Brown"
            return "options"
        if Green_button.draw(window, click_pos):
            selected_bg = "Green"
            return "options"
        if Pink_button.draw(window, click_pos):
            selected_bg = "Pink"
            return "options"

        draw_b("GO UP", font1, text_col1, 150, 150)
        pygame.display.update()
        clock.tick(30)
        await asyncio.sleep(0)


async def screen_character():
    global selected_character
    while True:
        window.fill((230, 250, 200))
        click_pos = None
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit"
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                return "options"
            if event.type == pygame.MOUSEBUTTONUP and event.button == 1:
                click_pos = event.pos

        if back_button.draw(window, click_pos):
            return "options"

        chosen = None
        if VIRTUAL_button.draw(window, click_pos):
            chosen = "VirtualGuy"
        elif FROG_button.draw(window, click_pos):
            chosen = "NinjaFrog"
        elif MASK_button.draw(window, click_pos):
            chosen = "MaskDude"
        elif PINK_button.draw(window, click_pos):
            chosen = "PinkMan"

        if chosen is not None:
            selected_character = chosen
            Player.SPRITES = load_sprite_sheets(
                "MainCharacters", f"{selected_character}.chr", 32, 32, True
            )
            return "options"

        draw_b(f"Selected: {selected_character}", font2, text_col1, 200, 400)
        draw_b("GO UP", font1, text_col1, 150, 150)
        pygame.display.update()
        clock.tick(30)
        await asyncio.sleep(0)


async def screen_info():
    while True:
        window.fill((150, 180, 255))
        click_pos = None
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit"
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                return "menu"
            if event.type == pygame.MOUSEBUTTONUP and event.button == 1:
                click_pos = event.pos

        if back_button.draw(window, click_pos):
            return "menu"

        draw_b(
            "~~HOLD LEFT RIGHT ARROW TO MOVE THE CHARACTER IN LEFT RIGHT DIRECTION",
            font2,
            text_col2,
            100,
            200,
        )
        draw_b(
            "~~TAP 1 TIME SPACE FOR SINGLE JUMP AND 2 TIME SPACE FOR DOUBLE JUMP",
            font2,
            text_col2,
            100,
            270,
        )
        draw_b(
            "~~ONCE YOU TOUCH THE BOTTOM OF SCREEN, YOU DIE",
            font2,
            text_col2,
            100,
            340,
        )
        draw_b(
            "~~THE SPEED OF BLOCK INCREASES AS YOU GO UP IN THE GAME",
            font2,
            text_col2,
            100,
            410,
        )
        draw_b("~~REACH THE HIGHEST POINT TO WIN THE GAME", font2, text_col2, 100, 480)
        draw_b("KESHAV", font3, text_col5, 10, 880)
        pygame.display.update()
        clock.tick(30)
        await asyncio.sleep(0)


async def screen_interval():
    window.fill((255, 200, 150))
    draw_b("REACH THE HIGHEST POINT TO WIN THE GAME", font3, text_col2, 120, 400)
    pygame.display.update()
    await asyncio.sleep(0.5)
    return "game"


async def screen_gameover():
    y12_score = abs((y1_score // 100) - 8)
    y13_score = str(int(y12_score))
    while True:
        window.fill((220, 230, 255))
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit"
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    return "menu"
                if event.key == pygame.K_ESCAPE:
                    return "menu"

        draw_b("GAME OVER", font1, text_col3, 400, 200)
        draw_b("SCORE :", font1, text_col3, 400, 500)
        draw_b(y13_score, font1, text_col3, 1010, 500)
        draw_b("Press Enter to Continue", font3, text_col2, 440, 820)
        pygame.display.update()
        clock.tick(30)
        await asyncio.sleep(0)


async def screen_win():
    while True:
        window.fill((255, 200, 150))
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit"
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE or event.key == pygame.K_RETURN:
                    return "menu"

        window.blit(win_img, (720, 150))
        draw_b("Congratulations", font1, text_col2, 290, 400)
        draw_b("You Reached the Highest Point in Game", font3, text_col2, 300, 600)
        draw_b("Press Enter to Continue", font2, text_col4, 650, 750)
        pygame.display.update()
        clock.tick(30)
        await asyncio.sleep(0)


async def screen_game():
    global y1_score
    y1_score = 854
    y_out = 900
    speed_inc = 1.000

    background, bg_image = get_background(f"{selected_bg}.png")
    block_size = 96
    player = Player(300, 850, 50, 50)

    fireyp6 = [Fire((c_xaxis[i * 3][6]) + 28, (a_yaxis[i * 3]) - 62, 16, 32) for i in range(8, 19, 2)]
    fireyp7 = [Fire((c_xaxis[i * 2][7]) + 28, (a_yaxis[i * 2]) - 62, 16, 32) for i in range(10, 30, 2)]
    fireyp77 = [Fire((c_xaxis[i * 3][7]) + 28, (a_yaxis[i * 3]) - 62, 16, 32) for i in range(7, 20, 2)]
    fireyp66 = [Fire((c_xaxis[i * 3][6]) + 28, (a_yaxis[i * 3]) - 62, 16, 32) for i in range(8, 20, 3)]
    fireyp8 = [Fire((c_xaxis[i * 3][8]) + 28, (a_yaxis[i * 3]) - 62, 16, 32) for i in range(7, 15, 3)]
    fireg1 = [Fire((c_xaxis[i * 2][1]) + 28, (a_yaxis[i * 2]) - 62, 16, 32) for i in range(1, 10, 2)]
    fireg2 = [Fire((c_xaxis[i * 2][2]) + 28, (a_yaxis[i * 2]) - 62, 16, 32) for i in range(2, 10, 2)]
    fireg3 = [Fire((c_xaxis[i * 3][3]) + 28, (a_yaxis[i * 3]) - 62, 16, 32) for i in range(1, 6, 2)]
    fireg4 = [Fire((c_xaxis[i * 2][0]) + 28, (a_yaxis[i * 2]) - 62, 16, 32) for i in range(2, 10, 3)]
    fireg5 = [Fire((c_xaxis[i * 2][4]) + 28, (a_yaxis[i * 2]) - 62, 16, 32) for i in range(1, 10, 3)]

    fire_all = [
        *fireyp6, *fireyp7, *fireyp77, *fireg1, *fireg2,
        *fireg3, *fireyp66, *fireyp8, *fireg4, *fireg5,
    ]
    for obj in fire_all:
        obj.on()

    floor = [
        Block(i * block_size, HEIGHT - block_size, block_size, 96, 0, 0)
        for i in range(-WIDTH // block_size, (WIDTH * 2) // block_size)
    ]
    Side1 = [Block(0, side1_l[i], 32, 96, 240, 64) for i in range(400)]
    Side2 = [Block(1618, side1_l[i], 32, 96, 240, 64) for i in range(400)]

    blocks_gx1 = [Block(c_xaxis[i][0], a_yaxis[i], block_size, 96, 96, 0) for i in range(0, 20)]
    blocks_yx1 = [Block(c_xaxis[i][5], a_yaxis[i], block_size, 96, 96, 64) for i in range(20, 40)]
    blocks_px1 = [Block(c_xaxis[i][5], a_yaxis[i], block_size, 96, 96, 128) for i in range(40, 60)]
    blocks_sx1 = [Block(c_xaxis[i][9], a_yaxis[i], block_size, 96, 0, 128) for i in range(60, 80)]
    blocks_bx1 = [Block(c_xaxis[i][9], a_yaxis[i], 64, 64, 320, 64) for i in range(80, 105)]
    blocks_spx1 = [Block(c_xaxis[i][5], a_yaxis[i], 96, 32, 192, 64) for i in range(105, 120)]
    blocks_spx11 = [Block(c_xaxis[i][9], a_yaxis[i], 96, 32, 192, 64) for i in range(120, 130)]
    blocks_slimx1 = [Block(c_xaxis[i][5], a_yaxis[i], 100, 16, 270, 0) for i in range(130, 150)]

    blocks_gx2 = [Block(c_xaxis[i][1], a_yaxis[i], block_size, 96, 96, 0) for i in range(0, 20)]
    blocks_yx2 = [Block(c_xaxis[i][6], a_yaxis[i], block_size, 96, 96, 64) for i in range(20, 40)]
    blocks_px2 = [Block(c_xaxis[i][6], a_yaxis[i], block_size, 96, 96, 128) for i in range(40, 60)]
    blocks_sx2 = [Block(c_xaxis[i][10], a_yaxis[i], block_size, 96, 0, 128) for i in range(60, 80)]
    blocks_bx2 = [Block(c_xaxis[i][10], a_yaxis[i], 64, 64, 320, 64) for i in range(80, 105)]
    blocks_spx2 = [Block(c_xaxis[i][6], a_yaxis[i], 96, 32, 192, 64) for i in range(105, 120)]
    blocks_spx22 = [Block(c_xaxis[i][10], a_yaxis[i], 96, 32, 192, 64) for i in range(120, 130)]
    blocks_slimx2 = [Block(c_xaxis[i][6], a_yaxis[i], 100, 16, 270, 0) for i in range(130, 150)]

    blocks_gx3 = [Block(c_xaxis[i][2], a_yaxis[i], block_size, 96, 96, 0) for i in range(0, 20)]
    blocks_yx3 = [Block(c_xaxis[i][7], a_yaxis[i], block_size, 96, 96, 64) for i in range(20, 40)]
    blocks_px3 = [Block(c_xaxis[i][7], a_yaxis[i], block_size, 96, 96, 128) for i in range(40, 60)]
    blocks_sx3 = [Block(c_xaxis[i][11], a_yaxis[i], block_size, 96, 0, 128) for i in range(60, 80)]
    blocks_bx3 = [Block(c_xaxis[i][11], a_yaxis[i], 64, 64, 320, 64) for i in range(80, 105)]
    blocks_spx3 = [Block(c_xaxis[i][7], a_yaxis[i], 96, 32, 192, 64) for i in range(105, 120)]
    blocks_spx33 = [Block(c_xaxis[i][11], a_yaxis[i], 96, 32, 192, 64) for i in range(120, 130)]
    blocks_slimx3 = [Block(c_xaxis[i][7], a_yaxis[i], 100, 16, 270, 0) for i in range(130, 150)]

    blocks_gx4 = [Block(c_xaxis[i][3], a_yaxis[i], block_size, 96, 96, 0) for i in range(0, 20)]
    blocks_yx4 = [Block(c_xaxis[i][8], a_yaxis[i], block_size, 96, 96, 64) for i in range(20, 40)]
    blocks_px4 = [Block(c_xaxis[i][8], a_yaxis[i], block_size, 96, 96, 128) for i in range(40, 60)]
    blocks_spx4 = [Block(c_xaxis[i][8], a_yaxis[i], 96, 32, 192, 64) for i in range(105, 120)]
    blocks_slimx4 = [Block(c_xaxis[i][8], a_yaxis[i], 100, 16, 270, 0) for i in range(130, 150)]

    blocks_gx5 = [Block(c_xaxis[i][4], a_yaxis[i], block_size, 96, 96, 0) for i in range(0, 20)]

    item_x1 = Item(100, 758, 128, 97)

    objects = [
        *floor, *blocks_gx1, *blocks_yx1, *blocks_px1, *blocks_sx1,
        *blocks_gx2, *blocks_yx2, *blocks_px2, *blocks_sx2,
        *blocks_gx3, *blocks_yx3, *blocks_px3, *blocks_sx3,
        *blocks_gx4, *blocks_yx4, *blocks_px4, *blocks_gx5,
        *Side1, *Side2,
        *blocks_spx1, *blocks_spx2, *blocks_spx3, *blocks_spx4,
        *blocks_bx1, *blocks_bx2, *blocks_bx3,
        *blocks_slimx1, *blocks_slimx2, *blocks_slimx3, *blocks_slimx4,
        *blocks_spx11, *blocks_spx22, *blocks_spx33,
        *fire_all,
    ]

    offset_x = 0
    offset_y = 0

    while True:
        clock.tick(fps)
        if player.rect.y < 500:
            y_out -= 2 * speed_inc

        if y_out < player.rect.y:
            play_sound(over_sound)
            return "gameover"

        if player.rect.y < -28020:
            play_sound(win_sound)
            return "win"

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit"
            if event.type == pygame.KEYDOWN:
                if (event.key == pygame.K_SPACE or event.key == pygame.K_w) and player.jump_count < 2:
                    player.jump()
                    if player.jump_count == 1:
                        play_sound(jump_sound)
                    if player.jump_count == 2:
                        speed_inc += 0.005
                if event.key == pygame.K_ESCAPE:
                    return "menu"

        player.loop(fps)
        for obj in fire_all:
            obj.loop()

        hit_fire = handle_move(player, objects)
        draw(window, background, bg_image, player, objects, offset_x, offset_y, item_x1)

        if player.rect.y < 500:
            offset_y -= 2 * speed_inc

        pygame.display.update()

        if hit_fire:
            await asyncio.sleep(0.2)
            return "gameover"

        await asyncio.sleep(0)


async def main():
    state = "splash"
    handlers = {
        "splash": screen_splash,
        "menu": screen_menu,
        "options": screen_options,
        "audio": screen_audio,
        "background": screen_background,
        "character": screen_character,
        "info": screen_info,
        "interval": screen_interval,
        "game": screen_game,
        "gameover": screen_gameover,
        "win": screen_win,
    }
    while state != "quit":
        handler = handlers.get(state)
        if handler is None:
            break
        state = await handler()

    if not IS_WEB:
        pygame.quit()
        sys.exit()


if __name__ == "__main__":
    asyncio.run(main())
