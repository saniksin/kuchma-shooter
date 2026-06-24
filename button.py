import pygame.font

class Button():

    def __init__(self, ai_settins, screen, msg, y_offset=0, mode=None):
        """Инициализирует атрибуты кнопки."""
        self.screen = screen
        self.screen_rect = screen.get_rect()

        #Режим игры, который запускает эта кнопка (None — обычная кнопка).
        self.mode = mode

        #Назначение размеров и свойств кнопок.
        self.width, self.height = 460, 56
        self.button_color = (60, 60, 60)
        self.text_color = (255, 255, 255)
        self.font = pygame.font.SysFont(None, 36)

        #Построение объекта rect кнопки и выравнивание по центру экрана.
        self.rect = pygame.Rect(0, 0, self.width, self.height)
        self.rect.center = self.screen_rect.center
        #Вертикальное смещение, чтобы кнопки не накладывались.
        self.rect.centery += y_offset

        #Сообщение кнопки создается только один раз.
        self.prep_msg(msg)

    def prep_msg(self, msg):
        """Преобразует msg в прямоугольник и выравнивает текст по центру."""
        self.msg_image = self.font.render(msg,  True, self.text_color,
            self.button_color)
        self.msg_image_rect = self.msg_image.get_rect()
        self.msg_image_rect.center = self.rect.center
        
    def draw_button(self):
        #Отображение пустой кнопки и вывод сообщения.
        self.screen.fill(self.button_color, self.rect)
        self.screen.blit(self.msg_image, self.msg_image_rect)
        
