from init_vars_lib import *

# TO DO: Better Enemy Spawn Logic

# In True Loop => Remove all Elements - Update everything
while True:
    dt = fps_clock.tick(60) / 1000.0

    #                       Process Input - Get every Event
    for event in pygame.event.get():
        
        # Exit Game
        if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
            pygame.quit()               # Opposite to init(), uninitializes everything
            exit()                      # Ends while True loop

        # Menu Screen
        if menu_active:     
            if event.type in start_end_game:  # Start Gameplay
                menu_active = False
                game_active = True
                start_time = pygame.time.get_ticks()
                pygame.mixer.music.play(loops = -1)

        # Gameplay
        elif game_active:

            # Start Jumping when Space/Up_Arrow is pressed
            if event.type == pygame.KEYDOWN and event.key in jump_buttons:
                if player_y == 300:
                    jump_sound.play()
                    player_gravity = -500
                    jump_timer = 0.12
                    player_jumping = 1
                    double_jump = 1
                    holds_jump = 1
                    player_surf = player_jump_surf
                elif double_jump:
                    # print("Double Jump")
                    player_gravity = -620
                    double_jump = 0
                    holds_jump = 0
                    jump_timer = 0
            if event.type == pygame.KEYUP and event.key in jump_buttons: # Dynamically Jump
                holds_jump = 0
                jump_timer = 0

            # Enemy Spawn Timer, when True - new enemy spawn
            if event.type == enemy_spawn_timer:
                spawn_x = float(random.randint(800, 900))
                enemies_x.append(spawn_x)
                if random.randint(0,2):     # Spawn either Snail or Fly
                    enemies_type.append(snail_surf)
                    enemies_rect.append(snail_surf.get_rect(bottomleft = (spawn_x, 300)))   # Enemy Snail Spawn Place
                    enemies_speed.append(random.uniform(150, 240))
                    enemies_timer.append([0, 2.4])
                    enemies_walk.append((snail_walk_1_surf, snail_walk_2_surf))
                    # print("Spawned Snail")
                else:
                    enemies_type.append(fly_surf)
                    enemies_rect.append(fly_surf.get_rect(bottomleft = (spawn_x, 155)))     # Enemy Fly Spawn Place
                    enemies_speed.append(random.uniform(360, 420))
                    enemies_timer.append([0, 6])
                    enemies_walk.append((fly_walk_1_surf, fly_walk_2_surf))
                    # print("Spawned Fly")

                enemies_passed.append(False)    # Enemy Passed by Player

        # Game Over Screen
        else:
            if event.type in start_end_game:    # Restart Gameplay
                player_x, player_y = 50, -30
                player_gravity = -300
                player_jumping = 1
                double_jump = 0
                holds_jump = 0
                jump_timer = 0
                walk_index = 0
                game_over_colour_timer = 0
                score_point = 0
                player_surf = player_jump_surf

                game_active = True 
                pygame.mixer_music.rewind()

                enemies_type.clear()
                enemies_rect.clear()
                enemies_x.clear()
                enemies_speed.clear()
                enemies_timer.clear()
                enemies_walk.clear()
                enemies_passed.clear()

                start_time = pygame.time.get_ticks()

    #                       Update - Game Logic
    if game_active:
        # Player Movement
        if holds_jump and jump_timer > 0:
            hold_dt = min(dt, jump_timer)
            rem_dt = dt - hold_dt

            player_gravity = -500
            player_y += player_gravity * hold_dt
            jump_timer -= hold_dt

            if rem_dt > 0:
                player_gravity += 2880 * rem_dt
                player_y += player_gravity * rem_dt
        else:
            player_gravity += 2880 * dt                   # 0.9 Hard - 0.85 Medium - 0.80 Easy, Fall speed due to gravity 
            player_y += player_gravity * dt

        # Player Position Reset                     
        if player_y >= 300:
            player_y = 300
            player_gravity = 0
            player_jumping = 0
            player_surf = player_stand_surf

        # Player Keyboard Control
        button = pygame.key.get_pressed()

        if button[pygame.K_RIGHT]:
            player_x += 240 * dt

            if not player_jumping:
                walk_index += 4.8 * dt
                if walk_index >= 2:
                    walk_index = 0
                player_surf = player_walk[int(walk_index)]

        if button[pygame.K_LEFT]:
            player_x -= 240 * dt

            if not player_jumping:
                walk_index += 4.8 * dt
                if walk_index >= 2:
                    walk_index = 0
                player_surf = player_walk[int(walk_index)]

        if player_x > 800:
            player_x = 0
            score_point += 20
        elif player_x < 0:
            player_x = 0  

        player_rect.left = round(player_x)
        player_rect.bottom = round(player_y)
        
        # Enemy Movement
        for i in range(len(enemies_rect) - 1, -1, -1):
            enemies_x[i] -= enemies_speed[i] * dt
            enemies_rect[i].left = round(enemies_x[i])

            # Update Score when Player Jumped-Pass an Enemy
            if player_rect.left > enemies_rect[i].right and not enemies_passed[i]:
                score_point += 1
                enemies_passed[i] = True
                # if enemies_passed[i]: print(f"Jumped Enemy {i}")

            # Remove Enemy that exited window
            if enemies_rect[i].right < 0:
                del enemies_type[i]
                del enemies_rect[i]
                del enemies_x[i]
                del enemies_speed[i]
                del enemies_timer[i]
                del enemies_walk[i]
                del enemies_passed[i]

                # print(f"Removed Enemy {i}")
                continue

            # Enemy Collide Detection => Game Over 
            if player_rect.colliderect(enemies_rect[i]):
                death_sound.play()
                game_active = False
                break

            # Enemy Animation
            enemies_timer[i][0] += enemies_timer[i][1] * dt
            if enemies_timer[i][0] >= 2:
                enemies_timer[i][0] = 0
            enemies_type[i] = enemies_walk[i][int(enemies_timer[i][0])]

        end_time = pygame.time.get_ticks() - start_time

    #                       Render - Draw Game on Screen
    # Menu Rendering
    if menu_active:
        screen.fill('#e456a3')  
        for surf, rect in surf_menu_dict.items():        
            screen.blit(surf, rect)

    # Gameplay Rendering
    elif game_active:

        # Display World Surfaces
        for surf, rect in surf_game_dict.items():        
            screen.blit(surf, rect)

        # Display Player Surface
        screen.blit(player_surf, player_rect)

        # Display Enemies Surfaces
        for i in range(len(enemies_rect)):
            screen.blit(enemies_type[i], enemies_rect[i])

        # Display Score/Fps 
        del surf_game_dict[score_surf]
        score_surf = score.render(str(score_point), False, game_over_colours[score_point % 5])
        surf_game_dict[score_surf] = (400, 50)

        del surf_game_dict[fps_surf]
        fps_surf = fps.render(str(fps_clock.get_fps()), False, 'Black')
        surf_game_dict[fps_surf] = (783, 0)

    # Game Over Screen Rendering
    else:
        screen.fill('Black')
        screen.blit(player_dead, player_dead_rect)
        game_over_colour_timer += dt

        if game_over_colour_timer >= 0.08:
            game_over_colour_timer = 0
            game_over_render_colours = random.sample(game_over_colours, 3)

        screen.blit(game_over.render('Game Over', False, game_over_render_colours[0]), (250, 150))
        screen.blit(game_over_stats.render(f'Score: {score_point}', False, game_over_render_colours[1]), (360, 215))
        screen.blit(game_over_stats.render(f'Survived: {end_time/1000:.2f}', False, game_over_render_colours[2]), (330, 250))

    pygame.display.update()     # Updates display surface

# Extra Features:
# 1. Player may Move Around
# 2. Player may Score Points when Passing an Enemy
# 3. Score depends both on Time and Points
# 4. Time Dependence Behavior
# 5. Dynamic Jump + Double Jump
# 6. Better Enemy Spawn Logic (Not Implemented Yet)
# 7. Cleaner and Organized Code (Process Input -> Update -> Render)
# 8. More of a C/C++ Code Data Structural Approach - No OOP Class Approach