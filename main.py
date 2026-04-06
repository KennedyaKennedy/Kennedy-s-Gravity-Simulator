import pygame
import sys
import random
import math

from body import Body
from simulation import Camera, Simulation
from presets import Presets
from ui import UI


class GravitySim:
    WIDTH = 1200
    HEIGHT = 800
    FPS = 60
    BG_COLOR = (10, 10, 26)
    STAR_COUNT = 200

    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode(
            (self.WIDTH, self.HEIGHT), pygame.RESIZABLE
        )
        pygame.display.set_caption("N-Body Gravity Simulation")
        self.clock = pygame.time.Clock()
        self.running = True

        self.camera = Camera(self.WIDTH, self.HEIGHT)
        self.simulation = Simulation()
        self.ui = UI(self.WIDTH, self.HEIGHT)

        self.presets = Presets.get_all()
        self.preset_names = list(self.presets.keys())
        self.current_preset_index = 0
        self.current_preset_name = self.preset_names[0]

        self.stars = self._generate_stars()
        self.mouse_held = False
        self.mouse_start_pos = None
        self.middle_mouse_held = False
        self.middle_mouse_start = None
        self.hovered_body = None

        self.load_preset(self.current_preset_name)

    def _generate_stars(self):
        stars = []
        for _ in range(self.STAR_COUNT):
            x = random.randint(0, self.WIDTH)
            y = random.randint(0, self.HEIGHT)
            size = random.randint(1, 2)
            brightness = random.randint(100, 255)
            stars.append((x, y, size, brightness))
        return stars

    def load_preset(self, name):
        self.simulation.clear()
        bodies = self.presets[name]()
        for body in bodies:
            self.simulation.add_body(body)
        self.current_preset_name = name
        self.camera.offset_x = 0.0
        self.camera.offset_y = 0.0
        self.camera.zoom = 1.0

    def get_body_at_screen_pos(self, screen_x, screen_y):
        wx, wy = self.camera.screen_to_world(screen_x, screen_y)
        for body in self.simulation.bodies:
            dx = body.x - wx
            dy = body.y - wy
            dist = math.sqrt(dx * dx + dy * dy)
            if dist < max(body.radius, 10 / self.camera.zoom):
                return body
        return None

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            elif event.type == pygame.VIDEORESIZE:
                self.WIDTH = event.w
                self.HEIGHT = event.h
                self.screen = pygame.display.set_mode(
                    (self.WIDTH, self.HEIGHT), pygame.RESIZABLE
                )
                self.camera.resize(self.WIDTH, self.HEIGHT)
                self.ui.resize(self.WIDTH, self.HEIGHT)
                self.stars = self._generate_stars()

            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    self.mouse_held = True
                    self.mouse_start_pos = event.pos
                elif event.button == 2:
                    self.middle_mouse_held = True
                    self.middle_mouse_start = event.pos
                elif event.button == 3:
                    body = self.get_body_at_screen_pos(event.pos[0], event.pos[1])
                    if body:
                        self.simulation.remove_body(body)

            elif event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1 and self.mouse_held:
                    self.mouse_held = False
                    if self.mouse_start_pos:
                        dx = (event.pos[0] - self.mouse_start_pos[0]) / self.camera.zoom
                        dy = (event.pos[1] - self.mouse_start_pos[1]) / self.camera.zoom
                        wx, wy = self.camera.screen_to_world(
                            self.mouse_start_pos[0], self.mouse_start_pos[1]
                        )
                        new_body = Body(
                            x=wx,
                            y=wy,
                            vx=dx * 0.1,
                            vy=dy * 0.1,
                            mass=random.uniform(20, 100),
                        )
                        self.simulation.add_body(new_body)
                    self.mouse_start_pos = None
                elif event.button == 2:
                    self.middle_mouse_held = False
                    self.middle_mouse_start = None

            elif event.type == pygame.MOUSEMOTION:
                if self.middle_mouse_held and self.middle_mouse_start:
                    dx = event.pos[0] - self.middle_mouse_start[0]
                    dy = event.pos[1] - self.middle_mouse_start[1]
                    self.camera.pan(dx, dy)
                    self.middle_mouse_start = event.pos

            elif event.type == pygame.MOUSEWHEEL:
                self.camera.zoom_at(1.1 if event.y > 0 else 0.9, event.x, event.y)

            elif event.type == pygame.KEYDOWN:
                self.handle_key(event.key)

    def handle_key(self, key):
        if key == pygame.K_SPACE:
            self.simulation.paused = not self.simulation.paused
        elif key == pygame.K_TAB:
            self.current_preset_index = (self.current_preset_index + 1) % len(
                self.preset_names
            )
            self.load_preset(self.preset_names[self.current_preset_index])
        elif key == pygame.K_r:
            self.load_preset(self.current_preset_name)
        elif key == pygame.K_t:
            self.simulation.trails_enabled = not self.simulation.trails_enabled
            for body in self.simulation.bodies:
                body.trail_visible = self.simulation.trails_enabled
        elif key == pygame.K_g:
            self.simulation.gravity_lines_enabled = (
                not self.simulation.gravity_lines_enabled
            )
        elif key == pygame.K_c:
            self.simulation.clear()
        elif key == pygame.K_h:
            self.ui.panel_visible = not self.ui.panel_visible
        elif key == pygame.K_DELETE or key == pygame.K_BACKSPACE:
            if self.hovered_body:
                self.simulation.remove_body(self.hovered_body)
                self.hovered_body = None
        elif key in [pygame.K_1, pygame.K_2, pygame.K_3, pygame.K_4, pygame.K_5]:
            index = key - pygame.K_1
            if index < len(self.preset_names):
                self.current_preset_index = index
                self.load_preset(self.preset_names[index])

        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            self.camera.pan(0, -10)
        if keys[pygame.K_s]:
            self.camera.pan(0, 10)
        if keys[pygame.K_a]:
            self.camera.pan(-10, 0)
        if keys[pygame.K_d]:
            self.camera.pan(10, 0)

    def update(self):
        steps_per_frame = 3
        for _ in range(steps_per_frame):
            self.simulation.step()
            self.simulation.handle_collisions()

        mouse_pos = pygame.mouse.get_pos()
        self.hovered_body = self.get_body_at_screen_pos(mouse_pos[0], mouse_pos[1])

    def draw(self):
        self.screen.fill(self.BG_COLOR)

        for star in self.stars:
            x, y, size, brightness = star
            pygame.draw.circle(
                self.screen, (brightness, brightness, brightness), (x, y), size
            )

        self.simulation.draw_gravity_lines(self.screen, self.camera)

        for body in self.simulation.bodies:
            body.draw_trail(self.screen, self.camera)

        for body in self.simulation.bodies:
            body.draw(self.screen, self.camera)

        if self.mouse_held and self.mouse_start_pos:
            mouse_pos = pygame.mouse.get_pos()
            wx, wy = self.camera.screen_to_world(
                self.mouse_start_pos[0], self.mouse_start_pos[1]
            )
            preview_body = Body(x=wx, y=wy, mass=50)
            preview_body.draw_velocity_preview(
                self.screen, self.camera, mouse_pos[0], mouse_pos[1]
            )

        self.ui.draw_panel(
            self.screen,
            self.simulation,
            self.current_preset_name,
            self.presets,
        )
        self.ui.draw_hover_info(self.screen, self.camera, self.hovered_body)
        self.ui.draw_preset_selector(
            self.screen, self.preset_names, self.current_preset_index
        )

        pygame.display.flip()

    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(self.FPS)

        pygame.quit()
        sys.exit()


if __name__ == "__main__":
    sim = GravitySim()
    sim.run()
