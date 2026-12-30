# KnoxSilentHUD

<img src="docs/assets/KnoxSilentHUD-README.svg" alt="KnoxSilentHUD" width="128">

[![Project Zomboid — B42.23](https://img.shields.io/badge/Project%20Zomboid-B42.23-876f49)](https://store.steampowered.com/app/108600/Project_Zomboid/)
[![CI](https://github.com/Duby67/KnoxSilentHUD/actions/workflows/ci.yml/badge.svg?branch=develop)](https://github.com/Duby67/KnoxSilentHUD/actions/workflows/ci.yml)
[![MITNC-1.0](https://img.shields.io/badge/license-MITNC--1.0-7c3aed)](LICENSE)
![Steam Workshop — скоро](https://img.shields.io/badge/Steam%20Workshop-%D0%A1%D0%BA%D0%BE%D1%80%D0%BE-171a21?logo=steam&logoColor=white)

Микромод для Project Zomboid, скрывающий значок динамика над персонажами во время голосового общения.

## Задача

Убрать визуальную подсказку о том, кто говорит. Игроки будут определять собеседника по голосу, направлению звука и внешнему виду персонажа.

- Голосовой чат, рации, слышимость и пространственный звук сохраняются.
- Имена, текстовый чат, сообщения системы и остальные элементы HUD не изменяются.
- Не требуется изменять настройки VOIP или заменять файлы самой игры.

## Установка

Пробная сборка для Build 42.23.0 ещё не проверена в мультиплеере. Публикации в Steam Workshop пока нет.

1. При закрытой игре скопируйте папку [KnoxSilentHUD](mod/KnoxSilentHUD) целиком в `%USERPROFILE%\Zomboid\mods\`.
2. Убедитесь, что получился путь `mods\KnoxSilentHUD\42.23\mod.info`. Включите KnoxSilentHUD в списке модов и перезапустите игру.
3. Для отката отключите мод и полностью перезапустите игру.

## Разработка

- [Способ реализации](docs/DEVELOPMENT.md).
- [Участие в проекте](docs/CONTRIBUTING.md).
- [TODO](docs/TODO.md), [история изменений](docs/CHANGELOG.md).
- [Выпуск](docs/RELEASING.md), [безопасность](docs/SECURITY.md).

## Лицензия

[MITNC-1.0](LICENSE) применяется к собственным материалам проекта. Права на Project Zomboid и сторонние материалы остаются у их правообладателей.
