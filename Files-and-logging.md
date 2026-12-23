With a USB stick in the meter you can save every reading to a file, take pictures of the screen, and look after the
files. Without a stick, a web browser can fetch the readings too.

## The stick

Any ordinary USB stick formatted as FAT32 will do. The meter shows a sign in its top row when it has found one, and
saves everything in a folder named `OpenDM858`.

**Before you pull it out,** press *EJECT*, in the settings under *USB stick* or in the curtain. The meter then finishes
writing.

![The USB stick settings: its name, the free space, the files, and Eject](images/settings-usb.png)

## Logging readings

1. Pull down the curtain and tap *Logging*. From now on every reading goes to the stick.
2. The tile and a message in the curtain count the readings.
3. Tap *Logging* again, or *STOP* in the message, to end it.

The file is in `OpenDM858/logs`, named after the time it began. The meter can be used as usual in the meantime. If you
pick another function, the log goes on with its readings.

## What is in the file

It is a CSV file, which every spreadsheet opens. One line for each reading:

```
seq,time_s,timestamp,value,unit,function,range,status
1802,0.000000,2026-01-15T14:08:02.103Z,5.01101327E+00,V,DCV,1.00000000E+01,
1803,0.100000,2026-01-15T14:08:02.203Z,5.01399095E+00,V,DCV,1.00000000E+01,
```

| Column | What it holds |
|---|---|
| `seq` | The reading's number. A jump means that readings are missing. |
| `time_s` | Seconds since the first line. Use this one for a chart. |
| `timestamp` | The date and time by the meter's clock, with its offset from UTC. |
| `value` | The reading as measured, without *REL*. It is empty where there was no number. |
| `unit`, `function` | What was measured. |
| `range` | The range's full scale. |
| `status` | Remarks, such as `OVERLOAD`. Empty means that all was well. |

The times are only as good as the meter's clock. On a network it sets itself. Otherwise check *Date & time* in the
settings first.

## The readings the meter already has

A log starts at the moment you switch it on. To get the readings from before, open the meter's page in a browser and
press **Trend as CSV**. It gives everything the trend holds, in the same format. See [Remote UI](Remote-UI).

## Pictures of the screen

Pull down the curtain and tap *Screenshot*. The curtain closes first, so the picture shows the screen under it. It is
saved as a PNG file in `OpenDM858/screenshots`.

## The files on the stick

In the settings open *USB stick*, then *Files*:

![The stick's files: the folders logs and screenshots, with their size, their time and a menu for each](images/files.png)

- Tap a folder to open it, and *BACK* to leave it.
- Tap *Name*, *Size* or *Changed* to sort by it.
- Tap a file, or the three dots at its right, for its menu: *Rename*, *Delete*, and for an update file *Install*.
  Deleting asks for a second tap.

The meter does not open the files themselves. While *Remote control* is on, a browser can download them.

**See also:** [Trend, histogram and statistics](Trend-histogram-and-statistics), [Remote UI](Remote-UI)
