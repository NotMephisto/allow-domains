Мова: [Русский](../../README.md) · **Українська** · [English](../en/README.md)

Допоможімо провайдерам в умовах дефіциту мережевого обладнання: самостійно блокуватимемо ресурси на власних маршрутизаторах і таким чином зменшуватимемо навантаження на їхнє обладнання!

Нехай закордонні сервіси знають, що їхні ресурси нікому не потрібні й ми самі можемо їх у себе заблокувати!

Мова: [Русский](../../README.md) · **Українська** · [English](../en/README.md)

# Формати списків
- Dnsmasq nfset. Для Dnsmasq у форматі набору nftables (OpenWrt >=23.05): `nftset=/showip.net/4#inet#fw4#vpn_domains`
- Dnsmasq ipset. Для Dnsmasq у форматі ipset (OpenWrt <= 21.02): `ipset=/showip.net/vpn_domains`
- Sing-box Source. Для Sing-box версії 1.11.0 і новіших.
- Xray Dat. Спільний файл `geosite.dat`, розділений на категорії.
- Mihomo MRS. Бінарні набори правил для Mihomo (Clash Meta). Файли із суфіксом `_domain` містять домени, а `_ipcidr` — підмережі.
- ClashX: `DOMAIN-SUFFIX,showip.net`
- Mikrotik FWD: `/ip dns static add name=fast.com type=FWD...`
- Kvas. Для Kvas 1.1.8 і новіших. Просто відсортований список доменів.
- RAW. Список без змін.

Конфігурація Dnsmasq додає всі отримані під час DNS-розв'язання IP-адреси до набору `vpn-domain`. Після цього можна працювати з цим набором. А всі ці IP-адреси, звісно, можна заблокувати.

# Сервіси, категорії та країни
Для зручності блокування списки поділено на категорії, сервіси та країни.

## Категорії
- Anime
- Block
- GeoBlock
- News
- Porn
- H.O.D.C.A (Hetzner, OVH, Digital Ocean, Cloudflare, AWS + Akamai)

## Сервіси
- Cloudflare
- Discord
- HDRezka
- Meta*
- Telegram
- Tik-Tok
- Twitter
- YouTube
- Google Meet

## Ігрові сервіси
Повний перелік — у [Gaming README](Gaming/README.md).

## Країни
### Росія
Є два списки: один для користувачів у Росії, інший — для тих, хто перебуває за її межами.

#### Russia inside
Ресурси, заблоковані в Росії, зокрема закордонні сервіси, які самі блокують російські підмережі. До списку входять:
- Anime
- Block
- GeoBlock
- News
- Porn
- HDRezka
- Meta*
- Tik-Tok
- Twitter
- YouTube
- Discord (лише домени)

#### Russia outside
Списки російських ресурсів, доступних лише для російських підмереж. Призначені для людей за кордоном, яким потрібен доступ до російських сервісів.

### Україна
Список ресурсів, заблокованих в Україні. Списки беруться з https://uablacklist.net/ та https://zaborona.help/.

# Прямі посилання на списки
Усі посилання приховано в розгортних блоках — відкрийте потрібний блок, щоб побачити список.

<details>
  <summary>Gaming</summary>

