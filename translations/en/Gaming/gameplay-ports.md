# Gameplay port reference

The ports listed here are provided for reference only. They are **not included** in the domain lists and do not constitute a ready-to-use PBR policy or firewall ruleset.

| Service | Documented ports | Context |
|---|---|---|
| Steam client / gameplay | UDP 27000–27250; Steam also documents TCP/UDP ranges for client and server services | General Steam networking guidance; these ports are not exclusive to Steam traffic. |
| Steamworks P2P / voice | UDP 3478, 4379, 4380; UDP 27014–27030 | Applies to Steamworks P2P/voice features, not a universal game-port profile. |
| Warframe | UDP 4950, 4955; TCP 6695–6709 | Warframe support documentation. The TCP range is not a substitute for routing gameplay UDP traffic. |
| GTA Online / Rockstar | UDP 6672, 61455–61458 | Rockstar PC connectivity guidance. Additional troubleshooting may be needed for NAT/P2P behavior. |
| Xbox GDK / Teredo | UDP 500, 3544, 4500 | Microsoft GDK development and test network requirements, not a universal profile for consumer Xbox use. |
| GeForce NOW native app | UDP 49003, 49004, 49005; TCP/UDP 49006 | NVIDIA guidance for the native app; browser streaming may use different networking. |

## Why ports are listed separately

- PBR's `dest_port` matches numeric destination ports. Vendor documentation may describe local ports, listening ports, inbound requirements, or both directions. Do not turn those into a single outbound PBR rule without checking their meaning.
- Routing every connection that uses a shared game port through WAN may affect unrelated applications.
- Dynamic servers, relay infrastructure, direct-IP sessions, and P2P traffic may not be covered by domain lists.
- Domain-based routing and port-based routing address different coverage gaps and should be tested independently.

References: [Steam networking](https://help.steampowered.com/en/faqs/view/2EA8-4D75-DA21-31EB), [Warframe ports](https://www.warframe.com/en/portinuse), [Warframe firewall guidance](https://www.warframe.com/en/firewall), [GTA Online PC connectivity](https://support.rockstargames.com/articles/52C2oBx4yUOClVNK6enH8z/grand-theft-auto-online-pc-connection-troubleshooting), [Microsoft GDK networking](https://learn.microsoft.com/en-us/gaming/gdk/docs/gdk-dev/console-dev/dev-kits/settings/configure-dev-network), [GeForce NOW ports](https://nvidia.custhelp.com/app/answers/detail/a_id/5482/kw/displays).
