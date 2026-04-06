import math
import pygame
from body import Body


class Camera:
    def __init__(self, screen_width, screen_height):
        self.offset_x = 0.0
        self.offset_y = 0.0
        self.zoom = 1.0
        self.screen_center_x = screen_width / 2
        self.screen_center_y = screen_height / 2
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.min_zoom = 0.1
        self.max_zoom = 5.0
        self.zoom_speed = 0.1
        self.pan_speed = 1.0

    def world_to_screen(self, wx, wy):
        sx = int((wx - self.offset_x) * self.zoom + self.screen_center_x)
        sy = int((wy - self.offset_y) * self.zoom + self.screen_center_y)
        return (sx, sy)

    def screen_to_world(self, sx, sy):
        wx = (sx - self.screen_center_x) / self.zoom + self.offset_x
        wy = (sy - self.screen_center_y) / self.zoom + self.offset_y
        return (wx, wy)

    def pan(self, dx, dy):
        self.offset_x -= dx / self.zoom * self.pan_speed
        self.offset_y -= dy / self.zoom * self.pan_speed

    def zoom_at(self, factor, screen_x=None, screen_y=None):
        old_zoom = self.zoom
        self.zoom *= factor
        self.zoom = max(self.min_zoom, min(self.max_zoom, self.zoom))

        if screen_x is not None and screen_y is not None:
            wx, wy = self.screen_to_world(screen_x, screen_y)
            self.offset_x = wx - (screen_x - self.screen_center_x) / self.zoom
            self.offset_y = wy - (screen_y - self.screen_center_y) / self.zoom

    def resize(self, screen_width, screen_height):
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.screen_center_x = screen_width / 2
        self.screen_center_y = screen_height / 2


class Simulation:
    def __init__(self, G=1.0, softening=5.0, dt=0.5):
        self.G = G
        self.softening = softening
        self.dt = dt
        self.bodies = []
        self.paused = False
        self.trails_enabled = True
        self.gravity_lines_enabled = False
        self.trail_update_counter = 0
        self.trail_update_interval = 2

    def add_body(self, body):
        self.bodies.append(body)

    def remove_body(self, body):
        if body in self.bodies:
            self.bodies.remove(body)

    def clear(self):
        self.bodies.clear()

    def compute_accelerations(self):
        for body in self.bodies:
            body.ax = 0.0
            body.ay = 0.0

        for i in range(len(self.bodies)):
            for j in range(i + 1, len(self.bodies)):
                body_a = self.bodies[i]
                body_b = self.bodies[j]

                dx = body_b.x - body_a.x
                dy = body_b.y - body_a.y
                dist_sq = dx * dx + dy * dy + self.softening**2
                dist = math.sqrt(dist_sq)
                force = self.G / (dist_sq * dist)

                body_a.ax += force * body_b.mass * dx
                body_a.ay += force * body_b.mass * dy
                body_b.ax -= force * body_a.mass * dx
                body_b.ay -= force * body_a.mass * dy

    def step(self):
        if self.paused:
            return

        self.compute_accelerations()

        for body in self.bodies:
            body.x += body.vx * self.dt + 0.5 * body.ax * self.dt**2
            body.y += body.vy * self.dt + 0.5 * body.ay * self.dt**2

        old_accelerations = [(body.ax, body.ay) for body in self.bodies]
        self.compute_accelerations()

        for idx, body in enumerate(self.bodies):
            old_ax, old_ay = old_accelerations[idx]
            body.vx += 0.5 * (old_ax + body.ax) * self.dt
            body.vy += 0.5 * (old_ay + body.ay) * self.dt

        self.trail_update_counter += 1
        if self.trail_update_counter >= self.trail_update_interval:
            self.trail_update_counter = 0
            if self.trails_enabled:
                for body in self.bodies:
                    body.add_trail_point()

    def handle_collisions(self):
        to_remove = []
        to_add = []

        for i in range(len(self.bodies)):
            if i in to_remove:
                continue
            for j in range(i + 1, len(self.bodies)):
                if j in to_remove:
                    continue

                body_a = self.bodies[i]
                body_b = self.bodies[j]

                dx = body_b.x - body_a.x
                dy = body_b.y - body_a.y
                dist = math.sqrt(dx * dx + dy * dy)
                min_dist = body_a.radius + body_b.radius

                if dist < min_dist:
                    total_mass = body_a.mass + body_b.mass
                    new_x = (
                        body_a.x * body_a.mass + body_b.x * body_b.mass
                    ) / total_mass
                    new_y = (
                        body_a.y * body_a.mass + body_b.y * body_b.mass
                    ) / total_mass
                    new_vx = (
                        body_a.vx * body_a.mass + body_b.vx * body_b.mass
                    ) / total_mass
                    new_vy = (
                        body_a.vy * body_a.mass + body_b.vy * body_b.mass
                    ) / total_mass

                    new_body = Body(
                        x=new_x,
                        y=new_y,
                        vx=new_vx,
                        vy=new_vy,
                        mass=total_mass,
                        name=body_a.name if body_a.mass >= body_b.mass else body_b.name,
                    )

                    longer_trail = (
                        body_a.trail
                        if len(body_a.trail) > len(body_b.trail)
                        else body_b.trail
                    )
                    new_body.trail = list(longer_trail)

                    to_remove.extend([i, j])
                    to_add.append(new_body)

        for idx in sorted(set(to_remove), reverse=True):
            self.bodies.pop(idx)

        for body in to_add:
            self.bodies.append(body)

        return len(to_add) > 0

    def draw_gravity_lines(self, screen, camera):
        if not self.gravity_lines_enabled:
            return

        for i in range(len(self.bodies)):
            for j in range(i + 1, len(self.bodies)):
                body_a = self.bodies[i]
                body_b = self.bodies[j]

                dx = body_b.x - body_a.x
                dy = body_b.y - body_a.y
                dist = math.sqrt(dx * dx + dy * dy)

                if dist > 0:
                    alpha = min(255, int(1000 / dist))
                    start = camera.world_to_screen(body_a.x, body_a.y)
                    end = camera.world_to_screen(body_b.x, body_b.y)

                    pygame.draw.line(
                        screen,
                        (255, 255, 255, alpha),
                        start,
                        end,
                        max(1, int(2 / dist * 50)),
                    )
