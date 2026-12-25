A meter with OpenDM858 holds two systems: OpenDM858 and Rigol's stock software. This page shows how to choose which
one the meter starts, how to go back to the stock software, and how to return to OpenDM858 from there. Switching
never erases either of them.

## The setting

In OpenDM858 open the settings and go to *System*. *Starts with* shows what the meter starts when it is switched
on, and a tap on the other choice changes it.

![The settings' System section: Starts with, with OpenDM858 and Stock to choose from, and under it Restart and Shut down](images/settings-system.png)

- ***OpenDM858*** starts OpenDM858 at every power-on, with its own fast loader.
- ***Stock*** starts Rigol's software at every power-on, as if OpenDM858 had never been installed. OpenDM858 stays
  on the meter, unused, until you come back to it.

The choice holds until you change it, and it takes effect at the next start: press *Restart* in the same section to
go there at once.

## Going back to the stock software

1. Open *System* in the settings and tap *Stock* beside *Starts with*.
2. Tap *Restart*, then tap it again to confirm.

The meter restarts into Rigol's software.

To do this OpenDM858 puts Rigol's loader back from the copy the install kept. It looks in the meter first, then on a
USB stick, and writes nothing until it has found a good copy. If it says that it found none:

1. Look for the stick you installed from. It holds `opendm858-stock-loader.img`. Plug it in and tap *Stock* again.
2. Without that file, download `dm858-stock-loader.img` from the project's
   [restore kit](https://github.com/AlexandrJustDoIt/OpenDM858/tree/develop/utilities/restore-stock). It is Rigol's
   loader as it comes on these meters. Copy it to the top folder of a USB stick **under the name
   `opendm858-stock-loader.img`**, plug the stick in and tap *Stock* again.

The meter checks the file before it uses it, and keeps a copy for the next time.

## Going back to OpenDM858

The stock software has no setting for this, so it takes a computer on the same network, once:

1. Install `adb` on the computer. It comes with Android's platform tools.
2. Find the meter's address in the stock software's network settings.
3. Run, with that address in place of `<meter>`:

   ```
   adb connect <meter>:55555
   adb reboot recovery
   ```

The meter starts OpenDM858. To make that permanent, choose *Starts with: OpenDM858* in its settings.

A new install from a USB stick gets you there too, without a computer on the network: see [Installing](Installing).

## From a shell

The same choices can be made by script, on the meter itself, through `ssh` from OpenDM858 or `adb shell` from the
stock software. Without `--yes` each only says what it would do.

| Goal | Command |
|---|---|
| See what is installed and what starts | `emmc-install.sh show` |
| OpenDM858 at every power-on | `emmc-install.sh default us --yes` |
| The stock software at every power-on | `emmc-install.sh default stock --yes` |

The script is part of every [release](https://github.com/AlexandrJustDoIt/OpenDM858/releases).

## How it works

Two things decide what starts. The **loader** is the first program the meter runs. Rigol's loader can start either
system. OpenDM858's own is much faster, but starts only OpenDM858. The **boot flags** tell Rigol's loader which of
the two systems to start. *Starts with* sets both together, in an order that leaves a meter that starts one system
or the other even if the power fails half way. The exception is the few thousandths of a second in which the first part
of the loader is written: the meter then waits for a computer to start it over USB, as [after an interrupted
update](Updating#if-the-power-fails-during-an-update).

The details are in the
[boot notes](https://github.com/AlexandrJustDoIt/OpenDM858/blob/develop/docs/dm858-boot.md).

**See also:** [Installing](Installing), [Updating](Updating)
