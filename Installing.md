OpenDM858 installs beside the meter's stock software, not over it. This page explains what an install changes, the
ways to do it, and how to start OpenDM858 afterwards. Most people need only the first way: a USB stick and the
meter's own updater.

> **Warning:** installing replaces the software your meter starts. The stock system and the meter's own data are
> kept, and the stock can be brought back, but the risk is yours. Read the
> [disclaimer](Safety-and-disclaimer) first.

## What an install changes

The meter's stock loader can start two systems: the stock one, and a second one in what it calls the recovery slot.
OpenDM858 goes into that second slot. Two places on the meter's storage are written, and both are backed up first:

| What is written | What it is for | Its backup |
|---|---|---|
| The recovery slot | OpenDM858 itself | on the USB stick |
| The loader | a loader that starts OpenDM858 quickly, in place of the stock one | in the meter and on the USB stick |

Nothing else is touched. The stock system, the meter's factory calibration and its licence stay where they are,
and OpenDM858 measures with that same factory calibration.

## With a USB stick, from the stock software

This needs no computer beyond one to copy a file.

1. Download `OpenDM858Update.GEL` from the newest release on the
   [releases page](https://github.com/AlexandrJustDoIt/OpenDM858/releases).
2. Copy it to the top folder of a USB stick formatted as FAT32. Leave room on the stick for the backups.
3. Plug the stick into the meter while it runs the stock software.
4. Start the stock software's own update, in its system settings, as for an update from Rigol. It finds the file on
   the stick.
5. Wait. The screen shows the progress up to 100 %, then the meter restarts by itself into OpenDM858.

**Keep what the install leaves on the stick.** These files are the way back if something goes wrong:

| On the stick | What it is |
|---|---|
| `opendm858-p10-stock-recovery.img` | what the recovery slot held before |
| `opendm858-stock-loader.img` | this meter's stock loader. A stick that already holds one keeps it, and the new one gets the date in its name. |
| `opendm858-rigol-data-backup` | a copy of the meter's factory data: its calibration, model and network identity |
| `opendm858-install.log` | what the install did, step by step |

A copy of the stock loader also stays inside the meter, where the setting that brings the stock back finds it.

### Changing what the install does

An empty file with one of these names, next to the update file on the stick, changes the install:

| File on the stick | Effect |
|---|---|
| `opendm858-stock-default.txt` | Install, but keep starting the stock software, with the stock loader. |
| `opendm858-no-flag.txt` | Install only: do not change which system starts. |
| `opendm858-no-loader.txt` | Keep the stock loader. OpenDM858 then starts more slowly. |

## From a computer, over the network

For those at home in a shell. The script `emmc-install.sh` from the release runs on the meter itself: under the
stock software through `adb`, under OpenDM858 through `ssh`. Everything it does is a dry run until `--yes` is added.

```
emmc-install.sh show                                # what is installed now
emmc-install.sh install opendm858-boot.img --yes    # OpenDM858 into the recovery slot, backed up first
emmc-install.sh loader install u-boot-sunxi-with-spl.bin --yes   # the fast loader
emmc-install.sh default us --yes                    # OpenDM858 at every power-on
emmc-install.sh default stock --yes                 # the stock at every power-on
emmc-install.sh loader restore --yes                # the stock loader back, nothing else touched
```

The release holds everything these need: `opendm858-boot.img`, `u-boot-sunxi-with-spl.bin` and `emmc-install.sh`.
The script's own header describes every command.

## Trying it without installing

OpenDM858 can run from the meter's memory alone. Nothing is installed: switching the meter off and on brings back what
was there. Only its settings stay in the meter's storage. This needs a computer with the project's tools, a USB cable to
the meter, and the meter on the network with the stock software running:

```
adb connect <meter>:55555
adb reboot efex                                    # the meter waits on USB
kernel/sunxi/fel-boot.sh                           # a build of your own
IMG=opendm858-boot.img kernel/sunxi/fel-boot.sh    # or a release, started as an installed meter starts it
```

The steps in full, with what can go wrong, are in [Launching and booting OpenDM858 over
FEL](https://github.com/AlexandrJustDoIt/OpenDM858/blob/develop/docs/dm858-fel-from-stock.md).

## Starting OpenDM858 afterwards

| Situation | What to do |
|---|---|
| Right after the USB stick install | Nothing. The meter restarts into OpenDM858 by itself. |
| The meter starts the stock software | From a computer: `adb connect <meter>:55555`, then `adb reboot recovery`. |
| OpenDM858 at every power-on | In OpenDM858's settings: *System → Starts with: OpenDM858*. |
| The stock at every power-on | In OpenDM858's settings: *System → Starts with: Stock*. |

[Choosing what boots](Choosing-what-boots) explains this choice, and the way back to the stock software.

**See also:** [First steps](First-steps), [Updating](Updating), [Choosing what boots](Choosing-what-boots)
