# Джерела та принципи відбору

Доменні списки поєднують дані з наборів, які підтримує спільнота, та офіційної документації виробників. Наявність домену в списку означає, що він розглядається як можливий домен сервісу; це не означає, що кожне ім'я хоста було окремо виявлено під час реальної ігрової сесії.

## Набори доменів, які підтримує спільнота

- [V2Fly domain-list-community](https://github.com/v2fly/domain-list-community) — набори для окремих сервісів, зокрема [Steam](https://github.com/v2fly/domain-list-community/blob/master/data/steam), [Epic Games](https://github.com/v2fly/domain-list-community/blob/master/data/epicgames), [EA](https://github.com/v2fly/domain-list-community/blob/master/data/ea), [Ubisoft](https://github.com/v2fly/domain-list-community/blob/master/data/ubisoft), [GOG](https://github.com/v2fly/domain-list-community/blob/master/data/gog), [Xbox](https://github.com/v2fly/domain-list-community/blob/master/data/xbox), [PlayStation](https://github.com/v2fly/domain-list-community/blob/master/data/playstation), [Nintendo](https://github.com/v2fly/domain-list-community/blob/master/data/nintendo), [Riot](https://github.com/v2fly/domain-list-community/blob/master/data/riot), [HoYoverse](https://github.com/v2fly/domain-list-community/blob/master/data/hoyoverse), [Bethesda](https://github.com/v2fly/domain-list-community/blob/master/data/bethesda), [Gaijin](https://github.com/v2fly/domain-list-community/blob/master/data/gaijin), [Wargaming](https://github.com/v2fly/domain-list-community/blob/master/data/wargaming), [Tarkov](https://github.com/v2fly/domain-list-community/blob/master/data/escapefromtarkov), [Roblox](https://github.com/v2fly/domain-list-community/blob/master/data/roblox) і [VRChat](https://github.com/v2fly/domain-list-community/blob/master/data/vrchat).
- [MetaCubeX meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat) — актуальні дані маршрутизації та класифікація сервісів.
- [blackmatrix7 ios_rule_script](https://github.com/blackmatrix7/ios_rule_script) — додаткове джерело для звірки правил сервісів.

## Офіційні джерела виробників

- [Підтримка Steam — мережа та порти](https://help.steampowered.com/en/faqs/view/2EA8-4D75-DA21-31EB)
- [Epic Games — домени для додавання до списку дозволених](https://www.epicgames.com/help/c-36624475/c-35761596/which-domains-need-to-be-whitelisted-to-reach-the-epic-servers-a15422130)
- [Microsoft GDK — мережа розробки та Teredo](https://learn.microsoft.com/en-us/gaming/gdk/docs/gdk-dev/console-dev/dev-kits/settings/configure-dev-network)
- [Підтримка Rockstar — підключення GTA Online на ПК](https://support.rockstargames.com/articles/52C2oBx4yUOClVNK6enH8z/grand-theft-auto-online-pc-connection-troubleshooting)
- [Warframe — порти, що використовуються](https://www.warframe.com/en/portinuse) та [рекомендації щодо брандмауера](https://www.warframe.com/en/firewall)
- [Довідка EA — застосунок EA](https://help.ea.com/en/articles/platforms/how-to-use-ea-app/)
- [Підтримка Amazon Games](https://digprjsurvey.amazon.co.uk/csad/help/node/TQ1wROUN7BTxoTBbAk)
- [NVIDIA — мережеві порти GeForce NOW](https://nvidia.custhelp.com/app/answers/detail/a_id/5482/kw/displays)
- [Довідка Ubisoft — підключення](https://www.ubisoft.com/en-us/help/connectivity-and-performance)

## Сумісність із PBR

- [Документація PBR 1.2.2](https://docs.mossdef.org/pbr/1.2.2/)
- [Документація до вихідного коду PBR 1.2.2](https://github.com/mossdef-org/docs.mossdef.org/blob/main/pbr/1.2.2/README.md)

Цільове середовище — OpenWrt 25.12.6 із PBR 1.2.2-r20, fw4/nftables і dnsmasq nftset. Документація навмисно не використовує параметри, які з'явилися лише в новіших версіях PBR.

## Сумісність із Podkop

Podkop підтримує локальні та віддалені списки доменів. Для віддалених списків можна використовувати вихідний [Sing-box JSON](../../../Gaming/gaming-sing-box.json) або опублікований [SRS](https://github.com/NotMephisto/allow-domains/releases/latest/download/gaming.srs); звичайний [RAW-список](../../../Gaming/gaming-core.lst) підходить для імпорту як текстовий список.

- [Документація Podkop](https://podkop.net/docs/)
- [Параметри списків у конфігурації Podkop](https://github.com/itdoginfo/podkop/blob/main/podkop/files/etc/config/podkop)
- [Обробники локальних і віддалених списків](https://github.com/itdoginfo/podkop/blob/main/podkop/files/usr/bin/podkop#L1110-L1170)

## Принципи відбору

1. Перевага надається доменам платформ і видавців, а також кореневим доменам окремих сервісів із наборів, які підтримує спільнота.
2. Точні CDN/edge-імена хостів винесено в окремий список і підключаються за бажанням. Широкі спільні суфікси на кшталт `amazonaws.com`, `cloudfront.net`, `akamaihd.net`, `akamaized.net`, `fastly.net` та `azureedge.net` не включаються.
3. У файлах `.lst` не використовуються маски, регулярні вирази, CIDR, URL, коментарі та префікси, специфічні для окремих рушіїв правил.
4. Не слід без розбору імпортувати всі записи із загальної категорії ігор: серед них можуть бути застарілі, регіональні, рекламні або лише дотичні до ігор домени.
5. Мережеві порти зберігаються в окремому довіднику: це не доменні записи, і вони не додаються до nftset, що наповнюються через DNS.
6. Фактичне використання сервісів слід перевіряти за DNS-запитами та мережевими з'єднаннями. Динамічні ігрові кінцеві точки можуть бути відсутні в статичних наборах доменів.
