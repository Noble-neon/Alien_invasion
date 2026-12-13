class Settings:
    """A class to store all settings for Alien Invasion."""
    def __init__(self):
        # Screen settings
        self.bullets_allowed = 3
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_color = (13, 20, 39)

        self.ship_speed = 2
        self.ship_limit = 3

        self.bullet_speed = 8
        self.bullet_width = 3
        self.bullet_height = 15
        self.bullet_color = (199, 78, 116)
        self.number_color = (199, 78, 116)

        self.alien_speed = 1.0

        self.fleet_drop_speed = 15

        self.speedup_scale = 1.1
        self.score_scale = 1.5
        self.initialize_dynamic_settings()

    def initialize_dynamic_settings(self):
        """Initialize settings that change throughout the game."""
        self.ship_speed = 1.5
        self.bullet_speed = 3.0
        self.alien_speed = 1.0
        self.alien_points = 50
        # fleet_direction of 1 represents right; -1 represents left.
        self.fleet_direction = 1

    def increase_speed(self):
        """Increase speed settings."""
        self.ship_speed *= self.speedup_scale
        self.bullet_speed *= self.speedup_scale
        self.alien_speed *= self.speedup_scale

        self.alien_points = int(self.alien_points * self.score_scale)










