# Library Initializing Pygame, Variables and handles Rendering
 
import pygame, random
from sys import exit
from pathlib import Path

game_folder = Path(__file__).resolve().parent

# Initializes subparts of pygame to start game, load music and sound effects
pygame.init()  
pygame.display.set_caption("Runner")
pygame.display.set_icon(pygame.image.load(game_folder/"graphics/Player/icon.png"))
pygame.mixer.music.load(game_folder/"audio/music.wav")
pygame.mixer.music.set_volume(0.05)

jump_sound = pygame.mixer.Sound(game_folder/"audio/jump.mp3")
jump_sound.set_volume(0.02)
death_sound = pygame.mixer.Sound(game_folder/"audio/death_sound.mp3")
death_sound.set_volume(0.1)

# Display Main Surface - Window
screen = pygame.display.set_mode((800, 400))  

# Game State - Not Scalable !
menu_active = True
game_active = False

# Helps with time and controlling frame rate
fps_clock = pygame.time.Clock()          
end_time = 0    
game_over_colour_timer = 0

# Game Variables
player_gravity = -300   # Player falls from Sky
player_jumping = 1      # Player Starts Jumping
holds_jump = 0          # Player Jumps Dynamically
jump_timer = 0          # Player on Air Time
double_jump = 0         # Player Second Jump Available
walk_index = 0          # Player Walking Animation Index
score_point = 0         # Score Number

# Enemy Spawn Timer
enemy_spawn_timer = pygame.USEREVENT + 1
pygame.time.set_timer(enemy_spawn_timer, 1500)

# Shortcut Sets/List/Tuple
jump_buttons = {pygame.K_SPACE, pygame.K_UP}
start_end_game = {pygame.MOUSEBUTTONDOWN, pygame.KEYDOWN}
game_over_colours = ("#d9ff00", "#00c3ff", "#1100ff", "#ff00d4", "#ff0000")
game_over_render_colours = random.sample(game_over_colours, 3)

enemies_type = []   # Enemy Surface
enemies_rect = []   # Enemy Rect
enemies_x = []      # Enemy Position on X-Axis
enemies_speed = []  # Enemy Speed
enemies_timer = []  # Enemy Animation Timer and Time Adder Constant
enemies_walk = []   # Enemy Animation Surface
enemies_passed = [] # If enemy is jumped

#                       Surfaces - Rectangles
# Hi Image
hi_surf = pygame.transform.scale(pygame.image.load(game_folder/"graphics/Text/Hi.png").convert_alpha(), (130, 130))
hi_rect = hi_surf.get_rect(center = (460, 70))

# Ground - Sky Image
sky_surf = pygame.image.load(game_folder/"graphics/sky.png").convert()
ground_surf = pygame.image.load(game_folder/"graphics/ground.png").convert()

# Player Images
player_walk_1_surf = pygame.image.load(game_folder/"graphics/Player/walk_1.png").convert_alpha()
player_walk_2_surf = pygame.image.load(game_folder/"graphics/Player/walk_2.png").convert_alpha()
player_stand_surf  = pygame.image.load(game_folder/"graphics/Player/stand.png").convert_alpha()
player_jump_surf   = pygame.image.load(game_folder/"graphics/Player/jump.png").convert_alpha()

player_surf = player_jump_surf

player_rect = player_surf.get_rect(midbottom = (50, -50))
player_walk = [player_walk_1_surf, player_walk_2_surf]        # Iterate Between Two Player Surfaces

player_x = float(player_rect.left)
player_y = float(player_rect.bottom)

# Snail - Fly Images
snail_walk_1_surf = pygame.image.load(game_folder/"graphics/Snail/snail_1.png").convert_alpha()
snail_walk_2_surf = pygame.image.load(game_folder/"graphics/Snail/snail_2.png").convert_alpha()
fly_walk_1_surf = pygame.image.load(game_folder/"graphics/Fly/fly_1.png").convert_alpha()
fly_walk_2_surf = pygame.image.load(game_folder/"graphics/Fly/fly_2.png").convert_alpha()

snail_surf = snail_walk_1_surf
fly_surf = fly_walk_1_surf

# Player Menu Image
player_menu = pygame.transform.scale2x(player_stand_surf)
player_menu_rect = player_menu.get_rect(center = (400, 200)) 

# Player Game Over Image
player_dead = pygame.transform.scale(pygame.image.load(game_folder/"graphics/Player/dead.png").convert_alpha(), (100, 125))
player_dead_rect = player_dead.get_rect(center = (400, 400))

#                           Fonts
# Text Font - Rectangle: Surface's Rectangle to get specific angle of surface
text = pygame.font.Font(game_folder/"fonts/Pixeltype.ttf", 50)
text_surf = text.render("Press anything", False, '#FFC6E1')
text_rect = text_surf.get_rect(center = (400, 350))

# Fps Font
fps = pygame.font.Font(game_folder/"fonts/Pixeltype.ttf", 25)
fps_surf = fps.render('0', False, 'Black')

# Score Font
score = pygame.font.Font(game_folder/"fonts/Pixeltype.ttf", 50)
score_surf = score.render('0', False, 'Black')

# Game Over Font
game_over = pygame.font.Font(game_folder/"fonts/Pixeltype.ttf", 100)
game_over_stats = pygame.font.Font(game_folder/"fonts/Pixeltype.ttf", 30)

#                   Dictionaries (Menu - Game)
surf_menu_dict = {player_menu : player_menu_rect, hi_surf : hi_rect, text_surf : text_rect}
surf_game_dict = {sky_surf : (0, 0), ground_surf : (0, 300), score_surf : (400, 50), fps_surf : (783, 0)}
