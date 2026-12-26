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

В репозитории представлены **шесть файлов**: три оригинальных JSON-списка для Amnezia VPN и три дополнительных TXT-списка для Shadowrocket, маршрутизаторов и других инструментов маршрутизации.

### JSON — Amnezia VPN

| Файл | Что внутри | Кому подходит |
|---|---|---|
| [**amnezia.json**](https://github.com/MacTepYoba/amnezia-tunneling-ru/releases/download/latest/amnezia.json) | **2 607 доменных записей** российских сервисов и локальных зон (`localhost`, `lan`, `home.arpa`), включая связанные IPv4-адреса из полей `ip` и `ips` — всего 2 166 уникальных IP. Банки, платёжные системы, государственные сервисы, маркетплейсы, поиск, соцсети, транспорт, медицина, образование и служебные домены. | **Точечное раздельное туннелирование.** Пользователям Amnezia VPN, которым нужно направить известные российские сервисы напрямую, не отправляя мимо VPN весь российский адресный сегмент. Подходит для повседневного использования на ПК и смартфоне. |
| [**amnezia-ip-lite.json**](https://github.com/MacTepYoba/amnezia-tunneling-ru/releases/download/latest/amnezia-ip-lite.json) | **1 649 IPv4-префиксов (CIDR)**. Компактный набор сетей, сформированный исходным проектом для востребованных сервисов и связанной инфраструктуры. Включает подсети и отдельные IPv4-адреса в формате /32; доменов в этом списке нет. | **Android, iOS и устройства с ограниченными ресурсами.** Вариант для компактной IP-маршрутизации, особенно когда полный список создаёт слишком много маршрутов или не поддерживается клиентом. Почти в восемь раз меньше CIDR-записей, чем в Full. |
| [**amnezia-ip.json**](https://github.com/MacTepYoba/amnezia-tunneling-ru/releases/download/latest/amnezia-ip.json) | **13 129 IPv4-префиксов (CIDR)** из полной исходной базы российских сетей. Широкое покрытие адресного пространства российских провайдеров, дата-центров и интернет-инфраструктуры по данным upstream. Содержит CIDR, но не доменные имена. | **ПК, серверы, маршрутизаторы и производительные устройства**, когда важнее широкое IP-покрытие, чем точечное исключение отдельных сайтов. Для мобильных устройств рекомендуется начинать с Lite, поскольку импорт большого количества маршрутов может повышать нагрузку. |

### TXT — Shadowrocket

| Файл | Что внутри | Кому подходит |
|---|---|---|
| [**amnezia.txt**](https://github.com/MacTepYoba/amnezia-tunneling-ru/releases/download/latest/amnezia.txt) | **4 773 уникальные строки**: 2 607 доменных записей (включая локальные и служебные зоны) + 2 166 IPv4-адресов. Извлекаются все непустые значения `hostname`, `ip` и `ips` из `amnezia.json`. Один домен или IP на строку, без дубликатов. | **Shadowrocket и другие клиенты, использующие доменные и IP-списки.** Для точечных правил DIRECT/BYPASS, автоматизации, преобразования в формат правил и работы с адресными списками. Для смешанных файлов может потребоваться разделение доменов и IP по поддерживаемым клиентом типам правил. |
| [**amnezia-ip-lite.txt**](https://github.com/MacTepYoba/amnezia-tunneling-ru/releases/download/latest/amnezia-ip-lite.txt) | **1 649 уникальных IPv4 CIDR** — все префиксы из `amnezia-ip-lite.json`, без JSON-разметки. Сохраняются маски подсетей, в том числе /32. | **Shadowrocket на iPhone и iPad**, а также мобильные клиенты, маршрутизаторы и скрипты, которым нужен компактный список IP-сетей для правил прямой маршрутизации. |
| [**amnezia-ip.txt**](https://github.com/MacTepYoba/amnezia-tunneling-ru/releases/download/latest/amnezia-ip.txt) | **13 129 уникальных IPv4 CIDR** — полный набор префиксов из `amnezia-ip.json` в обычном текстовом формате. Один CIDR на строку, без доменов, заголовков и дополнительных полей. | **Shadowrocket, настольные VPN-клиенты, MikroTik, Linux-серверы и другие системы маршрутизации**, где нужна широкая IP-база и есть ресурсы для обработки большого количества правил. Для конкретного клиента проверьте поддерживаемый формат импорта и ограничения. |

> **Статистика:** указано количество записей по проверенному снимку списков от 26.12.2026. Оно не является фиксированным: актуальные списки автоматически меняются при обновлении upstream. Количество CIDR означает число префиксов, а не количество отдельных IP-адресов.

### Как выбрать список

| Задача | Рекомендуемый файл |
|---|---|
| Только известные российские сайты и сервисы напрямую в Amnezia VPN | `amnezia.json` |
| Компактные IPv4-маршруты в Amnezia VPN, в том числе на смартфоне | `amnezia-ip-lite.json` |
| Широкое IP-покрытие российских сетей в Amnezia VPN | `amnezia-ip.json` |
| Доменные и IP-данные для правил Shadowrocket | `amnezia.txt` |
| Компактный CIDR-список для Shadowrocket и других клиентов | `amnezia-ip-lite.txt` |
| Полный CIDR-список для Shadowrocket, маршрутизаторов и серверов | `amnezia-ip.txt` |

Все TXT-файлы содержат по одному значению на строку, без дубликатов, кавычек, запятых и JSON-разметки. Кодировка UTF-8 без BOM.

**Домены или IP-сети?** Доменные списки позволяют точнее выбирать сервисы, но их адреса могут изменяться и результат зависит от механизма DNS/маршрутизации клиента. CIDR-списки работают целыми диапазонами адресов, поэтому покрытие шире, но в один диапазон могут входить и другие ресурсы. Полный IP-список не гарантирует, что учтены все российские сайты или что каждый включённый адрес принадлежит российскому сервису.

> TXT-файлы представляют собой обычные адресные списки без префиксов типов правил и политик маршрутизации. Для использования в Shadowrocket выбирайте соответствующий режим работы со списком или преобразуйте его в нужный формат правил.

> На Android и iOS сначала рекомендуется попробовать компактную версию Lite. Поведение большого списка зависит от устройства, ОС и версии клиента.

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

Доменные списки содержат не только основные адреса российских сервисов, но и адреса их вспомогательной инфраструктуры: поддомены приложений, авторизации, API, статических файлов, CDN, а также локальные и служебные DNS-зоны, присутствующие в исходных данных.

Ниже — **25 групп сервисов** с пояснением назначения и реальными примерами доменов из проверенного файла `amnezia.json`. Это справочная группировка, а не официальные категории исходной базы; один сервис может относиться к нескольким группам.

| Категория | Что входит | Примеры сервисов и доменов |
|---|---|---|
| 🏦 Банки и кредитные организации | Банковские сайты, интернет-банки, кредитные организации и финансовые личные кабинеты. | Сбербанк, Т-Банк, ВТБ, Альфа-Банк, Газпромбанк, Россельхозбанк, ПСБ, Ак Барс. — `sber.ru`, `tbank.ru`, `vtb.ru`, `alfabank.ru`, `gpb.ru`, `rshb.ru`, `psbank.ru`, `akbars.ru` |
| 💳 Платежи, инвестиции и финансовые сервисы | Платёжная инфраструктура, электронные кошельки, биржевые и информационные сервисы. | НСПК, Мир, ЮMoney, Мосбиржа, Банки.ру. — `nspk.ru`, `mironline.ru`, `yoomoney.ru`, `moex.com`, `banki.ru` |
| 🏛️ Государственные и муниципальные сервисы | Федеральные и региональные порталы, налоговые сервисы, электронные документы, услуги и сведения о недвижимости. | Госуслуги, ФНС, Росреестр, портал Москвы, Правительство. — `gosuslugi.ru`, `nalog.ru`, `rosreestr.ru`, `gov.ru`, `kremlin.ru`, `mos.ru`, `mosreg.ru` |
| 🛒 Маркетплейсы и интернет-магазины | Каталоги, карточки товаров, личные кабинеты, оформление заказов, оплата и сервисы продавцов. | Wildberries, Ozon, Авито, DNS, М.Видео, Ситилинк, Lamoda. — `wildberries.ru`, `wb.ru`, `ozon.ru`, `avito.ru`, `dns-shop.ru`, `mvideo.ru`, `citilink.ru`, `lamoda.ru` |
| 🏬 Розничная торговля | Федеральные торговые сети, продуктовые магазины, программы лояльности и ассортимент. | Магнит, X5, Лента, Детский мир. — `magnit.ru`, `x5.ru`, `lenta.com`, `detmir.ru` |
| 🔎 Поиск, карты и интернет-технологии | Поисковые системы, картографические сервисы, новостные агрегаторы и сопутствующая инфраструктура. | Яндекс, 2ГИС, Дзен. — `ya.ru`, `yandex.ru`, `yandex.com`, `2gis.ru`, `2gis.com`, `dzen.ru` |
| 💬 Социальные сети, почта и сообщества | Социальные платформы, электронная почта, пользовательские профили, публикации и медиафайлы. | VK, Mail.ru, Одноклассники, Boosty. — `vk.com`, `vk.ru`, `mail.ru`, `ok.ru`, `boosty.to` |
| 🎬 Видео и онлайн-кинотеатры | Сервисы просмотра фильмов, сериалов, телеконтента и видео, включая страницы сервиса и отдельные вспомогательные домены. | Кинопоиск, Иви, Okko, Rutube, Wink, KION, START. — `kinopoisk.ru`, `ivi.ru`, `okko.tv`, `rutube.ru`, `wink.ru`, `kion.ru`, `start.ru` |
| 🎧 Музыка и электронные книги | Аудиостриминг, книги, аудиокниги, цифровой контент. | Звук, Литрес. — `zvuk.com`, `litres.ru` |
| 📰 Новости и информационные ресурсы | Новостные сайты, публикации и информационные порталы. | РИА Новости, Газета.Ru, RT. — `ria.ru`, `gazeta.ru`, `rt.com` |
| 🚆 Транспорт и путешествия | Бронирование, покупка билетов, городские транспортные сервисы и программы лояльности. | РЖД, Туту, Aviasales, Победа, транспорт Москвы. — `rzd.ru`, `rzd-bonus.ru`, `tutu.ru`, `aviasales.ru`, `aviasales.com`, `pobeda.page`, `transport.mos.ru` |
| 📦 Доставка и логистика | Почтовые услуги, отслеживание отправлений, доставка и пункты выдачи. | Почта России, СДЭК, 5Post. — `pochta.ru`, `cdek.ru`, `5post.market`, `cdek.shopping` |
| 📱 Телеком и интернет-провайдеры | Личные кабинеты операторов связи, управление услугами, оплата интернета и мобильной связи. | МТС, Билайн, МегаФон, T2, Ростелеком, Дом.ру, ТТК, Yota. — `mts.ru`, `beeline.ru`, `megafon.ru`, `t2.ru`, `tele2.ru`, `rt.ru`, `dom.ru`, `ttk.ru`, `yota.ru` |
| 🎓 Образование | Образовательные порталы, онлайн-обучение, материалы и университетские сайты. | Учи.ру, ВШЭ, Skillbox, EdU.ru. — `edu.ru`, `uchi.ru`, `hse.ru`, `skillbox.ru`, `skillbox.pro` |
| 🏥 Медицина и аптеки | Системы записи к врачу, медицинские порталы, поиск лекарств и аптечные сервисы. | ЕМИАС, ПроДокторов, ЕАПТЕКА, Аптека.ру, Мегаптека, Здравсити, СберЗдоровье. — `emias.ru`, `emias.info`, `prodoctorov.ru`, `apteka.ru`, `eapteka.ru`, `megapteka.ru`, `zdravcity.ru`, `sberhealth.ru` |
| ☁️ Хостинг и облачная инфраструктура | Панели хостинга, дата-центры, регистрация доменов, облачные платформы. | Selectel, Timeweb, Beget, REG.RU, RU-CENTER, Yandex Cloud. — `selectel.ru`, `timeweb.com`, `beget.ru`, `reg.ru`, `nic.ru`, `yandexcloud.net` |
| 🔐 Информационная безопасность | Антивирусные платформы, сайты поставщиков средств защиты и сопутствующая инфраструктура. | Лаборатория Касперского, Dr.Web. — `kaspersky.ru`, `kaspersky.com`, `drweb.ru`, `drweb.com` |
| 💼 Бизнес, корпоративные сервисы и разработка | Документооборот, сервисы для бизнеса, CRM, совместная работа и разработка. | Контур, Битрикс24, 1С-Битрикс, GitVerse. — `kontur.ru`, `bitrix24.ru`, `bitrix24.com`, `1c-bitrix.ru`, `gitverse.ru` |
| 🍕 Продукты, рестораны и доставка еды | Сайты и приложения заказа продуктов и готовой еды. | Самокат, Купер, Додо Пицца, ВкусВилл, Вкусно — и точка. — `samokat.ru`, `kuper.ru`, `dodopizza.ru`, `vkusvill.ru`, `vkusnoitochka.ru` |
| 🏠 Недвижимость и объявления | Поиск жилья, объявления и площадки недвижимости. | Циан, Авито. — `cian.ru`, `cian.site`, `avito.ru`, `ciangroup.ru` |
| 👔 Работа и трудоустройство | Поиск вакансий, размещение резюме и государственные сервисы трудоустройства. | HeadHunter, Работа России, Зарплата.ру, ВсемРабота. — `hh.ru`, `trudvsem.ru`, `zarplata.ru`, `vsemrabota.ru` |
| 🚘 Автомобильные сервисы | Автомобильные объявления, поиск и информация о транспортных средствах. | Авто.ру, Дром. — `auto.ru`, `drom.ru`, `apiauto.ru`, `rdrom.ru` |
| 🛡️ Страхование | Страховые сервисы, медицинское страхование и финансовые агрегаторы. | Ренессанс Страхование, РЕСО-Мед, Банки.ру. — `renins.ru`, `renins.com`, `reso-med.ru`, `banki.ru` |
| 🎮 Игры и игровые платформы | Магазины игр, игровые сообщества, стриминг игр и сопутствующие сайты. | VK Play, MY.GAMES, VK Play Live, iXBT.games. — `vkplay.ru`, `my.games`, `vkplay.live`, `vkplay-arena.ru`, `ixbt.games` |
| 🌐 CDN, локальные и служебные зоны | Домены статических файлов, картинок, видео, API и других вспомогательных ресурсов; локальные имена и обратные DNS-зоны. | Инфраструктура Яндекса, VK, Wildberries, Иви; localhost и локальные зоны. — `yastatic.net`, `userapi.com`, `vk-cdn.net`, `wbstatic.ru`, `ivicdn.tv`, `cdnmail.ru`, `selcdn.net`, `tildacdn.net`, `localhost`, `lan`, `local`, `home.arpa`, `10.in-addr.arpa`, `127.in-addr.arpa` |

> Примеры приведены по снимку от 26.12.2026 и могут изменяться при последующих обновлениях исходного проекта. Наличие домена не гарантирует, что включены все его поддомены, сетевые адреса или необходимые внешние ресурсы.

### 📊 Состав списков в числах

| Показатель | Значение в проверенном снимке |
|---|---:|
| Доменные записи, включая служебные и локальные зоны (`hostname`) | 2 607 |
| Записи с указанными IP-адресами | 2 251 |
| Уникальные IPv4-адреса в `ip` и `ips` | 2 166 |
| Уникальные значения в смешанном TXT-списке | 4 773 |
| IPv4 CIDR в Lite | 1 649 |
| IPv4 CIDR в Full | 13 129 |

### 🗂️ Как различаются три набора данных

- **Доменный набор (`amnezia.json` / `amnezia.txt`).** Ориентирован на конкретные сервисы. Домены берутся из поля `hostname`, связанные IP-адреса — из `ip` и `ips`. Поле `ip` часто повторяет один из адресов `ips`, поэтому при конвертации дубликаты удаляются.
- **Компактный IP-набор (`amnezia-ip-lite.json` / `amnezia-ip-lite.txt`).** Содержит готовые диапазоны IPv4 в CIDR-нотации. Предназначен для относительно компактной IP-маршрутизации.
- **Полный IP-набор (`amnezia-ip.json` / `amnezia-ip.txt`).** Содержит более широкую исходную базу IPv4-префиксов. Предназначен для сценариев, где нужно охватить больше сетей, а не только известные сервисы.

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
