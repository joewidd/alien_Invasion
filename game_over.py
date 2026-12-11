import pygame
from typing import TYPE_CHECKING

from button import Button

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion

class GameOverScreen:
    """Darkens the game and shows the final score with a Play Again button."""

    def __init__(self, game: 'AlienInvasion'):
        self.game = game
        self.screen = game.screen
        self.boundaries = game.screen.get_rect()
        self.settings = game.settings
        self.game_stats = game.game_stats

        self.title_font = pygame.font.Font(self.settings.font_file, self.settings.game_over_font_size)
        self.text_font = pygame.font.Font(self.settings.font_file, self.settings.game_over_text_size)

        self.overlay = pygame.Surface(self.boundaries.size)
        self.overlay.fill((0, 0, 0))
        self.overlay.set_alpha(self.settings.game_over_overlay_alpha)

        self.title_image = self.title_font.render('GAME OVER', True, self.settings.font_color, None)
        self.title_rect = self.title_image.get_rect()
        self.title_rect.midbottom = (self.boundaries.centerx, self.boundaries.centery - 70)

        button_center = (self.boundaries.centerx, self.boundaries.centery + 150)
        self.play_again_button = Button(game, 'Play Again', center=button_center)

        self.update()

    def update(self):
        """Render the score lines. Call when the game ends."""
        lines = [
            f'Score: {self.game_stats.score:,.0f}',
            f'Level reached: {self.game_stats.level}',
        ]
        if self.game_stats.score > 0 and self.game_stats.score >= self.game_stats.hi_score:
            lines.append('New high score!')

        self.text_lines = []
        top = self.title_rect.bottom + 20
        for line in lines:
            image = self.text_font.render(line, True, self.settings.font_color, None)
            rect = image.get_rect()
            rect.midtop = (self.boundaries.centerx, top)
            top = rect.bottom + 8
            self.text_lines.append((image, rect))

    def draw(self):
        self.screen.blit(self.overlay, (0, 0))
        self.screen.blit(self.title_image, self.title_rect)
        for image, rect in self.text_lines:
            self.screen.blit(image, rect)
        self.play_again_button.draw()

    def check_clicked(self, mouse_pos):
        return self.play_again_button.check_clicked(mouse_pos)
