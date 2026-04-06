import pygame
import math


class Body:
    def __init__(self, x, y, vx=0.0, vy=0.0, mass=100.0, color=None, name=None):
        self.x = x
        self.y = y
        self.vx = vx
        self.vy = vy
        self.mass = mass
        self.ax = 0.0
        self.ay = 0.0
        self.name = name
        self.trail = []
        self.max_trail = 200
        self.trail_visible = True
        self.color = color or self._calculate_color()
        self.radius = self._calculate_radius()
        self.glow = self.mass > 500

    def _calculate_radius(self):
        return max(3, int(2 * (self.mass ** (1 / 3))))

    def _calculate_color(self):
        if self.mass > 1000:
            return (255, 248, 224)
        elif self.mass > 500:
            return (255, 138, 74)
        elif self.mass > 200:
            return (255, 221, 74)
        elif self.mass > 100:
            return (74, 255, 122)
        else:
            return (74, 158, 255)

    def add_trail_point(self):
        self.trail.append((self.x, self.y))
        if len(self.trail) > self.max_trail:
            self.trail.pop(0)

    def clear_trail(self):
        self.trail.clear()

    def draw_trail(self, screen, camera):
        if not self.trail_visible or len(self.trail) < 2:
            return

        for i in range(1, len(self.trail)):
            alpha = int(255 * (i / len(self.trail)))
            trail_color = (
                max(0, min(255, self.color[0] * alpha // 255)),
                max(0, min(255, self.color[1] * alpha // 255)),
                max(0, min(255, self.color[2] * alpha // 255)),
            )

            x1 = int(
                (self.trail[i - 1][0] - camera.offset_x) * camera.zoom
                + camera.screen_center_x
            )
            y1 = int(
                (self.trail[i - 1][1] - camera.offset_y) * camera.zoom
                + camera.screen_center_y
            )
            x2 = int(
                (self.trail[i][0] - camera.offset_x) * camera.zoom
                + camera.screen_center_x
            )
            y2 = int(
                (self.trail[i][1] - camera.offset_y) * camera.zoom
                + camera.screen_center_y
            )

            if 0 <= x1 <= screen.get_width() and 0 <= y1 <= screen.get_height():
                pygame.draw.line(
                    screen,
                    trail_color,
                    (x1, y1),
                    (x2, y2),
                    max(1, int(camera.zoom * 2)),
                )

    def draw(self, screen, camera):
        x = int((self.x - camera.offset_x) * camera.zoom + camera.screen_center_x)
        y = int((self.y - camera.offset_y) * camera.zoom + camera.screen_center_y)
        radius = max(2, int(self.radius * camera.zoom))

        if self.glow:
            glow_radius = radius * 3
            glow_surface = pygame.Surface(
                (glow_radius * 2, glow_radius * 2), pygame.SRCALPHA
            )
            for r in range(glow_radius, 0, -1):
                alpha = int(50 * (1 - r / glow_radius))
                pygame.draw.circle(
                    glow_surface, (*self.color, alpha), (glow_radius, glow_radius), r
                )
            screen.blit(glow_surface, (x - glow_radius, y - glow_radius))

        pygame.draw.circle(screen, self.color, (x, y), radius)

        if radius > 4:
            highlight_pos = (x - radius // 3, y - radius // 3)
            highlight_radius = max(1, radius // 4)
            pygame.draw.circle(
                screen, (255, 255, 255, 128), highlight_pos, highlight_radius
            )

    def draw_velocity_preview(self, screen, camera, end_x, end_y):
        start_x = int((self.x - camera.offset_x) * camera.zoom + camera.screen_center_x)
        start_y = int((self.y - camera.offset_y) * camera.zoom + camera.screen_center_y)

        dx = end_x - start_x
        dy = end_y - start_y
        length = math.sqrt(dx * dx + dy * dy)

        if length > 5:
            segments = int(length / 10)
            for i in range(segments):
                alpha = int(200 * (1 - i / segments))
                t = i / segments
                px = int(start_x + dx * t)
                py = int(start_y + dy * t)
                pygame.draw.circle(screen, (255, 255, 255, alpha), (px, py), 2)

            arrow_angle = math.atan2(dy, dx)
            arrow_length = 10
            for offset in [-0.4, 0.4]:
                ax = int(end_x - arrow_length * math.cos(arrow_angle + offset))
                ay = int(end_y - arrow_length * math.sin(arrow_angle + offset))
                pygame.draw.line(screen, (255, 255, 255), (end_x, end_y), (ax, ay), 2)

    def get_velocity_magnitude(self):
        return math.sqrt(self.vx * self.vx + self.vy * self.vy)

    def __repr__(self):
        return f"Body(mass={self.mass}, pos=({self.x:.1f}, {self.y:.1f}))"
