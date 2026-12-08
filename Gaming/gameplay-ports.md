# Gameplay port reference

These documented ports are reference information only. They are **not** included in the domain lists and are not a ready-to-apply PBR policy or firewall ruleset.

| Service | Documented ports | Context |
|---|---|---|
| Steam client / gameplay | UDP 27000–27250; Steam also documents TCP/UDP ranges for client and server services | Broad Steam networking guidance; not unique to Steam traffic. |
| Steamworks P2P / voice | UDP 3478, 4379, 4380; UDP 27014–27030 | Relevant to Steamworks P2P/voice, not a universal game port profile. |
| Warframe | UDP 4950, 4955; TCP 6695–6709 | Warframe support documentation. The TCP range is not a substitute for UDP gameplay routing. |
| GTA Online / Rockstar | UDP 6672, 61455–61458 | Rockstar PC connectivity guidance. NAT/P2P behavior may require additional diagnosis. |
| Xbox GDK / Teredo | UDP 500, 3544, 4500 | Microsoft GDK development/test networking, not a universal consumer Xbox gameplay profile. |
| GeForce NOW native app | UDP 49003, 49004, 49005; TCP/UDP 49006 | NVIDIA native-app networking guidance; browser streaming may differ. |

## Why ports are separate

- PBR `dest_port` matches numeric destination ports. Vendor documentation can describe local ports, listener ports, inbound requirements, or both directions; do not translate those blindly into one outbound PBR rule.
- Routing every connection on a shared game port through WAN may affect unrelated applications.
- Dynamic servers, relay infrastructure, direct-IP sessions and P2P can fall outside domain lists.
- Domain-based routing and port-based routing solve different coverage gaps and should be tested independently.

References: [Steam networking](https://help.steampowered.com/en/faqs/view/2EA8-4D75-DA21-31EB), [Warframe ports](https://www.warframe.com/en/portinuse), [Warframe firewall guidance](https://www.warframe.com/en/firewall), [Rockstar GTA Online ports](https://support.rockstargames.com/articles/52C2oBx4yUOClVNK6enH8z/grand-theft-auto-online-pc-connection-troubleshooting), [Microsoft GDK network](https://learn.microsoft.com/en-us/gaming/gdk/docs/gdk-dev/console-dev/dev-kits/settings/configure-dev-network), [NVIDIA GeForce NOW ports](https://nvidia.custhelp.com/app/answers/detail/a_id/5482/kw/displays).
