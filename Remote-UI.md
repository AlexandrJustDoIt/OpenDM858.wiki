The meter shows its screen in a web browser, on a computer or a phone, exactly as it is on the panel. Anyone on the
network can watch. If you allow it on the meter, the browser can also use the meter, as if touching its screen.

## Opening the page

Type the meter's address into a browser:

```
http://<meter>/
```

The address is in the settings under *Network*. On a phone it is quicker to scan the code: pull down the curtain on
the meter and tap *Network*.

![The meter's page in a browser: the screen, and under it the trend's readings to download, the command box and the row for updates](images/web-remote-ui.png)

## Watching

The picture follows the meter as it draws. Under it a line says how the connection does, for when something seems
slow.

**Trend as CSV** downloads the readings the trend holds, one line for each with its time, value, unit, function and
range, for a spreadsheet or a script. The same file is at `http://<meter>/trend.csv`.

## Using the meter from the browser

Switch *Remote control* on at the meter. It is a tile in the curtain, and in the settings it is under
*Network → Remote access*. It is off until you do this, and the meter remembers your choice.

![The Remote access settings: Remote control, SSH, the viewers and the meter's name on the network](images/settings-remote-access.png)

Then:

- **The mouse is a finger on the meter's screen.** Click the buttons, drag the lists, open the settings. On a phone
  two fingers stretch and move the trend as they do on the meter.
- **The meter's own screen keeps working.** What one does, the other shows. While a browser is in control the
  curtain says so, and *TAKE BACK* there ends it.
- **The files of the USB stick** in the meter can be opened folder by folder and downloaded.
- **Upload & install** sends the meter an update: see [Updating](Updating#from-a-web-browser).
- **The command box and the buttons above it** run the project's test commands. They are useful for developers; the
  ones that set an input work only on a simulated meter.

## Who may do what

There is no password, so everyone on your network can watch, and with *Remote control* on everyone can use the meter
from the page. Switch it off when you do not need it: the page then shows the screen and nothing more, and the meter
refuses touches, commands, updates and the stick's files. [Network](Network#who-can-reach-the-meter) lists everything
that can be switched.

**See also:** [Network](Network), [Updating](Updating)
