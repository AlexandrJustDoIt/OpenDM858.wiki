On a network the meter shows its screen in a browser, takes commands from programs, finds its own updates and sets
its clock. This page covers connecting it: by cable, over Wi-Fi with a USB stick, or through a USB Ethernet adapter.

> **Warning:** the meter trusts its network. Anyone on it can watch the screen, and log in through `ssh` without a
> password. Connect it to a network you trust, never directly to the internet. The switches for this are
> [below](#who-can-reach-the-meter).

## Finding the meter's address

A small sign in the top row shows when the meter is connected. Its address is in the settings under *Network*, and
in the curtain: pull it down and tap *Network*. The code there opens the meter's page on a phone.

![The curtain with the network's details: the addresses, the page's address and a code to scan](images/curtain-network.png)

On this wiki `<meter>` stands for that address.

## With a cable

Plug a network cable into the meter's socket. On most networks that is all: the router gives the meter an address by
itself. The router sees the same device as under the stock software, so the meter usually keeps the address it had.

To give the meter a fixed address:

1. In the settings open *Network*, then *Wired*.
2. Set *Addressing* to *Static*.
3. Type *Address*, *Subnet mask*, *Gateway* and *DNS server*, as whoever runs the network tells you.
4. Press *APPLY* at the foot of the page. Nothing changes until you do; *DISCARD* drops what you typed.

![The Network settings: Wired, Wi-Fi, Remote access and Programs, each with how it stands](images/settings-network.png)

## Over Wi-Fi

The meter has no Wi-Fi of its own. A USB Wi-Fi stick adds it:

1. Plug the stick into the meter's USB port.
2. In the settings open *Network*, then *Wi-Fi*, and switch *Wi-Fi* on.
3. Tap your network in the list. One that does not show its name can be typed under *Another network*.
4. Type its password under *Password*.
5. Press *APPLY*.

![The Wi-Fi page: the switch, the networks in range with their signal, and the one that is joined](images/settings-wifi.png)

The meter joins the same network again at every start. *Forget this network* removes it.

These sticks have a driver in OpenDM858:

| Stick's chip | Bands | Good to know |
|---|---|---|
| MT7921AU | 2.4 and 5 GHz, Wi-Fi 6 | the fastest of these on the meter |
| RTL8851BU | 2.4 and 5 GHz, Wi-Fi 6 | |
| RTL8821AU, RTL8811AU | 2.4 and 5 GHz | |
| RTL8188EU | 2.4 GHz | with some Wi-Fi 6 access points it joins but passes almost no data |
| RTL8188CUS, RTL8192CU | 2.4 GHz | the driver is there; not tried on the meter yet |

Use one Wi-Fi stick at a time. On a hub without its own power supply, several sticks can ask for more than the
meter's port gives. When a stick drops out again and again the meter stops Wi-Fi and says so in the curtain; take the
others off the hub and press *APPLY* to start it again.

## With a USB Ethernet adapter

Where the meter's own socket is out of reach, a USB Ethernet adapter does the same job. The meter follows the cable:
within a few seconds of plugging it in, the wired settings move to whichever socket has a cable, the meter's own
first. The adapter is a different device to your router, so the address changes with it.

Adapters with the Realtek RTL8152, RTL8153 and RTL8156 chips work, tried with an RTL8156. Drivers for the ASIX
AX88772, AX88178 and AX88179, the Davicom DM9601, the CoreChips SR9700 and for adapters that follow the USB standard
are there too, but have not been tried on the meter.

## The meter's name

Routers and browsers show the meter as its model and serial number. To call it something else, type a name into
*Name on the network* under *Network → Remote access*. Leave it empty to go back to the model and serial number.

## Who can reach the meter

All of these are under *Network* in the settings:

| What | Where | As it comes | What it allows |
|---|---|---|---|
| The page in a browser | always there | anyone may watch | seeing the screen, and downloading the trend's readings |
| *Remote control* | *Remote access* | off | using the meter from that page |
| *SSH* | *Remote access* | on | logging in to the meter's system, without a password |
| *Remote programs* | *Programs* | on | measuring and setting up the meter by program |

## Logging in

For the curious and for repairs, the meter is a small Linux computer:

```
ssh root@<meter>
```

There is no password. To close this way in, switch *SSH* off and press *APPLY*.

**See also:** [Remote UI](Remote-UI), [Updating](Updating)
