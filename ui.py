import pygame


class UI:
    FONT_SIZE = 14
    SMALL_FONT_SIZE = 12
    PADDING = 10
    PANEL_WIDTH = 280
    PANEL_ALPHA = 180

    def __init__(self, screen_width, screen_height):
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.panel_visible = True
        self.font = None
        self.small_font = None
        self._init_fonts()

    def _init_fonts(self):
        try:
            self.font = pygame.font.SysFont("consolas", self.FONT_SIZE)
            self.small_font = pygame.font.SysFont("consolas", self.SMALL_FONT_SIZE)
        except Exception:
            self.font = pygame.font.Font(None, self.FONT_SIZE)
            self.small_font = pygame.font.Font(None, self.SMALL_FONT_SIZE)

    def draw_panel(self, screen, simulation, preset_name, preset_keys):
        if not self.panel_visible:
            return

        lines = []
        lines.append(("Gravity Simulation", (255, 255, 100)))
        lines.append(("", (255, 255, 255)))
        lines.append((f"Preset: {preset_name}", (200, 200, 200)))
        lines.append((f"Bodies: {len(simulation.bodies)}", (200, 200, 200)))
        lines.append(("", (255, 255, 255)))

        status = "PAUSED" if simulation.paused else "Running"
        status_color = (255, 100, 100) if simulation.paused else (100, 255, 100)
        lines.append((f"Status: {status}", status_color))

        trail_status = "ON" if simulation.trails_enabled else "OFF"
        lines.append((f"Trails: {trail_status}", (200, 200, 200)))

        lines.append(("", (255, 255, 255)))
        lines.append(("Controls:", (255, 255, 100)))
        lines.append(("  Space - Pause/Play", (180, 180, 180)))
        lines.append(("  Tab - Next preset", (180, 180, 180)))
        lines.append(("  1-5 - Load preset", (180, 180, 180)))
        lines.append(("  Click+Drag - Add body", (180, 180, 180)))
        lines.append(("  Scroll - Zoom", (180, 180, 180)))
        lines.append(("  Middle-click/WASD - Pan", (180, 180, 180)))
        lines.append(("  Delete - Remove hovered", (180, 180, 180)))
        lines.append(("  T - Toggle trails", (180, 180, 180)))
        lines.append(("  G - Toggle gravity lines", (180, 180, 180)))
        lines.append(("  C - Clear all", (180, 180, 180)))
        lines.append(("  R - Reset preset", (180, 180, 180)))
        lines.append(("  H - Hide/show this panel", (180, 180, 180)))

        panel_height = len(lines) * (self.FONT_SIZE + 4) + self.PADDING * 2
        panel_rect = pygame.Rect(
            self.PADDING,
            self.PADDING,
            self.PANEL_WIDTH,
            panel_height,
        )

        panel_surface = pygame.Surface(
            (panel_rect.width, panel_rect.height), pygame.SRCALPHA
        )
        panel_surface.fill((20, 20, 40, self.PANEL_ALPHA))
        pygame.draw.rect(panel_surface, (80, 80, 120, 200), panel_surface.get_rect(), 1)
        screen.blit(panel_surface, panel_rect.topleft)

        y_offset = self.PADDING
        for text, color in lines:
            text_surface = self.small_font.render(text, True, color)
            screen.blit(
                text_surface, (panel_rect.x + self.PADDING, panel_rect.y + y_offset)
            )
            y_offset += self.FONT_SIZE + 4

    def draw_hover_info(self, screen, camera, hovered_body):
        if hovered_body is None:
            return

        lines = []
        if hovered_body.name:
            lines.append((f"Name: {hovered_body.name}", (255, 255, 100)))
        lines.append((f"Mass: {hovered_body.mass:.1f}", (200, 200, 200)))
        lines.append(
            (f"Velocity: {hovered_body.get_velocity_magnitude():.2f}", (200, 200, 200))
        )
        lines.append(
            (f"Position: ({hovered_body.x:.0f}, {hovered_body.y:.0f})", (200, 200, 200))
        )

        padding = 8
        line_height = self.FONT_SIZE + 4
        panel_height = len(lines) * line_height + padding * 2
        panel_width = 200

        mouse_x, mouse_y = pygame.mouse.get_pos()
        panel_x = mouse_x + 15
        panel_y = mouse_y - 10

        if panel_x + panel_width > self.screen_width:
            panel_x = mouse_x - panel_width - 15
        if panel_y + panel_height > self.screen_height:
            panel_y = mouse_y - panel_height - 10

        panel_rect = pygame.Rect(panel_x, panel_y, panel_width, panel_height)
        panel_surface = pygame.Surface(
            (panel_rect.width, panel_rect.height), pygame.SRCALPHA
        )
        panel_surface.fill((20, 20, 40, self.PANEL_ALPHA))
        pygame.draw.rect(panel_surface, (80, 80, 120, 200), panel_surface.get_rect(), 1)
        screen.blit(panel_surface, panel_rect.topleft)

        y_offset = padding
        for text, color in lines:
            text_surface = self.small_font.render(text, True, color)
            screen.blit(text_surface, (panel_rect.x + padding, panel_rect.y + y_offset))
            y_offset += line_height

    def draw_preset_selector(self, screen, preset_names, current_index):
        if not self.panel_visible:
            return

        y_pos = self.screen_height - 40
        x_start = self.PADDING

        for idx, name in enumerate(preset_names):
            color = (255, 255, 100) if idx == current_index else (150, 150, 150)
            text = f"[{idx + 1}] {name}" if idx < 9 else name
            text_surface = self.small_font.render(text, True, color)
            screen.blit(text_surface, (x_start, y_pos))
            x_start += text_surface.get_width() + 15

    def resize(self, screen_width, screen_height):
        self.screen_width = screen_width
        self.screen_height = screen_height
