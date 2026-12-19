# Petit-viki

Небольшое Windows-приложение для быстрого доступа к двум русскоязычным ресурсам Petit Planet:

- [Магазин Гленна](https://gameta.gg/petit-planet/ru/glenns-goods/)
- [Petit Planet Wiki](https://petitplanet.life/ru/)

Приложение написано на Python и PySide6. Сайты открываются во встроенном окне, а верхняя панель позволяет переключаться между ними, возвращаться назад, переходить вперёд и обновлять страницу.

## Запуск из исходников

```powershell
py -m venv .venv
.venv\Scripts\activate
py -m pip install -r requirements.txt
py app.py
```

## Сборка EXE

```powershell
pyinstaller --noconfirm --clean --windowed --name Petit-viki --icon assets/icon.ico --add-data "assets;assets" app.py
```

Готовый файл появится в `dist/Petit-viki.exe`. GitHub Actions автоматически собирает EXE при отправке изменений в `main` и загружает его как артефакт для проверки. Публикация релиза выполняется отдельно после вашего одобрения EXE.