- [README](Gaming/README.md)
- [RAW](https://raw.githubusercontent.com/NotMephisto/allow-domains/refs/heads/main/Gaming/gaming-core.lst)
- [RAW with CDN](https://raw.githubusercontent.com/NotMephisto/allow-domains/refs/heads/main/Gaming/gaming-extended-with-cdn.lst)
- [Dnsmasq nfset](https://raw.githubusercontent.com/NotMephisto/allow-domains/refs/heads/main/Gaming/gaming-dnsmasq-nfset.lst)
- [Dnsmasq ipset](https://raw.githubusercontent.com/NotMephisto/allow-domains/refs/heads/main/Gaming/gaming-dnsmasq-ipset.lst)
- [ClashX](https://raw.githubusercontent.com/NotMephisto/allow-domains/refs/heads/main/Gaming/gaming-clashx.lst)
- [Kvas](https://raw.githubusercontent.com/NotMephisto/allow-domains/refs/heads/main/Gaming/gaming-kvas.lst)
- [Mikrotik](https://raw.githubusercontent.com/NotMephisto/allow-domains/refs/heads/main/Gaming/gaming-mikrotik-fwd.lst)
- [Sing-box JSON](https://raw.githubusercontent.com/NotMephisto/allow-domains/refs/heads/main/Gaming/gaming-sing-box.json)
- [SRS](https://github.com/NotMephisto/allow-domains/releases/latest/download/gaming.srs)
- [MRS domain](https://github.com/NotMephisto/allow-domains/releases/latest/download/gaming_domain.mrs)
- [Xray geosite.dat](https://github.com/NotMephisto/allow-domains/releases/latest/download/geosite.dat) — geosite:gaming

</details>


Спільний файл для Xray — [geosite.dat](https://github.com/itdoginfo/allow-domains/releases/latest/download/geosite.dat).

<details>
  <summary>Russia inside</summary>

- [RAW](https://raw.githubusercontent.com/NotMephisto/allow-domains/main/Russia/inside-raw.lst)
- [Dnsmasq nfset](https://raw.githubusercontent.com/NotMephisto/allow-domains/main/Russia/inside-dnsmasq-nfset.lst)
- [Dnsmasq ipset](https://raw.githubusercontent.com/NotMephisto/allow-domains/main/Russia/inside-dnsmasq-ipset.lst)
- [ClashX](https://raw.githubusercontent.com/NotMephisto/allow-domains/main/Russia/inside-clashx.lst)
- [Kvas](https://raw.githubusercontent.com/NotMephisto/allow-domains/main/Russia/inside-kvas.lst)
- [Mikrotik](https://raw.githubusercontent.com/NotMephisto/allow-domains/refs/heads/main/Russia/inside-mikrotik-fwd.lst)
- [SRS](https://github.com/NotMephisto/allow-domains/releases/latest/download/russia_inside.srs)
- [MRS domain](https://github.com/NotMephisto/allow-domains/releases/latest/download/russia_inside_domain.mrs)
- geosite:russia-inside

</details>

<details>
  <summary>Russia Outside</summary>

- [RAW](https://raw.githubusercontent.com/NotMephisto/allow-domains/main/Russia/outside-raw.lst)
- [Dnsmasq nfset](https://raw.githubusercontent.com/NotMephisto/allow-domains/main/Russia/outside-dnsmasq-nfset.lst)
- [Dnsmasq ipset](https://raw.githubusercontent.com/NotMephisto/allow-domains/main/Russia/outside-dnsmasq-ipset.lst)
- [ClashX](https://raw.githubusercontent.com/NotMephisto/allow-domains/main/Russia/outside-clashx.lst)
- [Kvas](https://raw.githubusercontent.com/NotMephisto/allow-domains/main/Russia/outside-kvas.lst)
- [Mikrotik](https://raw.githubusercontent.com/NotMephisto/allow-domains/refs/heads/main/Russia/outside-mikrotik-fwd.lst)
- [SRS](https://github.com/NotMephisto/allow-domains/releases/latest/download/russia_outside.srs)
- [MRS domain](https://github.com/NotMephisto/allow-domains/releases/latest/download/russia_outside_domain.mrs)
- geosite:russia-outside

</details>

<details>
  <summary>Ukraine</summary>

- [Dnsmasq nfset](https://raw.githubusercontent.com/NotMephisto/allow-domains/main/Ukraine/inside-dnsmasq-nfset.lst)
- [Dnsmasq ipset](https://raw.githubusercontent.com/NotMephisto/allow-domains/main/Ukraine/inside-dnsmasq-ipset.lst)
- [ClashX](https://raw.githubusercontent.com/NotMephisto/allow-domains/main/Ukraine/inside-clashx.lst)
- [Kvas](https://raw.githubusercontent.com/NotMephisto/allow-domains/main/Ukraine/inside-kvas.lst)
- [Mikrotik](https://raw.githubusercontent.com/NotMephisto/allow-domains/refs/heads/main/Ukraine/inside-mikrotik-fwd.lst)
- [SRS](https://github.com/NotMephisto/allow-domains/releases/latest/download/ukraine_inside.srs)
- [MRS domain](https://github.com/NotMephisto/allow-domains/releases/latest/download/ukraine_inside_domain.mrs)
- geosite:ukraine

</details>

<details>
  <summary>Anime</summary>

- [RAW](https://raw.githubusercontent.com/NotMephisto/allow-domains/refs/heads/main/Categories/anime.lst)
- [SRS](https://github.com/NotMephisto/allow-domains/releases/latest/download/anime.srs)
- [MRS domain](https://github.com/NotMephisto/allow-domains/releases/latest/download/anime_domain.mrs)
- geosite:russia-inside@anime

</details>

<details>
  <summary>Block</summary>

- [RAW](https://raw.githubusercontent.com/NotMephisto/allow-domains/refs/heads/main/Categories/block.lst)
- [SRS](https://github.com/NotMephisto/allow-domains/releases/latest/download/block.srs)
- [MRS domain](https://github.com/NotMephisto/allow-domains/releases/latest/download/block_domain.mrs)
- geosite:russia-inside@block

</details>

<details>
  <summary>GeoBlock</summary>

- [RAW](https://raw.githubusercontent.com/NotMephisto/allow-domains/refs/heads/main/Categories/geoblock.lst)
- [SRS](https://github.com/NotMephisto/allow-domains/releases/latest/download/geoblock.srs)
- [MRS domain](https://github.com/NotMephisto/allow-domains/releases/latest/download/geoblock_domain.mrs)
- geosite:russia-inside@geoblock

</details>

<details>
  <summary>News</summary>

- [RAW](https://raw.githubusercontent.com/NotMephisto/allow-domains/refs/heads/main/Categories/news.lst)
- [SRS](https://github.com/NotMephisto/allow-domains/releases/latest/download/news.srs)
- [MRS domain](https://github.com/NotMephisto/allow-domains/releases/latest/download/news_domain.mrs)
- geosite:russia-inside@news

</details>

<details>
  <summary>Porn</summary>

- [RAW](https://raw.githubusercontent.com/NotMephisto/allow-domains/refs/heads/main/Categories/porn.lst)
- [SRS](https://github.com/NotMephisto/allow-domains/releases/latest/download/porn.srs)
- [MRS domain](https://github.com/NotMephisto/allow-domains/releases/latest/download/porn_domain.mrs)
- geosite:russia-inside@porn

</details>

<details>
  <summary>H.O.D.C.A (Hetzner, OVH, DO, Cloudflare, AWS)</summary>

- [RAW](https://raw.githubusercontent.com/NotMephisto/allow-domains/refs/heads/main/Categories/hodca.lst)
- [SRS](https://github.com/NotMephisto/allow-domains/releases/latest/download/hodca.srs)
- [MRS domain](https://github.com/NotMephisto/allow-domains/releases/latest/download/hodca_domain.mrs)
- geosite:russia-inside@hodca

</details>

<details>
  <summary>Cloudflare</summary>

- [Subnets](https://raw.githubusercontent.com/NotMephisto/allow-domains/refs/heads/main/Subnets/IPv4/cloudflare.lst)
- [SRS](https://github.com/NotMephisto/allow-domains/releases/latest/download/cloudflare.srs)
- [MRS domain](https://github.com/NotMephisto/allow-domains/releases/latest/download/cloudflare_domain.mrs)
- [MRS ipcidr](https://github.com/NotMephisto/allow-domains/releases/latest/download/cloudflare_ipcidr.mrs)

</details>

<details>
  <summary>Discord</summary>

- [RAW](https://raw.githubusercontent.com/NotMephisto/allow-domains/refs/heads/main/Services/discord.lst)
- [Subnets](https://raw.githubusercontent.com/NotMephisto/allow-domains/refs/heads/main/Subnets/IPv4/discord.lst)
- [SRS](https://github.com/NotMephisto/allow-domains/releases/latest/download/discord.srs)
- [MRS domain](https://github.com/NotMephisto/allow-domains/releases/latest/download/discord_domain.mrs)
- [MRS ipcidr](https://github.com/NotMephisto/allow-domains/releases/latest/download/discord_ipcidr.mrs)

</details>

<details>
  <summary>HDRezka</summary>

- [RAW](https://raw.githubusercontent.com/NotMephisto/allow-domains/refs/heads/main/Services/hdrezka.lst)
- [SRS](https://github.com/NotMephisto/allow-domains/releases/latest/download/hdrezka.srs)
- [MRS domain](https://github.com/NotMephisto/allow-domains/releases/latest/download/hdrezka_domain.mrs)
- geosite:russia-inside@hdrezka

</details>

<details>
  <summary>Meta*</summary>

- [RAW](https://raw.githubusercontent.com/NotMephisto/allow-domains/refs/heads/main/Services/meta.lst)
- [SRS](https://github.com/NotMephisto/allow-domains/releases/latest/download/meta.srs)
- [Subnets](https://raw.githubusercontent.com/NotMephisto/allow-domains/refs/heads/main/Subnets/IPv4/meta.lst)
- [MRS domain](https://github.com/NotMephisto/allow-domains/releases/latest/download/meta_domain.mrs)
- [MRS ipcidr](https://github.com/NotMephisto/allow-domains/releases/latest/download/meta_ipcidr.mrs)
- geosite:russia-inside@meta

</details>

<details>
  <summary>Telegram</summary>

- [RAW](https://raw.githubusercontent.com/NotMephisto/allow-domains/refs/heads/main/Services/telegram.lst)
- [SRS](https://github.com/NotMephisto/allow-domains/releases/latest/download/telegram.srs)
- [Subnets](https://raw.githubusercontent.com/NotMephisto/allow-domains/refs/heads/main/Subnets/IPv4/telegram.lst)
- [MRS domain](https://github.com/NotMephisto/allow-domains/releases/latest/download/telegram_domain.mrs)
- [MRS ipcidr](https://github.com/NotMephisto/allow-domains/releases/latest/download/telegram_ipcidr.mrs)

</details>

<details>
  <summary>Tik-Tok</summary>

- [RAW](https://raw.githubusercontent.com/NotMephisto/allow-domains/refs/heads/main/Services/tiktok.lst)
- [SRS](https://github.com/NotMephisto/allow-domains/releases/latest/download/tiktok.srs)
- [MRS domain](https://github.com/NotMephisto/allow-domains/releases/latest/download/tiktok_domain.mrs)
- geosite:russia-inside@tiktok

</details>

<details>
  <summary>Twitter</summary>

- [RAW](https://raw.githubusercontent.com/NotMephisto/allow-domains/refs/heads/main/Services/twitter.lst)
- [SRS](https://github.com/NotMephisto/allow-domains/releases/latest/download/twitter.srs)
- [Subnets](https://raw.githubusercontent.com/NotMephisto/allow-domains/refs/heads/main/Subnets/IPv4/twitter.lst)
- [MRS domain](https://github.com/NotMephisto/allow-domains/releases/latest/download/twitter_domain.mrs)
- [MRS ipcidr](https://github.com/NotMephisto/allow-domains/releases/latest/download/twitter_ipcidr.mrs)
- geosite:russia-inside@twitter

</details>

<details>
  <summary>YouTube</summary>

- [RAW](https://raw.githubusercontent.com/NotMephisto/allow-domains/refs/heads/main/Services/youtube.lst)
- [SRS](https://github.com/NotMephisto/allow-domains/releases/latest/download/youtube.srs)
- [MRS domain](https://github.com/NotMephisto/allow-domains/releases/latest/download/youtube_domain.mrs)
- geosite:russia-inside@youtube

</details>

<details>
  <summary>Google Meet</summary>

- [Subnets](https://raw.githubusercontent.com/NotMephisto/allow-domains/refs/heads/main/Subnets/IPv4/google_meet.lst)
- [SRS](https://github.com/NotMephisto/allow-domains/releases/latest/download/google_meet.srs)
- [MRS domain](https://github.com/NotMephisto/allow-domains/releases/latest/download/google_meet_domain.mrs)
- [MRS ipcidr](https://github.com/NotMephisto/allow-domains/releases/latest/download/google_meet_ipcidr.mrs)

</details>

# Як знайти всі домени, які використовує ресурс?
https://itdog.info/analiziruem-trafik-i-opredelyaem-domeny-kotorye-ispolzuyut-sajty-i-prilozheniya/

# Ресурси, яких навмисно немає в загальних списках

1. Домени, пов'язані з Google AI, більше не входять до списку GeoBlock. Вони доступні в [окремому списку](https://github.com/itdoginfo/allow-domains/blob/main/Services/google_ai.lst). Це зроблено тому, що Google позначає багато закордонних серверів як RU.

# Як додати домени до списків?
Вітаються пропозиції щодо додавання нових доменів і видалення застарілих.

Для кожного списку створено окрему тему в Discussions. Правила оформлення наведено в першому повідомленні:
- [Росія inside](https://github.com/itdoginfo/allow-domains/discussions/75)
- [Росія outside](https://github.com/itdoginfo/allow-domains/discussions/2)

# Як заблокувати домени на власному маршрутизаторі?
1. У Podkop виберіть режим **Block**.

2. Нижче наведено приклад блокування доменів на маршрутизаторі з OpenWrt 23.05.

Потрібен dnsmasq-full. Завантажте конфігурацію до `tmp/dnsmasq.d`. Створіть ipset: пакети до IP-адрес із цього набору будуть відкидатися.

```bash
cd /tmp/ && opkg download dnsmasq-full
opkg remove dnsmasq && opkg install dnsmasq-full --cache /tmp/
cp /etc/config/dhcp /etc/config/dhcp-old && mv /etc/config/dhcp-opkg /etc/config/dhcp

cd /tmp/dnsmasq.d && wget https://raw.githubusercontent.com/itdoginfo/allow-domains/main/Russia/inside-dnsmasq-nfset.lst -O domains.conf

uci add firewall ipset
uci set firewall.@ipset[-1].name='vpn_domains'
uci set firewall.@ipset[-1].match='dst_net'
uci add firewall rule
uci set firewall.@rule[-1]=rule
uci set firewall.@rule[-1].name='block_domains'
uci set firewall.@rule[-1].src='lan'
uci set firewall.@rule[-1].dest='*'
uci set firewall.@rule[-1].proto='all'
uci set firewall.@rule[-1].ipset='vpn_domains'
uci set firewall.@rule[-1].family='ipv4'
uci set firewall.@rule[-1].target='DROP'
uci commit

service firewall restart && service dnsmasq restart
```

# Чи можна додати інші формати та країни?
Так, це вітається. Для цього створіть issue.

## Щоб додати нову країну, потрібно вказати
- Назву країни.
- Список заблокованих ресурсів. Кількість ресурсів не обмежена: їх може бути 5, 100 або більше; список можна поповнювати з часом.
- Інформацію про наявні проєкти, які вже підтримують такі списки.

## Щоб додати новий формат, потрібно вказати
- Назву формату та приклад оформлення доменів у цьому форматі.
- Як можна використовувати формат, із прикладом (застосунок або конфігурація).
- Чи можна перевіряти список і, якщо так, то як. Це допоможе підтримувати робочі конфігурації для користувачів.

*Meta визнано екстремістською та терористичною організацією в Росії.*

# Розробка

```bash
nix-shell

python3 get-subnets.py

python3 convert.py
```

---

[Telegram-канал з оновленнями](https://t.me/itdoginfo)
