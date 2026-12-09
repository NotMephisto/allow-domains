# Источники и принципы отбора

Доменные списки объединяют данные из поддерживаемых сообществом наборов и официальной документации производителей. Наличие домена в списке означает, что он рассматривается как возможный домен сервиса; это не означает, что каждое имя хоста было отдельно обнаружено во время реальной игровой сессии.

## Поддерживаемые сообществом наборы доменов

- [V2Fly domain-list-community](https://github.com/v2fly/domain-list-community) — наборы для отдельных сервисов, включая [Steam](https://github.com/v2fly/domain-list-community/blob/master/data/steam), [Epic Games](https://github.com/v2fly/domain-list-community/blob/master/data/epicgames), [EA](https://github.com/v2fly/domain-list-community/blob/master/data/ea), [Ubisoft](https://github.com/v2fly/domain-list-community/blob/master/data/ubisoft), [GOG](https://github.com/v2fly/domain-list-community/blob/master/data/gog), [Xbox](https://github.com/v2fly/domain-list-community/blob/master/data/xbox), [PlayStation](https://github.com/v2fly/domain-list-community/blob/master/data/playstation), [Nintendo](https://github.com/v2fly/domain-list-community/blob/master/data/nintendo), [Riot](https://github.com/v2fly/domain-list-community/blob/master/data/riot), [HoYoverse](https://github.com/v2fly/domain-list-community/blob/master/data/hoyoverse), [Bethesda](https://github.com/v2fly/domain-list-community/blob/master/data/bethesda), [Gaijin](https://github.com/v2fly/domain-list-community/blob/master/data/gaijin), [Wargaming](https://github.com/v2fly/domain-list-community/blob/master/data/wargaming), [Tarkov](https://github.com/v2fly/domain-list-community/blob/master/data/escapefromtarkov), [Roblox](https://github.com/v2fly/domain-list-community/blob/master/data/roblox) и [VRChat](https://github.com/v2fly/domain-list-community/blob/master/data/vrchat).
- [MetaCubeX meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat) — поддерживаемые данные маршрутизации и классификация сервисов.
- [blackmatrix7 ios_rule_script](https://github.com/blackmatrix7/ios_rule_script) — дополнительный источник для сверки правил сервисов.

## Официальные источники производителей

- [Поддержка Steam — сеть и порты](https://help.steampowered.com/en/faqs/view/2EA8-4D75-DA21-31EB)
- [Epic Games — домены для добавления в список разрешённых](https://www.epicgames.com/help/c-36624475/c-35761596/which-domains-need-to-be-whitelisted-to-reach-the-epic-servers-a15422130)
- [Microsoft GDK — сеть разработки и Teredo](https://learn.microsoft.com/en-us/gaming/gdk/docs/gdk-dev/console-dev/dev-kits/settings/configure-dev-network)
- [Поддержка Rockstar — подключение GTA Online на ПК](https://support.rockstargames.com/articles/52C2oBx4yUOClVNK6enH8z/grand-theft-auto-online-pc-connection-troubleshooting)
- [Warframe — используемые порты](https://www.warframe.com/en/portinuse) и [рекомендации по межсетевому экрану](https://www.warframe.com/en/firewall)
- [Справка EA — приложение EA](https://help.ea.com/en/articles/platforms/how-to-use-ea-app/)
- [Поддержка Amazon Games](https://digprjsurvey.amazon.co.uk/csad/help/node/TQ1wROUN7BTxoTBbAk)
- [NVIDIA — сетевые порты GeForce NOW](https://nvidia.custhelp.com/app/answers/detail/a_id/5482/kw/displays)
- [Справка Ubisoft — подключение](https://www.ubisoft.com/en-us/help/connectivity-and-performance)

## Совместимость с PBR

- [Документация PBR 1.2.2](https://docs.mossdef.org/pbr/1.2.2/)
- [Документация к исходному коду PBR 1.2.2](https://github.com/mossdef-org/docs.mossdef.org/blob/main/pbr/1.2.2/README.md)

Целевая среда — OpenWrt 25.12.6 с PBR 1.2.2-r20, fw4/nftables и dnsmasq nftset. Документация намеренно не опирается на параметры, появившиеся только в более новых версиях PBR.

## Совместимость с Podkop

Podkop поддерживает локальные и удалённые списки доменов. Для удалённых списков можно использовать исходный [Sing-box JSON](gaming-sing-box.json) или опубликованный [SRS](https://github.com/NotMephisto/allow-domains/releases/latest/download/gaming.srs); обычный [RAW-список](gaming-core.lst) подходит для импорта как текстовый список.

- [Документация Podkop](https://podkop.net/docs/)
- [Пример параметров списков в конфигурации Podkop](https://github.com/itdoginfo/podkop/blob/main/podkop/files/etc/config/podkop)
- [Обработчик локальных и удалённых списков](https://github.com/itdoginfo/podkop/blob/main/podkop/files/usr/bin/podkop#L1110-L1170)

## Принципы отбора

1. Предпочтение отдаётся доменам платформ и издателей, а также корневым доменам отдельных сервисов из поддерживаемых сообществом списков.
2. Точные CDN/edge-имена хостов вынесены в отдельный список и подключаются по желанию. Широкие общие суффиксы вроде `amazonaws.com`, `cloudfront.net`, `akamaihd.net`, `akamaized.net`, `fastly.net` и `azureedge.net` не включаются.
3. В файлах `.lst` не используются маски, регулярные выражения, CIDR, URL, комментарии и префиксы, специфичные для отдельных движков правил.
4. Не следует без разбора импортировать все записи из общей категории игр: среди них могут быть устаревшие, региональные, рекламные или просто связанные с играми домены.
5. Сетевые порты хранятся отдельно: это не доменные записи и они не добавляются в nftset, наполняемые через DNS.
6. Фактическое использование сервисов следует проверять по DNS-запросам и сетевым подключениям. Динамические игровые конечные точки могут отсутствовать в статических наборах доменов.
