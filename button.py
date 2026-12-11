import pygame.font
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion

class Button:
    def __init__(self, game:'AlienInvasion', msg, center=None, small=False):
        self.game = game
        self.screen = game.screen
        self.boundaries = game.screen.get_rect()
        self.settings = game.settings
        if small:
            w, h, font_size = (self.settings.small_button_w, self.settings.small_button_h,
                               self.settings.small_button_font_size)
        else:
            w, h, font_size = (self.settings.button_w, self.settings.button_h,
                               self.settings.button_font_size)
        self.font = pygame.font.Font(self.settings.font_file, font_size)
        self.msg_image = self.font.render(msg, True, self.settings.font_color, None)
        # Widen the button if the text doesn't fit the default width
        width = max(w, self.msg_image.get_width() + 40)
        self.rect = pygame.Rect(0,0,width,h)
        self.rect.center = center if center else self.boundaries.center
        self.msg_image_rect = self.msg_image.get_rect()
        self.msg_image_rect.center = self.rect.center

    def draw(self):
        self.screen.fill(self.settings.button_color, self.rect)
        self.screen.blit(self.msg_image, self.msg_image_rect)

    def check_clicked(self, mouse_pos):
        return self.rect.collidepoint(mouse_pos)
