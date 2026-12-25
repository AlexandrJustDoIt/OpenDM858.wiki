OpenDM858 finds its own updates over the network and installs them when you say so. A meter without a network
updates from a USB stick or from a computer. An update replaces only OpenDM858: your settings, your calibration and
the stock software stay as they are.

## Over the network

Shortly after each start the meter asks GitHub whether there is a newer release. If there is one, it offers it:

![The update popup: the new release, when it came out and its size, the version the meter has, and the buttons LATER and DOWNLOAD](images/update-popup.png)

1. Read *What's new* on the popup's second tab, if you like.
2. Press *DOWNLOAD*. The meter fetches the update and checks that it arrived whole and unaltered.
3. The meter asks *Install this update?*. Press *Install*.
4. The meter installs it and restarts into the new version.

*LATER* puts the offer off until the next start. The release stays available under *Updates* in the settings.

The question to GitHub names the program and its version, and nothing about you or the meter.

## The Updates settings

![The Updates settings: the installed version, the release on offer, the channel, Check at start and Check now, and the USB stick](images/settings-updates.png)

- ***Channel*** says which releases you want to be offered. *Stable* has the finished releases. *RC* adds release
  candidates, and *Beta* adds early test versions too. The meter only ever offers a newer version, never an older one.
- ***Check at start*** switches the look after each start off and on.
- ***Check now*** looks at once.
- ***From the USB stick*** opens the stick's files, for the next way.

## From a USB stick

1. On a computer, download `OpenDM858Update.GEL` from the
   [releases page](https://github.com/AlexandrJustDoIt/OpenDM858/releases) and copy it to a USB stick.
2. Plug the stick into the meter.
3. In the settings open *Updates* and tap *From the USB stick*.
4. Tap the file, then *Install* in its menu.
5. The meter asks *Install this update?*. Press *Install*. It installs the update and restarts.

## From a web browser

The meter's page in a browser can send it the file, so no stick is needed.

1. On the meter switch *Remote control* on: it is in the curtain, and in the settings under
   *Network → Remote access*.
2. Open the meter's page in a browser: `http://<meter>/`, with the address from the meter's network settings.
3. At the foot of the page press **Choose file**, pick `OpenDM858Update.GEL`, then press **Upload & install**.
4. The meter asks *Install this update?* on its own screen, which the page shows too. Press *Install*.

![The meter's page in a browser: the update file chosen at its foot, and on the meter's screen the question Install this update?](images/web-update.png)

[Remote UI](Remote-UI) tells more about that page.

## From a shell

The meter accepts files through `ssh` itself, without `scp`:

```
ssh root@<meter> "cat > /tmp/OpenDM858Update.GEL" < OpenDM858Update.GEL
ssh root@<meter> 'echo install /tmp/OpenDM858Update.GEL > /tmp/opendm858-cmd'
```

The meter then asks *Install this update?* on its screen, as for the other ways.

## If the power fails during an update

**Leave the meter switched on until it has restarted by itself.** Before the new version is written, a power cut changes
nothing: the meter starts the version it had. Afterwards it starts the new one. Two moments in between are different.

**While the new version is written,** the meter holds no whole version of OpenDM858. What it does after a power cut then
depends on its loader, the first program it runs:

- With OpenDM858's own loader, which an installation normally puts in, the meter shows nothing any more when it is
  switched on. It can be reached only over the serial console inside its case. Nobody has brought a meter back that way
  yet.
- With Rigol's loader it starts the stock software. [Install OpenDM858 again](Installing) from there.

**While the first part of a new loader is written,** which takes a few thousandths of a second, a power cut leaves a
meter that shows nothing and waits for help over USB. A computer can start it with `fel-boot.sh`, as in [Trying it
without installing](Installing#trying-it-without-installing). Then run the update again.

The [boot notes](https://github.com/AlexandrJustDoIt/OpenDM858/blob/develop/docs/dm858-boot.md#updating-opendm858) have
the details of both.

**See also:** [Installing](Installing), [Choosing what boots](Choosing-what-boots), [Network](Network)
