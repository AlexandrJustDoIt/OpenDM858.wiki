Find what you see in the headings below. If nothing here helps, the last section says how to collect what somebody needs
to help you.

## The meter does not start as expected

**It starts the stock software.** OpenDM858 is probably still installed. See
[Going back to OpenDM858](Choosing-what-boots#going-back-to-opendm858).

**It keeps starting OpenDM858, and *Starts with: Stock* is refused.** The meter has not found a good copy of the stock
software's loader. Put in the USB stick you installed from, which holds one, and try again. Without that stick see
[Choosing what boots](Choosing-what-boots#going-back-to-the-stock-software).

**It shows nothing, and its page does not open in a browser either.** Switch it off, wait ten seconds and switch it on.
If that changes nothing, and the power failed during an update, connect the meter to a Linux computer by USB and run
`lsusb` there. If the list has a device `1f3a:efe8`, the computer can start the meter. If not, only the serial console
inside the case is left. See [If the power fails during an update](Updating#if-the-power-fails-during-an-update).

## The screen is dark

**Touch it once.** With *Dim when idle* on, the screen darkens after a while, and the first touch only wakes it.

**The backlight is on but there is no picture.** This is a known fault that is being looked into. The meter goes on
measuring behind it. Press the power key twice: the first press opens the power menu, and the second shuts the meter
down. Then switch it on again. If it happens to you, please [report it](#reporting-a-problem), and say what the meter
was doing.

## A touch or a button does nothing

- *Touch lock* is on: hold a finger on the bar in the middle of the top row for two seconds.
- The button at the top left reads *LOCAL*: a program has the meter. Tap it, or press **SHIFT**.
- A calculation of *MATH* is refused: it needs a range set by hand. See [Math](Math#dbm-and-db-levels-in-decibels).

## The reading looks wrong

| What you see | What to do |
|---|---|
| A word where the ± was | It says why there is no figure. See [The reading](The-main-screen#the-reading). |
| A voltage that wanders with the leads connected to nothing | Nothing is wrong. Open leads pick up fields from the wiring around them. Hold the tips together, and it goes to zero. |
| A current of 0 where one must flow | Check the fuse on the front panel. See [Measuring current](Measuring-current#limits-and-the-fuse). |
| Tenths of an ohm with the tips held together | The leads' own resistance. Take it out with [*REL*](Math), or use four wires. |
| A resistance that is far off or jumps | The part is still in a circuit, or has a voltage on it. Switch off and take one end out. |
| A temperature that is near but not right | The sensor's type does not match the one in the settings. See [Temperature and sensors](Temperature-and-sensors). |
| An average that does not fit the reading | It still holds readings from before. Tap *CLEAR*. |
| Everything is a little off | Let the meter warm up. Look in *Calibration* whether a value of yours is in use. |

## The network

**The meter has no address.** In the settings *Network* says what is missing. *No cable* means the socket has no
connection: try another cable and another socket on the router. Over Wi-Fi, type the password again, and stand the meter
nearer to the router for a try. After any change press *APPLY*.

**The page does not open.** Type `http://` in front of the address, as some browsers try `https://` by themselves. The
computer must be on the same network. A router's guest network often keeps its devices apart.

**The page opens, but clicks do nothing.** Switch *Remote control* on, in the curtain. See [Remote UI](Remote-UI).

**A program cannot connect.** Check *Remote programs* in *Network → Programs*, and the address. See
[Remote control with SCPI](Remote-control-with-SCPI).

## Updates and USB sticks

| The meter says | What it means |
|---|---|
| *the clock is not set yet* | It cannot check who it is talking to without the right date. Set it under *Date & time*. |
| *no connection to GitHub* | The meter has no way to the internet. An update from a USB stick works without. |
| *GitHub refused for now (too many requests) - try later* | Too many requests came from your network. Wait an hour. |
| *this is a backup, not an update* | You picked a copy the installer made. The update is `OpenDM858Update.GEL`. |
| *USB stick not readable: it needs a FAT file system* | Format the stick as FAT32 on a computer. That deletes what is on it. Large sticks often come as exFAT, which the meter does not read. |

## Reporting a problem

Problems are collected as [issues](https://github.com/AlexandrJustDoIt/OpenDM858/issues) on GitHub. Look first whether
yours is there. A good report says:

1. what you did, what you expected, and what happened;
2. the model and the version, from *About* in the settings;
3. a picture: tap *Screenshot* in the curtain, or take a photo if the screen itself is at fault;
4. the meter's log.

To get the log, run this on a computer **before you restart the meter**, as it begins again at every start:

```
ssh root@<meter> cat /tmp/opendm858.log > opendm858.log
ssh root@<meter> dmesg > kernel.log
```

Read through both files before you post them. They can hold things you may not want to make public, such as addresses in
your network or the meter's serial number.

**See also:** [Safety and disclaimer](Safety-and-disclaimer), [The main screen](The-main-screen)
