Everything you measure shows on one screen. This page goes through it from top to bottom: the row of controls, the
reading and what stands beside it, the bar graph, the tabs under it and the function keys. The same controls are on
the front panel's keys, and a touch on the screen does what a key does.

![The main screen measuring a DC voltage near 5 V: the controls on top, the reading with its specification, the bar graph, the trend and the function keys](images/main-screen.png)

## The top row

From left to right:

- ***RUN*** shows that the meter is measuring. A tap holds the reading on show, and the button reads *HOLD*; another
  tap measures again.
- ***SINGLE*** takes one reading and holds it.
- **The range.** *AUTO* lets the meter pick the range that fits the input. A tap opens the ranges of the function
  in use: pick one to stay on it, or *AUTO* to hand the choice back.
- **The rate:** *SLOW*, *MEDIUM* or *FAST*. A slower rate measures longer for each reading, so the value is
  steadier and shows more digits. The meter starts at *MEDIUM*.
- **In the middle,** small signs for what is connected (the network, a USB stick), and a short bar: the handle of
  the curtain. Pull it down, or tap it, for the switches and status you reach for often.
- ***REL*** makes the reading on show the zero: from then on the meter shows the difference from it. A second tap
  switches it off.
- ***MATH*** opens a list of what the read-out can show in place of the plain reading: decibels (*DB*, *DBM*), or
  the lowest, highest or average reading so far (*MIN*, *MAX*, *AVERAGE*). *NONE* returns to the plain reading.
- **The last button** opens the settings.

![The ranges of DC volts in a list under the range button, AUTO chosen](images/main-range-list.png)

![MATH's list under its button: NONE, DB, DBM, MIN, MAX, AVERAGE](images/main-math-list.png)

## The reading

The value stands in large digits with its unit, always in the same place: its digits do not jump about as the
value changes. How many digits it shows follows the range and the rate.

To its left the meter says how far the reading can be trusted. In the picture above:

| Line | Meaning |
|---|---|
| ± 2.9 mV | The specification: the Rigol data sheet allows this reading to be off by this much. |
| 0.03 % + 0.004 % | What it is made of: a share of the reading plus a share of the range. |
| + 1 count | An allowance of OpenDM858's own at *MEDIUM* and *FAST*, which the data sheet does not cover. |
| 1 year | The data sheet's figures hold for a year after calibration. |

The figure holds in a room of 18 to 28 °C; the meter cannot check that for you.

When the specification cannot hold, a word in the warning colour takes its place and says why:

| Word | Why there is no figure |
|---|---|
| *Warming up* | The meter was switched on a short while ago and its inside is still warming. |
| *Settling* | A DC volts range from 10 V up was just switched to; for about two seconds a trace of the last input may remain. |
| *Uncalibrated* | The meter has no calibration for this range. |
| *Beyond calibration* | The reading lies past the points the range was calibrated at. |
| *Overload* | The input is more than the range takes. |
| *No spec* | The data sheet gives no figure for this reading, for example a very small AC voltage. |

At the foot of the card stands what belongs to the function in use:

- **DC volts:** the input's resistance in effect, as *Input* with its value. Over it, *Peaks over range* warns
  that the input swings further than the range takes, though its average fits.
- **Resistance:** *4W*, lit while the meter measures with four wires. A tap switches between two and four.
- **DC power:** *SENSE*, lit while the volts are read at the load itself.
- **Decibels:** *SET 0 dB* makes the level on show the reference.
- **Frequency and period:** one is the reading and the other stands beside it. A tap on it swaps them.

## The bar graph

Under the value a bar follows the input continuously, faster than the digits, from zero to the end of the range.
It turns red when the input overloads the range, and the limits of a limit test show on it as lines. It can be
switched off in the settings (*Display → Bar graph*); the tabs under the reading then get its room.

## The tabs under the reading

One of these shows at a time:

- ***Trend*:** the readings over time, with their average, spread, highest and lowest.
- ***Histogram*:** how often each value came.
- ***Statistics*:** the same readings in figures.
- ***Limits*:** the limit test, which judges every reading against a low and a high limit.
- ***2nd*:** a second measurement on the same input (below).

The power functions add *Energy*, and the sensor function adds *Sensor*. At the right of the tabs the meter says how
many readings it holds and over what time. *CLEAR* starts them again from none.

## The function keys

The bottom row picks what the meter measures. The key of the function in use is lit.

| Key | Measures |
|---|---|
| *DCV*, *ACV* | DC and AC voltage |
| *DCI*, *ACI* | DC and AC current |
| *DCW*, *ACW* | DC and AC power |
| *RES* | resistance, with two wires or four |
| *CAP* | capacitance |
| *CONT* | continuity, with a beep |
| *DIODE* | a diode's forward voltage |
| *FREQ* | frequency, or period |
| *SENSOR* | temperature, or a sensor of your own |

## A second measurement

The *2nd* tab measures a second function on the same input, beside the main one: here an AC voltage and, in the
tab, its frequency. The button at its left picks the second function, and *SWAP* exchanges the two. While a second
measurement runs, its tab carries a dot.

![An AC voltage of 50 V as the reading, and in the 2nd tab its frequency, 50 Hz, with its own trend](images/main-second.png)

## When there is no number

A reading the meter cannot stand behind is not shown as a number. On an overload the value reads OL, the bar turns
red, and the word beside it says why. Pick a higher range, or *AUTO*.

![An overload: 1 V on the 100 mV range reads OL in red, with Overload beside it and the bar red](images/main-overload.png)
