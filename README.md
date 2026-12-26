# 🇷🇺 Amnezia Tunneling RU — российские сайты в обход VPN

[![Sync upstream Amnezia lists](https://github.com/MacTepYoba/amnezia-tunneling-ru/actions/workflows/sync-upstream-lists.yml/badge.svg)](https://github.com/MacTepYoba/amnezia-tunneling-ru/actions/workflows/sync-upstream-lists.yml)
[![Latest Release](https://img.shields.io/github/v/release/MacTepYoba/amnezia-tunneling-ru?label=release)](https://github.com/MacTepYoba/amnezia-tunneling-ru/releases/tag/latest)

Автоматически обновляемые списки российских доменов, IP-адресов и подсетей для раздельного туннелирования (split tunneling).

Репозиторий представляет собой форк проекта [lib4u/amnezia-tunneling-ru](https://github.com/lib4u/amnezia-tunneling-ru), дополненный текстовыми списками для **Shadowrocket** и других инструментов, работающих со списками адресов в формате TXT.

- **JSON** — оригинальный формат для [Amnezia VPN](https://amnezia.org).
- **TXT** — списки для Shadowrocket, маршрутизаторов и других приложений, принимающих домены, IP-адреса и CIDR в текстовом виде.

## 🆕 Изменения в форке

- Добавлено автоматическое получение актуальных JSON-списков из оригинального репозитория.
- Сформированы три дополнительных списка в формате **TXT для Shadowrocket**: `amnezia.txt`, `amnezia-ip-lite.txt` и `amnezia-ip.txt`.
- JSON-файлы сохраняются без изменения исходного содержимого.
- При конвертации извлекаются домены, IP-адреса и CIDR; дубликаты удаляются.
- Обновление выполняется каждые 6 часов средствами GitHub Actions после включения соответствующего workflow.
- Все шесть файлов публикуются в репозитории и в релизе `latest`.

## 📥 Скачать

### JSON — Amnezia VPN

| Файл | Содержимое | Назначение |
|---|---|---|
| [**amnezia.json**](https://github.com/MacTepYoba/amnezia-tunneling-ru/releases/download/latest/amnezia.json) | Домены российских сервисов, локальные зоны и связанные IP-адреса | Точечное раздельное туннелирование |
| [**amnezia-ip-lite.json**](https://github.com/MacTepYoba/amnezia-tunneling-ru/releases/download/latest/amnezia-ip-lite.json) | Сокращённый список российских IPv4-подсетей | Компактный вариант, в том числе для мобильных устройств |
| [**amnezia-ip.json**](https://github.com/MacTepYoba/amnezia-tunneling-ru/releases/download/latest/amnezia-ip.json) | Полный список российских IPv4-подсетей (CIDR) | Максимальное покрытие |

### TXT — Shadowrocket

| Файл | Содержимое | Назначение |
|---|---|---|
| [**amnezia.txt**](https://github.com/MacTepYoba/amnezia-tunneling-ru/releases/download/latest/amnezia.txt) | Домены и IP-адреса | Список адресов российских сервисов |
| [**amnezia-ip-lite.txt**](https://github.com/MacTepYoba/amnezia-tunneling-ru/releases/download/latest/amnezia-ip-lite.txt) | Сокращённый список IPv4 CIDR | Компактный список сетей |
| [**amnezia-ip.txt**](https://github.com/MacTepYoba/amnezia-tunneling-ru/releases/download/latest/amnezia-ip.txt) | Полный список IPv4 CIDR | Максимальное покрытие российских сетей |

Все TXT-файлы содержат по одному значению на строку, без дубликатов, кавычек, запятых и JSON-разметки. Кодировка UTF-8 без BOM.

> TXT-файлы представляют собой обычные адресные списки без префиксов типов правил и политик маршрутизации. Для использования в Shadowrocket выбирайте соответствующий режим работы со списком или преобразуйте его в нужный формат правил.

> Количество доменов и IP-подсетей меняется при обновлениях исходных данных. При использовании на мобильных устройствах сначала попробуйте компактный вариант Lite: большой список маршрутов может повышать нагрузку или не поддерживаться конкретным клиентом.

## 🔗 Постоянные ссылки

После первого успешного запуска workflow файлы будут доступны в релизе `latest` и напрямую в ветке `main`.

### GitHub Releases — JSON

```text
https://github.com/MacTepYoba/amnezia-tunneling-ru/releases/download/latest/amnezia.json
https://github.com/MacTepYoba/amnezia-tunneling-ru/releases/download/latest/amnezia-ip-lite.json
https://github.com/MacTepYoba/amnezia-tunneling-ru/releases/download/latest/amnezia-ip.json
```

### GitHub Releases — TXT

```text
https://github.com/MacTepYoba/amnezia-tunneling-ru/releases/download/latest/amnezia.txt
https://github.com/MacTepYoba/amnezia-tunneling-ru/releases/download/latest/amnezia-ip-lite.txt
https://github.com/MacTepYoba/amnezia-tunneling-ru/releases/download/latest/amnezia-ip.txt
```

### Прямые ссылки — Raw JSON

```text
https://raw.githubusercontent.com/MacTepYoba/amnezia-tunneling-ru/main/amnezia.json
https://raw.githubusercontent.com/MacTepYoba/amnezia-tunneling-ru/main/amnezia-ip-lite.json
https://raw.githubusercontent.com/MacTepYoba/amnezia-tunneling-ru/main/amnezia-ip.json
```

### Прямые ссылки — Raw TXT

```text
https://raw.githubusercontent.com/MacTepYoba/amnezia-tunneling-ru/main/amnezia.txt
https://raw.githubusercontent.com/MacTepYoba/amnezia-tunneling-ru/main/amnezia-ip-lite.txt
https://raw.githubusercontent.com/MacTepYoba/amnezia-tunneling-ru/main/amnezia-ip.txt
```

## 🚀 Зачем это нужно?

Раздельное туннелирование позволяет маршрутизировать трафик выборочно: российские сервисы из списка могут использовать прямое подключение, а остальные ресурсы — VPN-туннель.

Это помогает:

- уменьшить число срабатываний проверок безопасности у банков и государственных сервисов;
- сократить задержку при обращении к локальным ресурсам;
- снизить расход трафика VPN-сервера;
- централизованно обновлять списки маршрутизации вместо ручного добавления доменов и подсетей.

## 📦 Что внутри

Доменные списки включают российские сервисы из различных категорий:

| Категория | Примеры |
|---|---|
| 🏦 Банки и финансы | Сбербанк, Т-Банк, ВТБ, Альфа-Банк, Газпромбанк, НСПК |
| 🏛️ Государственные сервисы | Госуслуги, ФНС, Росреестр, Мос.ру |
| 🛒 Маркетплейсы и ритейл | Wildberries, Ozon, Яндекс Маркет, Авито, DNS |
| 💻 Технологии и поиск | Яндекс, VK, Mail.ru, 2ГИС |
| 📰 Медиа и стриминг | Кинопоиск, Иви, Okko, Rutube, РБК |
| 🚂 Транспорт и путешествия | РЖД, Аэрофлот, S7, Победа, Aviasales |
| 📱 Телеком | МТС, Билайн, МегаФон, T2, Ростелеком |
| 🎓 Образование | Дневник.ру, РЭШ, Учи.ру, Stepik |
| 🏥 Медицина | ЕМИАС, Инвитро, Гемотест, ПроДокторов |
| ☁️ Хостинг и инфраструктура | Selectel, Timeweb, Beget, REG.RU |

Также в исходные данные входят служебные домены и CDN, используемые российскими сервисами.

## 🛠️ Как подключить в Amnezia VPN

1. Скачайте [**amnezia.json**](https://github.com/MacTepYoba/amnezia-tunneling-ru/releases/download/latest/amnezia.json) или подходящий IP-список.
2. Откройте Amnezia VPN.
3. Перейдите в настройки подключения.
4. Откройте раздел раздельного туннелирования сайтов.
5. Выберите режим, в котором адреса из списка **не должны использовать VPN**.
6. Импортируйте скачанный JSON-файл.

Подробная инструкция: [раздельное туннелирование Amnezia VPN](https://docs.amnezia.org/documentation/instructions/vpn-split-tunneling/).

### 👨‍👩‍👧 Для администраторов

После настройки на своём устройстве проверьте возможность экспорта подключения вместе с нужными параметрами туннелирования в используемой версии клиента. Это поможет перенести конфигурацию на другие устройства.

## 📱 Списки для Shadowrocket

В этом форке дополнительно формируются три TXT-файла для использования в Shadowrocket и других инструментах маршрутизации. Выберите список в зависимости от требуемого покрытия:

- [amnezia.txt](https://raw.githubusercontent.com/MacTepYoba/amnezia-tunneling-ru/main/amnezia.txt) — домены и IP-адреса;
- [amnezia-ip-lite.txt](https://raw.githubusercontent.com/MacTepYoba/amnezia-tunneling-ru/main/amnezia-ip-lite.txt) — компактный список подсетей;
- [amnezia-ip.txt](https://raw.githubusercontent.com/MacTepYoba/amnezia-tunneling-ru/main/amnezia-ip.txt) — полный список подсетей.

Пример формата:

```text
example.ru
192.0.2.10
198.51.100.0/24
```

Адреса в примере условные. Политики маршрутизации (например, DIRECT) и требуемые типы правил задаются в клиенте или при формировании его конфигурации.

## ⚙️ Как устроено обновление

Данные обновляются автоматически через [GitHub Actions](https://github.com/MacTepYoba/amnezia-tunneling-ru/actions).

1. Workflow [Sync upstream Amnezia lists](https://github.com/MacTepYoba/amnezia-tunneling-ru/actions/workflows/sync-upstream-lists.yml) запускается каждые 6 часов или вручную.
2. Три исходных JSON-файла извлекаются из одного актуального коммита ветки `main` оригинального проекта [lib4u/amnezia-tunneling-ru](https://github.com/lib4u/amnezia-tunneling-ru).
3. Скрипт [sync_upstream_lists.py](scripts/sync_upstream_lists.py) проверяет данные и извлекает значения из полей `hostname`, `ip` и `ips`.
4. Удаляются дубликаты и создаются соответствующие TXT-файлы, строго по одному адресу или домену на строку.
5. При изменении содержимого все шесть файлов сохраняются в основной ветке одним коммитом.
6. JSON- и TXT-файлы публикуются в [релизе latest](https://github.com/MacTepYoba/amnezia-tunneling-ru/releases/tag/latest).

Если скачивание или проверка исходных данных завершатся ошибкой, предыдущие опубликованные списки сохраняются.

Оригинальные списки собираются upstream-проектом на основе [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community) и [v2fly/geoip](https://github.com/v2fly/geoip). Этот форк не пересобирает их самостоятельно: он синхронизирует готовые JSON и создаёт дополнительные TXT.

## 📂 Структура репозитория

```text
amnezia-tunneling-ru/
├── .github/workflows/
│   └── sync-upstream-lists.yml
├── scripts/
│   └── sync_upstream_lists.py
├── amnezia.json
├── amnezia.txt
├── amnezia-ip-lite.json
├── amnezia-ip-lite.txt
├── amnezia-ip.json
├── amnezia-ip.txt
└── README.md
```

## 🤝 Как помочь проекту

- Сообщить о проблемах с TXT-конвертацией и синхронизацией: [MacTepYoba/amnezia-tunneling-ru/issues](https://github.com/MacTepYoba/amnezia-tunneling-ru/issues) (если раздел Issues включён).
- Предложить новый домен или исправление адресных данных в [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community).
- Поставить ⭐ этому репозиторию, если он оказался полезен.

## 🔗 Источники и благодарности

- [lib4u/amnezia-tunneling-ru](https://github.com/lib4u/amnezia-tunneling-ru) — оригинальный проект и источник JSON-списков.
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community) — база доменных категорий.
- [v2fly/geoip](https://github.com/v2fly/geoip) — база IP-подсетей.

---

**Ключевые слова:** Amnezia VPN, Shadowrocket, split tunneling, раздельное туннелирование, список российских доменов, IP CIDR, TXT, JSON, VPN routing, Geosite RU.
