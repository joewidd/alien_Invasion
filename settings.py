from pathlib import Path

class Settings:
    def __init__(self):
        self.score_path = Path.cwd() / 'Assets' / 'file'
        self.image_path = Path.cwd() / 'Assets' / 'images'
        self.sound_path = Path.cwd() / 'Assets' / 'sound'
        self.font_path = Path.cwd() / 'Assets' / 'fonts'
        self.name = 'Shootin` Space'
        self.screen_w = 1200
        self.screen_h = 800
        self.FPS = 60
        self.bg_file = self.image_path / 'pixel_space_background.png'
        # Aliens speed up faster each level than the ship does
        self.difficulty_scale = 1.15
        self.ship_difficulty_scale = 1.04
        self.scores_file = self.score_path / 'scores.json'

        self.ship_file = self.image_path / 'new_ship.png'
        self.ship_w = 40
        self.ship_h = 60

        self.bullet_file = self.image_path / 'blueLaserBlast.png'
        self.laser_sound = self.sound_path / 'pewpew_1.wav'
        self.impact_sound = self.sound_path / 'explosion.wav'
        self.play_sound = self.sound_path / 'play.mp3'

        # Background music
        self.music_path = self.sound_path / '5 Action Chiptunes By Juhani Junkala'
        self.title_music = self.music_path / 'Title Screen.wav'
        # (first level, track): each track plays from its first level until
        # the next track's first level. The last track plays from then on.
        self.level_music = [
            (1, self.music_path / 'Level 1.wav'),
            (4, self.music_path / 'Level 2.wav'),
            (7, self.music_path / 'Level 3.wav'),
        ]
        self.ending_music = self.music_path / 'Ending.wav'
        self.music_volume = 0.4

        self.alien_file = self.image_path / 'custom_alien_1.png'
        self.alien_w = 40
        self.alien_h = 40
        self.fleet_direction = 1

        self.button_w = 200
        self.button_h = 50
        self.button_color = (217, 148, 20)
        # Smaller buttons used on the pause screen
        self.small_button_w = 180
        self.small_button_h = 40
        self.small_button_font_size = 32

        self.font_color = (255, 255, 255)
        self.button_font_size = 43
        self.HUD_font_size = 20
        self.HUD_hint_font_size = 14
        self.game_over_font_size = 90
        self.game_over_text_size = 32
        self.game_over_overlay_alpha = 170   # 0 = clear, 255 = solid black
        self.font_file = self.font_path / 'Workbench' / 'Workbench-Regular-VariableFont_BLED,SCAN.ttf'

    def initialize_dynamic_settings(self):
        self.ship_speed = 10
        self.starting_ship_count = 3

        self.bullet_w = 10
        self.bullet_h = 40
        self.bullet_speed = 15
        self.bullet_amount = 3

        self.alien_points = 50
        self.fleet_speed = 2
        self.fleet_drop_speed = 20

    def increase_difficulty(self):
        self.ship_speed *= self.ship_difficulty_scale
        self.bullet_speed *= self.ship_difficulty_scale
        self.fleet_speed *= self.difficulty_scale


