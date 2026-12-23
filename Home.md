OpenDM858 is free, open software for the **Rigol DM858** 5.5-digit bench multimeter. It replaces the meter's Android
system and its closed measurement app with Linux and a small program that runs the meter directly. It installs next
to the stock software, which stays on the meter untouched and can be started again at any time.

This wiki is the manual: how to install OpenDM858, how to measure with it, and how to reach the meter from a
computer.

![The meter's screen: a DC voltage with its specification, the bar graph, and a minute of trend with its statistics](images/main-screen.png)

## What it does

- **Every function of the meter:** DC and AC volts, DC and AC current, 2-wire and 4-wire resistance, capacitance,
  continuity, the diode test, frequency and period, and temperature from thermocouples, RTDs, thermistors and a
  1N4148 diode.
- **DC and AC power**, which the stock software does not have: volts and amps measured together, the watts beside
  them, and the energy summed over time.
- **Sensors of your own:** any sensor that gives a voltage, a current, a resistance or a frequency reads in its own
  unit, through a curve made from points you measure or type.
- **A screen made for a bench:** the value with the specification the data sheet gives it, a bar graph, and under
  them the trend, a histogram, the statistics and a limit test.
- **The meter on the network:** its screen in a web browser, remote control by programs over SCPI, and updates it
  finds by itself.

## Supported models

| Model | Current |
|---|---|
| Rigol DM858 | up to 10 A |
| Rigol DM858E | up to 3 A |

The meter reads its model from its own factory data, as the stock software does.

## The manual

**Getting started**

- [Installing](Installing): the ways to put OpenDM858 on the meter, and what is backed up first.
- [First steps](First-steps): a first measurement, the touch screen, the front panel's keys, switching off.
- [Updating](Updating): over the network, from a USB stick, from a browser.
- [Choosing what boots](Choosing-what-boots): OpenDM858 or the stock software, and the way back to either.

**Measuring**

- [The main screen](The-main-screen): the reading, what stands beside it, and the controls around it.
- [Measurement functions](Measurement-functions): every function: its leads, its ranges, what to watch for.
- [Measuring current](Measuring-current): the meter in the circuit, and the fuse.
- [Measuring power](Measuring-power): watts, the volts at the load, energy over time.
- [Temperature and sensors](Temperature-and-sensors): thermocouples, RTDs, thermistors.
- [User sensors](User-sensors): pressure, humidity or anything else, in its own unit.

**Working with readings**

- [Trend, histogram and statistics](Trend-histogram-and-statistics): the readings over time, by value and in figures.
- [Limit test](Limit-test): PASS or FAIL for part after part.
- [Math](Math): the difference from a reference, decibels, highest and lowest.
- [Files and logging](Files-and-logging): every reading in a file, pictures of the screen.

**The meter**

- [The curtain](The-curtain): switches, status and messages.
- [Settings](Settings): every section, and typing a value.
- [Calibration](Calibration): what the meter reads by, and points of your own.
- [Accuracy and resolution](Accuracy-and-resolution): what the figure with the ± means.

**Network and remote**

- [Network](Network): a cable, Wi-Fi, and who can reach the meter.
- [Remote UI](Remote-UI): the meter's screen in a web browser.
- [Remote control with SCPI](Remote-control-with-SCPI): the meter driven by a program.

**Help**

- [Troubleshooting](Troubleshooting): what to do when something is not as it should be.
- [Safety and disclaimer](Safety-and-disclaimer): the instrument's limits, and what is not promised.

**Developers**

- [Building from source](Building-from-source): the application, the kernel and the update file.
- [Development workflow](Development-workflow): tests, trying a build, sending a change.
- [Architecture](Architecture): the parts, and the way of a reading.
- [Engineering notes](Engineering-notes): every note in the repository's `docs`.
- [Maintaining the documentation](Maintaining-the-documentation): how this manual is kept right.

The manual describes OpenDM858 as it is being developed. If your meter lacks something described here, it comes with
an update, now or with the next release.

## The state of the project

OpenDM858 is experimental. It measures with the meter's own factory calibration and has been checked against a
calibrated reference, but it is not a calibrated instrument and nothing here is a claim about its accuracy. What has
been verified, and what is still open, is listed in the
[repository's status](https://github.com/AlexandrJustDoIt/OpenDM858/blob/develop/README.md#status). Read the
[disclaimer](Safety-and-disclaimer) before installing.

## Getting it, and getting help

- **Releases:** the files to install are on the
  [releases page](https://github.com/AlexandrJustDoIt/OpenDM858/releases).
- **Problems and ideas:** open an [issue](https://github.com/AlexandrJustDoIt/OpenDM858/issues).
- **The source,** and the engineering notes behind it: the
  [repository](https://github.com/AlexandrJustDoIt/OpenDM858).
