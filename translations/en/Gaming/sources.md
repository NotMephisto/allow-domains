# Sources and curation notes

The domain lists combine maintained community datasets with official vendor documentation. A domain's presence indicates that it is a candidate domain for a service; it does not mean that every hostname was individually observed during a live game session.

## Community-maintained domain datasets

- [V2Fly domain-list-community](https://github.com/v2fly/domain-list-community) — service datasets including [Steam](https://github.com/v2fly/domain-list-community/blob/master/data/steam), [Epic Games](https://github.com/v2fly/domain-list-community/blob/master/data/epicgames), [EA](https://github.com/v2fly/domain-list-community/blob/master/data/ea), [Ubisoft](https://github.com/v2fly/domain-list-community/blob/master/data/ubisoft), [GOG](https://github.com/v2fly/domain-list-community/blob/master/data/gog), [Xbox](https://github.com/v2fly/domain-list-community/blob/master/data/xbox), [PlayStation](https://github.com/v2fly/domain-list-community/blob/master/data/playstation), [Nintendo](https://github.com/v2fly/domain-list-community/blob/master/data/nintendo), [Riot](https://github.com/v2fly/domain-list-community/blob/master/data/riot), [HoYoverse](https://github.com/v2fly/domain-list-community/blob/master/data/hoyoverse), [Bethesda](https://github.com/v2fly/domain-list-community/blob/master/data/bethesda), [Gaijin](https://github.com/v2fly/domain-list-community/blob/master/data/gaijin), [Wargaming](https://github.com/v2fly/domain-list-community/blob/master/data/wargaming), [Tarkov](https://github.com/v2fly/domain-list-community/blob/master/data/escapefromtarkov), [Roblox](https://github.com/v2fly/domain-list-community/blob/master/data/roblox), and [VRChat](https://github.com/v2fly/domain-list-community/blob/master/data/vrchat).
- [MetaCubeX meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat) — maintained routing data and service classification.
- [blackmatrix7 ios_rule_script](https://github.com/blackmatrix7/ios_rule_script) — additional service-rule cross-checking.

## Official vendor references

- [Steam Support — networking and ports](https://help.steampowered.com/en/faqs/view/2EA8-4D75-DA21-31EB)
- [Epic Games — domains to whitelist](https://www.epicgames.com/help/c-36624475/c-35761596/which-domains-need-to-be-whitelisted-to-reach-the-epic-servers-a15422130)
- [Microsoft GDK — development network and Teredo](https://learn.microsoft.com/en-us/gaming/gdk/docs/gdk-dev/console-dev/dev-kits/settings/configure-dev-network)
- [Rockstar Support — GTA Online PC connectivity](https://support.rockstargames.com/articles/52C2oBx4yUOClVNK6enH8z/grand-theft-auto-online-pc-connection-troubleshooting)
- [Warframe — ports in use](https://www.warframe.com/en/portinuse) and [firewall guidance](https://www.warframe.com/en/firewall)
- [EA Help — EA app](https://help.ea.com/en/articles/platforms/how-to-use-ea-app/)
- [Amazon Games Support](https://digprjsurvey.amazon.co.uk/csad/help/node/TQ1wROUN7BTxoTBbAk)
- [NVIDIA — GeForce NOW network ports](https://nvidia.custhelp.com/app/answers/detail/a_id/5482/kw/displays)
- [Ubisoft Help — connectivity](https://www.ubisoft.com/en-us/help/connectivity-and-performance)

## PBR compatibility

- [PBR 1.2.2 documentation](https://docs.mossdef.org/pbr/1.2.2/)
- [PBR 1.2.2 source documentation](https://github.com/mossdef-org/docs.mossdef.org/blob/main/pbr/1.2.2/README.md)

The target environment is OpenWrt 25.12.6 with PBR 1.2.2-r20, fw4/nftables, and dnsmasq nftset. The documentation intentionally avoids options available only in newer PBR versions.

## Podkop compatibility

Podkop supports local and remote domain lists. For remote lists, use the source [Sing-box JSON](../../../Gaming/gaming-sing-box.json) or the published [SRS](https://github.com/NotMephisto/allow-domains/releases/latest/download/gaming.srs); the plain [RAW list](../../../Gaming/gaming-core.lst) can be imported as a text list.

- [Podkop documentation](https://podkop.net/docs/)
- [List options in the Podkop configuration](https://github.com/itdoginfo/podkop/blob/main/podkop/files/etc/config/podkop)
- [Local and remote list handlers](https://github.com/itdoginfo/podkop/blob/main/podkop/files/usr/bin/podkop#L1110-L1170)

## Curation decisions

1. Prefer platform- and publisher-owned domains, plus service-specific root domains found in maintained community lists.
2. Keep exact CDN/edge hostnames separate and opt-in. Broad shared suffixes such as `amazonaws.com`, `cloudfront.net`, `akamaihd.net`, `akamaized.net`, `fastly.net`, and `azureedge.net` are excluded.
3. Do not use wildcards, regular expressions, CIDRs, URLs, comments, or rule-engine-specific prefixes in `.lst` files.
4. Do not blindly import every entry from a broad games category: it may contain legacy, regional, advertising, or merely game-adjacent domains.
5. Keep transport ports in a separate reference file; they are not domain entries and are not added to DNS-populated nftsets.
6. Confirm actual service usage through DNS observations and connection diagnostics. Dynamic gameplay endpoints may not be discoverable through static domain datasets.
