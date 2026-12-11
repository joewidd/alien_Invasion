import pygame
from typing import TYPE_CHECKING

from button import Button

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion

class PauseScreen:
    """Darkens the game and shows PAUSED with how to resume."""

    def __init__(self, game: 'AlienInvasion'):
        self.screen = game.screen
        self.boundaries = game.screen.get_rect()
        self.settings = game.settings

        title_font = pygame.font.Font(self.settings.font_file, self.settings.game_over_font_size)
        text_font = pygame.font.Font(self.settings.font_file, self.settings.game_over_text_size)

        self.overlay = pygame.Surface(self.boundaries.size)
        self.overlay.fill((0, 0, 0))
        self.overlay.set_alpha(self.settings.game_over_overlay_alpha)

        self.title_image = title_font.render('PAUSED', True, self.settings.font_color, None)
        self.title_rect = self.title_image.get_rect()
        self.title_rect.midbottom = self.boundaries.center

        self.hint_image = text_font.render('Press P or ESC to resume', True, self.settings.font_color, None)
        self.hint_rect = self.hint_image.get_rect()
        self.hint_rect.midtop = (self.boundaries.centerx, self.title_rect.bottom + 20)

        restart_center = (self.boundaries.centerx, self.hint_rect.bottom + 60)
        self.restart_button = Button(game, 'Restart', center=restart_center, small=True)
        quit_center = (self.boundaries.centerx, self.restart_button.rect.bottom + 15
                       + self.settings.small_button_h // 2)
        self.quit_button = Button(game, 'Quit', center=quit_center, small=True)

    def draw(self):
        self.screen.blit(self.overlay, (0, 0))
        self.screen.blit(self.title_image, self.title_rect)
        self.screen.blit(self.hint_image, self.hint_rect)
        self.restart_button.draw()
        self.quit_button.draw()

    def check_clicked(self, mouse_pos):
        """Return 'restart', 'quit', or None for what was clicked."""
        if self.restart_button.check_clicked(mouse_pos):
            return 'restart'
        if self.quit_button.check_clicked(mouse_pos):
            return 'quit'
        return None
