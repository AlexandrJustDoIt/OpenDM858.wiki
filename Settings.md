All the meter's settings are in one place, in sections. This page says what is in each, and how to type a value. The
last button in the top row opens them, and so do the *All settings* tile in the curtain and the Utility key.

![The Measurement section, with the list of sections at the left](images/settings-measurement.png)

The sections stand at the left. The list is longer than the screen: drag it up for *Help* and *About*. *CLOSE* returns
to the reading, and the meter measures on in the meantime. Changes hold at once and are kept, except in *Network*, where
they wait for *APPLY*.

## Measurement

| Setting | What it does |
|---|---|
| *Filter* | Averages readings to calm the value. *Auto* does so where it helps, at the *SLOW* rate. *None* shows each reading as it is. *Moving 10* and *Moving 50* average the last 10 or 50, and *Repeating 10* gives one value for every ten readings. |
| *Input impedance* | For DC volts on the 100 mV and 1 V ranges: about 10 MΩ, or more than 10 GΩ for circuits that must not be loaded. |
| *Beeps below* | The resistance under which continuity beeps. |
| *Limit test* | The same test as in the [*Limits* tab](Limit-test). |
| *dB reference*, *Reference resistance* | For [decibels](Math). |
| *Temperature* | The [sensor](Temperature-and-sensors), and the unit temperatures are shown in. |
| *Temperature checks after warm-up* | On, the meter looks at its inner temperature every five minutes, with a short pause in the readings. |
| *User sensors* | [Sensors of your own](User-sensors). |
| *Advanced* | For experts: how the converter runs, and which version of the board the meter has. Leave these alone unless you know why you change them. |

## Display

| Setting | What it does |
|---|---|
| *Brightness* | How bright the screen is. |
| *Dim when idle* | Darkens the screen after some minutes without a touch. The first touch only wakes it and presses nothing. |
| *Theme* | The colours, from dark to light, with one for high contrast and one for the night. |
| *Value font* | The look of the large digits. |
| *Bar graph* | Shows the bar under the reading, or gives its room to the tabs. |
| *Span*, *Scale* | The trend's time and its vertical scale. |

![The list of themes](images/settings-themes.png)

## The other sections

- ***Calibration*:** what the meter reads by, and measurements of your own. See [Calibration](Calibration).
- ***Sound*:** the *Beeper*, its *Tone*, and the sounds of the [limit test](Limit-test).
- ***Network*:** the cable, Wi-Fi, and who can reach the meter. See [Network](Network).
- ***Date & time*:** below.
- ***USB stick*:** the stick and its files. See [Files and logging](Files-and-logging).
- ***Updates*:** see [Updating](Updating).
- ***System*:** which software the meter [starts with](Choosing-what-boots), *Restart*, *Shut down*, and *Reset all
  settings*, which sets everything as after a new install. The network settings go too. Your calibration and your own
  sensors stay.
- ***Help*:** how to connect the leads for each function, with drawings.
- ***About*:** the model, the serial number, the version, and the hardware.

## Date and time

On a network with access to the internet the meter sets its clock by itself. *Network time* says whether it has. You
only set *Offset from UTC*, which is your time zone: `+01:00` for Central Europe in winter, `+02:00` in summer. It does
not change by itself.

Without a network tap *Date* or *Time* and pick it:

![The calendar for the date](images/settings-date.png)

*TYPE* opens a keyboard instead.

## Typing a value

![The keyboard for a value with a unit](images/keyboard-number.png)

The old value stands dim in the box until you type. The keys at the right are units: for 4.7 kΩ press 4, the point, 7
and then kΩ. Above the box stands what the field takes. *OK* keeps the value, *CANCEL* or a tap beside the keyboard
leaves it as it was.

**See also:** [The curtain](The-curtain), [The main screen](The-main-screen)
