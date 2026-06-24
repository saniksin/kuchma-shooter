import pygame
from pygame.sprite import Sprite

class Alien(Sprite):
    """Класс представляющий одного пришельца"""

    def __init__(self, ai_settings, screen):
        """Инициализирует пришельца и задает его начальную позицию"""
        super(Alien, self).__init__()
        self.screen = screen
        self.ai_settings = ai_settings

        #Внешний вид врага зависит от выбранного режима игры.
        if ai_settings.game_mode == 2:
            self.image = self._make_dollar()
        elif ai_settings.game_mode == 3:
            self.image = self._make_student()
        else:
            #Режим 1: логотип Nest (прозрачный фон).
            raw = pygame.image.load("images/nest_logo.png").convert_alpha()
            w, h = raw.get_size()
            scale = min(64 / w, 64 / h)
            self.image = pygame.transform.smoothscale(
                raw, (int(w * scale), int(h * scale)))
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

    def _make_dollar(self):
        """Рисует врага-доллар «по 80 грн» (зелёная банкнота)."""
        size = 64
        surf = pygame.Surface((size, size), pygame.SRCALPHA)
        #Тело банкноты с рамкой.
        pygame.draw.rect(surf, (34, 139, 34), (2, 12, size - 4, size - 24),
                         border_radius=6)
        pygame.draw.rect(surf, (220, 255, 220), (2, 12, size - 4, size - 24),
                         width=2, border_radius=6)
        #Символ доллара и курс.
        font_big = pygame.font.SysFont(None, 34)
        font_small = pygame.font.SysFont(None, 20)
        dollar = font_big.render("$", True, (245, 245, 220))
        rate = font_small.render("80 грн", True, (245, 245, 220))
        surf.blit(dollar, dollar.get_rect(center=(size // 2, 26)))
        surf.blit(rate, rate.get_rect(center=(size // 2, 44)))
        return surf

    def _make_student(self):
        """Рисует врага-студента, который не ходит на пары."""
        size = 64
        surf = pygame.Surface((size, size), pygame.SRCALPHA)
        cx = size // 2
        #Голова.
        pygame.draw.circle(surf, (255, 224, 189), (cx, 38), 16)
        #Сонные глаза (прогуливает же).
        pygame.draw.line(surf, (60, 40, 30), (cx - 9, 36), (cx - 3, 36), 2)
        pygame.draw.line(surf, (60, 40, 30), (cx + 3, 36), (cx + 9, 36), 2)
        #Академическая шапочка (mortarboard).
        pygame.draw.rect(surf, (20, 20, 20), (cx - 9, 20, 18, 8))
        pygame.draw.polygon(surf, (20, 20, 20),
                            [(cx - 20, 18), (cx + 20, 18), (cx, 8)])
        #Кисточка.
        pygame.draw.line(surf, (255, 215, 0), (cx, 14), (cx + 18, 14), 2)
        pygame.draw.circle(surf, (255, 215, 0), (cx + 18, 18), 3)
        return surf
        
        
