# Saturns Launcher

Catalog and downloads for Saturns Launcher (Quest 3 / 3S, needs root). Join the Discord: https://discord.gg/WG7TmxqmqT

`games.json` is the list the launcher reads. Packs and the launcher itself are under Releases.
The launcher checks every pack against the sha256 in the list before running it.

## Credits

Saturns Menu Port changes the look and name of these menus, adds search, and points Discord links to the Saturns server. The mods are the work of their original authors.

- Launcher base and original catalog: [stripesvr/kernel-launcher](https://github.com/stripesvr/kernel-launcher)
- Gorilla Tag: Seralyth Menu and its Quest port, GPL-3.0. Full source and licence are inside the pack.
- Lethal Ape: SilentErased, Stripes, Aspen
- Scary Baboon: Stripes, Rouge, JKLModz
- Animal Company: Bunimod, downloaded from the original catalog, unchanged

## Updating

Name new packs `<game id>-<version>.zip`, then run
`python tools/build_catalog.py games.json <packs folder> <launcher apk>`,
upload the pack to a release tagged `<game id>-v<version>` and push `games.json`.
