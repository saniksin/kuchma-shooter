import pygame
from pygame.sprite import Sprite

class Alien(Sprite):
    """Класс представляющий одного пришельца"""

    def __init__(self, ai_settings, screen):
        """Инициализирует пришельца и задает его начальную позицию"""
        super(Alien, self).__init__()
        self.screen = screen
        self.ai_settings = ai_settings

        #Загрузка изображения пришельца (логотип Nest, прозрачный фон)
        raw = pygame.image.load("images/nest_logo.png").convert_alpha()
        w, h = raw.get_size()
        scale = min(64 / w, 64 / h)
        self.image = pygame.transform.smoothscale(raw, (int(w * scale), int(h * scale)))
        self.rect = self.image.get_rect()

        #Каждый новый пришелец появляется в верхнем левом углу экрана
        self.rect.x = self.rect.width
        self.rect.y = self.rect.height

        #Сохранение точной позиции пришельца
        self.x = float(self.rect.x)

    def check_edges(self):
        """Возвращает True если пришелец находится у края экрана"""
        screen_rect = self.screen.get_rect()
        if self.rect.right >= screen_rect.right:
            return True
        elif self.rect.left <= 0:
            return True

    def update(self):
        """Перемещает пришельца вправо"""
        self.x += (self.ai_settings.alien_speed_factor * self.ai_settings.fleet_direction)
        self.rect.x = self.x

    def blitme(self):
        """Выводит пришельца в текущем положении."""
        self.screen.blit(self.image, self.rect)
        
        
