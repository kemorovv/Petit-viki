# Petit-viki

Уютный Windows-навигатор по Petit Planet: два русскоязычных ресурса доступны прямо во встроенном окне приложения.

- **Магазин Гленна** — ежедневный рынок, предметы и цены: [открыть сайт](https://gameta.gg/petit-planet/ru/glenns-goods/).
- **Petit Planet Wiki** — гайды и инструменты: [открыть сайт](https://petitplanet.life/ru/).

Переключайтесь между сайтами с верхней панели, используйте кнопки назад, вперёд и обновления. Интерфейс сочетает тёплую кремовую палитру с космическими сине-фиолетовыми оттенками.

## Превью сайтов

### Магазин Гленна

![Превью сайта «Магазин Гленна»](screenshots/glenn-market.png)

### Petit Planet Wiki

![Превью сайта Petit Planet Wiki](screenshots/petit-planet-wiki.png)

## Скачать

Windows-приложение без установки: загрузите `Petit-viki-1.0-windows.zip` в разделе [Releases](https://github.com/kemorovv/Petit-viki/releases/latest), распакуйте архив и запустите `Petit-viki.exe`.

## Запуск из исходников

```powershell
py -m venv .venv
.venv\Scripts\activate
py -m pip install -r requirements.txt
py app.py
```

## Сборка EXE

```powershell
pyinstaller --noconfirm --clean --onefile --windowed --name Petit-viki --icon assets/icon.ico --add-data "assets;assets" app.py
```

Готовый файл появится в `dist/Petit-viki.exe`. GitHub Actions собирает Windows-версию при отправке изменений в `main`.
