Language: [Русский](../../README.md) · [Українська](../uk/README.md) · **English**

Help internet providers cope with network equipment shortages: block resources on your own routers and help reduce the load on their equipment!

Let foreign services know that nobody needs their resources and that we can block them ourselves!

Language: [Русский](../../README.md) · [Українська](../uk/README.md) · **English**

# List formats
- Dnsmasq nfset. For Dnsmasq in nftables set format (OpenWrt >=23.05): `nftset=/showip.net/4#inet#fw4#vpn_domains`
- Dnsmasq ipset. For Dnsmasq in ipset format (OpenWrt <= 21.02): `ipset=/showip.net/vpn_domains`
- Sing-box Source. For Sing-box version 1.11.0 and newer.
- Xray Dat. A shared `geosite.dat` file split into categories.
- Mihomo MRS. Binary rule sets for Mihomo (Clash Meta). Files ending in `_domain` contain domains; `_ipcidr` files contain subnets.
- ClashX: `DOMAIN-SUFFIX,showip.net`
- Mikrotik FWD: `/ip dns static add name=fast.com type=FWD...`
- Kvas. For Kvas 1.1.8 and newer. A simply sorted domain list.
- RAW. The list as-is.

The Dnsmasq configuration adds all resolved IP addresses to the `vpn-domain` set. You can then operate on that set. Block all those IPs, of course.

# Services, categories, and countries
For convenience, lists are divided into categories, services, and countries.

## Categories
- Anime
- Block
- GeoBlock
- News
- Porn
- H.O.D.C.A (Hetzner, OVH, Digital Ocean, Cloudflare, AWS + Akamai)

## Services
- Cloudflare
- Discord
- HDRezka
- Meta*
- Telegram
- Tik-Tok
- Twitter
- YouTube
- Google Meet

## Gaming services
See the [Gaming README](Gaming/README.md) for the full list.

## Countries
### Russia
There are two lists: one for users in Russia and another for users outside the country.

#### Russia inside
Resources blocked in Russia, including foreign services that block Russian subnets themselves. It consists of:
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
- Discord (domains only)

#### Russia outside
Lists of Russian resources available only to Russian subnets, intended for people abroad who need access to Russian services.

### Ukraine
A list of resources blocked in Ukraine. The lists are sourced from https://uablacklist.net/ and https://zaborona.help/.

# Direct links to lists
All links are hidden in collapsible sections — expand the section for the list you need.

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


The combined Xray file is [geosite.dat](https://github.com/itdoginfo/allow-domains/releases/latest/download/geosite.dat).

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

# How can I find every domain used by a resource?
https://itdog.info/analiziruem-trafik-i-opredelyaem-domeny-kotorye-ispolzuyut-sajty-i-prilozheniya/

# Resources intentionally excluded from the common lists

1. Domains related to Google AI are no longer part of the GeoBlock list. They are available in a [separate list](https://github.com/itdoginfo/allow-domains/blob/main/Services/google_ai.lst). This is because Google marks many foreign servers as RU.

# How can I contribute domains to the lists?
Contributions adding new domains and removing obsolete ones are welcome.

A Discussion topic exists for each list. The contribution rules are described in the first post:
- [Russia inside](https://github.com/itdoginfo/allow-domains/discussions/75)
- [Russia outside](https://github.com/itdoginfo/allow-domains/discussions/2)

# How can I block domains on my router?
1. In Podkop, select mode **Block**.

2. Here is an example of blocking domains on a router running OpenWrt 23.05.

You need dnsmasq-full. Download the configuration to `tmp/dnsmasq.d`. Create an ipset; packets addressed to IP addresses in this ipset will be dropped.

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

# Can other formats and countries be added?
Yes, contributions are welcome. Please create an issue.

## To add a new country, provide
- The country name.
- A list of blocked resources. There is no limit on the number of resources; the list can contain 5, 100, or more entries and can be expanded over time.
- Information about any existing projects that already maintain such lists.

## To add a new format, provide
- The format name and an example of how domains should be formatted.
- How the format can be used, with an example (application or configuration).
- Whether the list can be tested and, if so, how. This helps ensure users always have a working configuration.

*Meta is recognized as an extremist and terrorist organization in Russia.*

# Development

```bash
nix-shell

python3 get-subnets.py

python3 convert.py
```

---

[Telegram channel with updates](https://t.me/itdoginfo)
