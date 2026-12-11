import sys
import pygame
from game_stats import GameStats
from settings import Settings
from ship import Ship
from arsenal import Arsenal
# from alien import Alien
from alien_fleet import AlienFleet
from time import sleep
from button import Button
from hud import HUD
from game_over import GameOverScreen
from pause_screen import PauseScreen

class AlienInvasion:
    def __init__(self):
        pygame.init()
        self.settings = Settings()
        self.settings.initialize_dynamic_settings()

        self.screen = pygame.display.set_mode((self.settings.screen_w,self.settings.screen_h))
        pygame.display.set_caption(self.settings.name)

        self.bg = pygame.image.load(self.settings.bg_file)
        self.bg = pygame.transform.scale(self.bg, (self.settings.screen_w, self.settings.screen_h))


        self.game_stats = GameStats(self)
        self.HUD = HUD(self)
        self.running = True
        self.clock = pygame.time.Clock()

        pygame.mixer.init()
        self.laser_sound = pygame.mixer.Sound(self.settings.laser_sound)
        self.laser_sound.set_volume(0.5)
        self.impact_sound = pygame.mixer.Sound(self.settings.impact_sound)
        self.impact_sound.set_volume(0.5)
        self.play_sound = pygame.mixer.Sound(self.settings.play_sound)
        self.play_sound.set_volume(1.0)

        # Background music streams through pygame.mixer.music, separate
        # from the sound effect channels above.
        self.MUSIC_END = pygame.USEREVENT + 1
        pygame.mixer.music.set_endevent(self.MUSIC_END)
        pygame.mixer.music.set_volume(self.settings.music_volume)
        self.current_music = None
        self._play_music(self.settings.title_music)

        self.ship = Ship(self, Arsenal(self))
        self.alien_fleet = AlienFleet(self)
        self.play_button = Button(self, 'Play')
        self.game_over_screen = GameOverScreen(self)
        self.pause_screen = PauseScreen(self)
        self.game_active = False
        self.game_over = False
        self.paused = False

    def run_game(self):
        #game loop
        while self.running:
            self._check_events()
            if self.game_active and not self.paused:
                self.ship.update()
                self.alien_fleet.update()
                self._check_collisions()
            self._update_screen()
            self.clock.tick(self.settings.FPS)

    def _check_collisions(self):
        # check for ship
        if self.ship.check_collisions(self.alien_fleet.fleet):
            self._check_game_status()
        # check for aliens
        if self.alien_fleet.check_fleet_bottom():
            self._check_game_status()

        if self.alien_fleet.check_destroyed_status():
            self.settings.increase_difficulty()
            # update game stats level
            self.game_stats.update_level()
            # update hud view
            self.HUD.update_level()
            self._play_level_music()
            # build the next fleet after the level number has advanced
            self._reset_level()

        # check for bullets
        collisions = self.alien_fleet.check_collisions(self.ship.arsenal.arsenal)
        if collisions:
            self.impact_sound.play()
            self.impact_sound.fadeout(500)
            self.game_stats.update(collisions)
            self.HUD.update_scores()

    def _check_game_status(self):
        if self.game_stats.ships_left > 0:
            self.game_stats.ships_left -= 1
            self._reset_level()
            sleep(0.5)
        else:
            self.game_active = False
            self.game_over = True
            self.game_over_screen.update()
            # Play the ending once; title music resumes when it finishes
            self._play_music(self.settings.ending_music, loops=0)

    def _play_music(self, track, loops=-1):
        """Switch the background music, unless that track is already playing."""
        if track == self.current_music and pygame.mixer.music.get_busy():
            return
        self.current_music = track
        pygame.mixer.music.load(track)
        pygame.mixer.music.play(loops)

    def _play_level_music(self):
        # Pick the last track whose first level has been reached
        level = self.game_stats.level
        track = self.settings.level_music[0][1]
        for first_level, level_track in self.settings.level_music:
            if level >= first_level:
                track = level_track
        self._play_music(track)

    def _reset_level(self):
        self.ship.arsenal.arsenal.empty()
        self.alien_fleet.fleet.empty()
        self.alien_fleet.create_fleet()

    def restart_game(self):
        self.settings.initialize_dynamic_settings()
        self.game_stats.reset_stats()
        self.HUD.update_scores()
        self.HUD.update_level()
        self.alien_fleet.fleet_direction = self.settings.fleet_direction
        self._reset_level()
        self.ship._center_ship()
        self.game_active = True
        self.game_over = False
        self.paused = False
        self.ship.moving_right = False
        self.ship.moving_left = False
        # Always start the level 1 track from the beginning, even if it
        # was already loaded (e.g. restarting from pause on level 1)
        self.current_music = None
        self._play_level_music()
        pygame.mouse.set_visible(False)

    def _update_screen(self):
        self.screen.blit(self.bg, (0,0))
        self.ship.draw()
        self.alien_fleet.draw()
        self.HUD.draw()

        if self.paused:
            self.pause_screen.draw()
        elif self.game_over:
            self.game_over_screen.draw()
            pygame.mouse.set_visible(True)
        elif not self.game_active:
            self.play_button.draw()
            pygame.mouse.set_visible(True)


        pygame.display.flip()

    def _check_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self._quit_game()
            elif event.type == pygame.KEYDOWN and self.game_active == True:
                self. _check_keydown_events(event)
            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)
            elif event.type == pygame.MOUSEBUTTONDOWN:
                self._check_button_clicked()
            elif event.type == self.MUSIC_END:
                self._check_music_ended()

    def _check_music_ended(self):
        # Once the ending track finishes on the game over screen,
        # go back to the title music. Ignore end events from tracks
        # that were cut off by switching songs.
        if (self.current_music == self.settings.ending_music
                and not self.game_active
                and not pygame.mixer.music.get_busy()):
            self._play_music(self.settings.title_music)

    def _quit_game(self):
        self.game_stats.save_scores()
        self.running = False
        pygame.quit()
        sys.exit()

    def _check_button_clicked(self):
        mouse_pos = pygame.mouse.get_pos()
        # Only the button that's on screen can be clicked
        if self.paused:
            choice = self.pause_screen.check_clicked(mouse_pos)
            if choice == 'quit':
                # Let the click sound play before the window closes
                self.play_sound.play()
                sleep(min(self.play_sound.get_length(), 1.0))
                self._quit_game()
            clicked = choice == 'restart'
            if clicked:
                # Restart from pause also clears the session's max score
                # (restart_game redraws the HUD scores afterwards)
                self.game_stats.max_score = 0
        elif self.game_over:
            clicked = self.game_over_screen.check_clicked(mouse_pos)
        elif not self.game_active:
            clicked = self.play_button.check_clicked(mouse_pos)
        else:
            clicked = False

        if clicked:
            self.play_sound.play()
            self.restart_game()

    def _toggle_pause(self):
        self.paused = not self.paused
        # Show the cursor while paused so the Restart button can be clicked
        pygame.mouse.set_visible(self.paused)
        if self.paused:
            pygame.mixer.music.pause()
        else:
            pygame.mixer.music.unpause()

    def _check_keydown_events(self, event):
        if event.key == pygame.K_p:
            self._toggle_pause()
        elif event.key == pygame.K_ESCAPE:
            self._toggle_pause()
        elif self.paused:
            # Ignore movement and firing while paused
            return
        elif event.key == pygame.K_RIGHT or event.key == pygame.K_d:
            self.ship.moving_right = True
        elif event.key == pygame.K_LEFT or event.key == pygame.K_a:
            self.ship.moving_left = True
        elif event.key == pygame.K_SPACE:
            if self.ship.fire():
                self.laser_sound.play()
                self.laser_sound.fadeout(250)

    def _check_keyup_events(self, event):
        if event.key == pygame.K_RIGHT or event.key == pygame.K_d:
            self.ship.moving_right = False
        elif event.key == pygame.K_LEFT or event.key == pygame.K_a:
            self.ship.moving_left = False

if __name__ == '__main__':
    ai = AlienInvasion()
    ai.run_game()
