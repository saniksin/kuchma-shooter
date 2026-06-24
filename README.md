# Yurii Kuchma | Nest JS — игра (Alien Invasion)

Игра на [pygame](https://www.pygame.org/). Зависимости и окружение управляются через [uv](https://docs.astral.sh/uv/).

## Требования

- Python >= 3.12
- [uv](https://docs.astral.sh/uv/getting-started/installation/)

## Запуск

```bash
git pull
uv sync          # создаёт .venv и ставит зависимости из uv.lock
uv run alien_invasion.py
```

## Управление

- Стрелки — движение корабля
- Пробел — стрельба
- Кнопка «Играть» / `Q` — старт / выход

Рекорд сохраняется локально в `record.txt` (в git не попадает).
