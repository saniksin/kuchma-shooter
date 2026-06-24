import os
#Звук в игре не используется. В WSL2/без звуковой карты ALSA долго ищет
#устройство и тормозит запуск — отключаем аудио-драйвер заранее.
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

import pygame
from settings import Settings
from ship import Ship
import game_functions as gf
from pygame.sprite import Group
from game_stats import GameStats
from button import Button
from scoreboard import Scoreboard
from life import Live

def run_game():
    #Инициализирует игру и создает объект экрана.
    pygame.init()
    ai_settings = Settings()
    screen = pygame.display.set_mode(
        (ai_settings.screen_width, ai_settings.screen_height)) 
    pygame.display.set_caption("Yurii Kuchma | Выбор режима")
    #Меню выбора режима: три кнопки, каждая запускает свой режим.
    buttons = [
        Button(ai_settings, screen, "1. NestJS", -85, mode=1),
        Button(ai_settings, screen, "2. Долар по 80 грн", 0, mode=2),
        Button(ai_settings, screen, "3. Студенти-прогульники", 85, mode=3),
    ]
    #Cоздание экземпляра для хранения игровой статистики
    stats = GameStats(ai_settings)
    sb = Scoreboard(ai_settings, screen, stats)
    #Cоздание корабля
    ship = Ship(ai_settings, screen)
    live = Live(ai_settings, screen)
    #Cоздание группы для хранения пуль
    bullets = Group()
    aliens = Group()
    #Cоздание флота пришельцев
    gf.create_fleet(ai_settings, screen, ship, aliens)

    #Запуск основного цикла игры.
    while True:
        #Отслеживание событий клавиатуры и мыши.
        gf.check_events(ai_settings, screen, stats, sb, buttons, ship, aliens, bullets)
        if stats.game_active:
            ship.update()
            #Обновление и удаление пуль
            gf.update_bullets(ai_settings, screen, stats, sb, ship, aliens, bullets)
            #Обновление позиции пришельца
            gf.update_aliens(ai_settings, screen, stats, sb, ship, aliens, bullets)
            #При каждом проходе цикла перерисовыется экран.
            #Отображение последнего прорисованого экрана.
        gf.update_screen(ai_settings, screen, stats, sb, ship, aliens,
                              bullets, buttons, live)
        

run_game()
