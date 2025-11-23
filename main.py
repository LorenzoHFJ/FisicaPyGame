from multiprocessing.util import close_all_fds_except

import pygame
import math

import floor_data as floor
import data
import physics

pygame.init()

screen = pygame.display.set_mode((500, 500))
clock = pygame.time.Clock()

camera = [0, 0, 200, 0]
center_offset = [screen.get_width() / 2, screen.get_height() / 2]

running = True

def draw_floor():
    l = floor.l
    v = floor.v
    for a,b in l:
        p1 = v[a]
        p2 = v[b]

        p1_camera = [(p1[0] - camera[0]) * (camera[2] / 100), (camera[1] - p1[1]) * (camera[2] / 100)]
        p2_camera = [(p2[0] - camera[0]) * (camera[2] / 100), (camera[1] - p2[1]) * (camera[2] / 100)]

        p1_camrot = [math.cos(0 - camera[3]) * p1_camera[0] - math.sin(0 - camera[3]) * p1_camera[1], math.sin(0 - camera[3]) * p1_camera[0] + math.cos(0 - camera[3]) * p1_camera[1]]
        p2_camrot = [math.cos(0 - camera[3]) * p2_camera[0] - math.sin(0 - camera[3]) * p2_camera[1], math.sin(0 - camera[3]) * p2_camera[0] + math.cos(0 - camera[3]) * p2_camera[1]]

        p1_world = [p1_camrot[0] + center_offset[0], p1_camrot[1] + center_offset[1]]
        p2_world = [p2_camrot[0] + center_offset[0], p2_camrot[1] + center_offset[1]]
        pygame.draw.line(screen, (0, 255, 0), p1_world, p2_world, 1)

def draw_obj(obj):
    v, l, p = obj["v"], obj["l"], obj["p"]
    for a, b in l:
        p1 = v[a]
        p2 = v[b]

        p1_pos = [p1[0] + p["x"], p1[1] + p["y"]]
        p2_pos = [p2[0] + p["x"], p2[1] + p["y"]]

        p1_rot = [math.cos(p["a"]) * p1_pos[0] - math.sin(p["a"]) * p1_pos[1], math.sin(p["a"]) * p1_pos[0] + math.cos(p["a"]) * p1_pos[1]]
        p2_rot = [math.cos(p["a"]) * p2_pos[0] - math.sin(p["a"]) * p2_pos[1], math.sin(p["a"]) * p2_pos[0] + math.cos(p["a"]) * p2_pos[1]]

        p1_camera = [(p1_rot[0] - camera[0]) * (camera[2] / 100), (camera[1] - p1_rot[1]) * (camera[2] / 100)]
        p2_camera = [(p2_rot[0] - camera[0]) * (camera[2] / 100), (camera[1] - p2_rot[1]) * (camera[2] / 100)]

        p1_camrot = [math.cos(0 - camera[3]) * p1_camera[0] - math.sin(0 - camera[3]) * p1_camera[1], math.sin(0 - camera[3]) * p1_camera[0] + math.cos(0 - camera[3]) * p1_camera[1]]
        p2_camrot = [math.cos(0 - camera[3]) * p2_camera[0] - math.sin(0 - camera[3]) * p2_camera[1], math.sin(0 - camera[3]) * p2_camera[0] + math.cos(0 - camera[3]) * p2_camera[1]]

        p1_world = [p1_camrot[0] + center_offset[0], p1_camrot[1] + center_offset[1]]
        p2_world = [p2_camrot[0] + center_offset[0], p2_camrot[1] + center_offset[1]]
        pygame.draw.line(screen, (255, 255, 255), p1_world, p2_world, 1)

def render():
    screen.fill((0, 0, 0))

    draw_floor()
    for obj in data.objs:
        # physics.gravity_pull(obj)
        physics.update_obj(obj)
        draw_obj(obj)

def move_camera():
    global camera

    ks = pygame.key.get_pressed()
    if ks[pygame.K_UP]:
        camera[1] += 1
    if ks[pygame.K_DOWN]:
        camera[1] -= 1
    if ks[pygame.K_RIGHT]:
        camera[0] += 1
    if ks[pygame.K_LEFT]:
        camera[0] -= 1

    if ks[pygame.K_w]:
        camera[2] += 10
    if ks[pygame.K_s]:
        camera[2] -= 10

    if ks[pygame.K_a]:
        camera[3] -= math.pi / 180
    if ks[pygame.K_d]:
        camera[3] += math.pi / 180

    print(camera)

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    render()
    move_camera()

    pygame.display.flip()

    clock.tick(60)

pygame.quit()
