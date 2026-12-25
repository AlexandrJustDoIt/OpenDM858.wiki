The repository's `docs` folder is the project's engineering record: how the meter works inside, what was measured to
find out, and why things were built the way they are. This page lists every note in it. They are written for developers.
To use the meter you do not need any of them.

## Measuring

How a reading comes about, and how good it is.

| Note | What it covers |
|---|---|
| [The measurement core](https://github.com/AlexandrJustDoIt/OpenDM858/blob/develop/docs/dm858-measurement.md) | What a reading is, the rates, settling, autorange, the filter, limits and statistics |
| [Accuracy](https://github.com/AlexandrJustDoIt/OpenDM858/blob/develop/docs/accuracy.md) | The data sheet's tables, when they hold, and what the meter adds to them |
| [Resolution](https://github.com/AlexandrJustDoIt/OpenDM858/blob/develop/docs/resolution.md) | How many digits each range shows at each rate, and why |
| [Reference measurements](https://github.com/AlexandrJustDoIt/OpenDM858/blob/develop/docs/dm858-reference-measurements.md) | Readings next to another multimeter |
| [Power](https://github.com/AlexandrJustDoIt/OpenDM858/blob/develop/docs/components/DCPower.md) | How the chip measures volts and amps at once, and the power functions built on that |
| [To do](https://github.com/AlexandrJustDoIt/OpenDM858/blob/develop/docs/todo.md) | What is known to be open in the measuring part |

## The measuring hardware

The chip, the relays, and what was learned from the stock software.

| Note | What it covers |
|---|---|
| [The front end, traced](https://github.com/AlexandrJustDoIt/OpenDM858/blob/develop/docs/components/FrontEnd.md) | How the jacks reach the chip: relays, shunts, divider |
| [The HY3131](https://github.com/AlexandrJustDoIt/OpenDM858/blob/develop/docs/dm858-hy3131.md) | The measuring chip, its registers, and how the stock software uses it |
| [The chip's bus](https://github.com/AlexandrJustDoIt/OpenDM858/blob/develop/docs/components/SPI.md) | Why a write's last bit could get lost, and the cure |
| [The relays' map](https://github.com/AlexandrJustDoIt/OpenDM858/blob/develop/docs/dm858-595-map.md) | Which relays each function and range sets |
| [Relays and chip, observed](https://github.com/AlexandrJustDoIt/OpenDM858/blob/develop/docs/dm858-595-hy3131-pairs-observed.md) | The pairs of settings seen on the stock software |
| [Captured sequences](https://github.com/AlexandrJustDoIt/OpenDM858/blob/develop/docs/dm858-captured-schemes.md) | What the stock software does in each mode it was watched in |
| [The stock measuring program](https://github.com/AlexandrJustDoIt/OpenDM858/blob/develop/docs/dm858-blueDamsel-re.md) | How it chooses the chip's configuration |
| [The stock application's protocols](https://github.com/AlexandrJustDoIt/OpenDM858/blob/develop/docs/dm858-protocols.md) | Keys, calculations and files, as the stock application has them |

## The computer in the meter

Processor, screen, storage and clock.

| Note | What it covers |
|---|---|
| [The kernel](https://github.com/AlexandrJustDoIt/OpenDM858/blob/develop/docs/dm858-kernel.md) | Why mainline Linux, what is on the board and what drives it, and the USB network adapters |
| [The display](https://github.com/AlexandrJustDoIt/OpenDM858/blob/develop/docs/dm858-display.md) | From the frame in memory to the panel, and the black screens |
| [The stock's display setup](https://github.com/AlexandrJustDoIt/OpenDM858/blob/develop/docs/dm858-stock-disp.md) | The values read from the stock system |
| [The panel](https://github.com/AlexandrJustDoIt/OpenDM858/blob/develop/docs/components/LCD.md) | How its colours were measured and corrected |
| [The storage](https://github.com/AlexandrJustDoIt/OpenDM858/blob/develop/docs/dm858-storage.md) | The partitions, and what is in them |
| [The clock](https://github.com/AlexandrJustDoIt/OpenDM858/blob/develop/docs/components/RTC.md) | Two clock chips, and the time from the network |
| [The processor's speed](https://github.com/AlexandrJustDoIt/OpenDM858/blob/develop/docs/components/CPUFreq.md) | Why it runs at one speed |
| [DMA](https://github.com/AlexandrJustDoIt/OpenDM858/blob/develop/docs/components/DMA.md) | Why the network and the measuring chip do without |
| [Performance](https://github.com/AlexandrJustDoIt/OpenDM858/blob/develop/docs/performance.md) | Boot time, drawing, load, temperature, memory and size, as measured |

## Starting, installing, building

From the switch to the running application.

| Note | What it covers |
|---|---|
| [The boot process](https://github.com/AlexandrJustDoIt/OpenDM858/blob/develop/docs/dm858-boot.md) | The loaders, the partitions, the installers, and what happens when the power fails |
| [Starting over USB](https://github.com/AlexandrJustDoIt/OpenDM858/blob/develop/docs/dm858-fel-from-stock.md) | Running a build from memory, step by step |
| [Building](https://github.com/AlexandrJustDoIt/OpenDM858/blob/develop/docs/dm858-build.md) | Each step of a full build, and how a release is made |

## The application

The screen, and control by programs.

| Note | What it covers |
|---|---|
| [The UI](https://github.com/AlexandrJustDoIt/OpenDM858/blob/develop/docs/ui.md) | The model, the screens, touch, the settings, the scripts, and how to add a screen |
| [SCPI](https://github.com/AlexandrJustDoIt/OpenDM858/blob/develop/docs/scpi.md) | Connecting, behaviour, and every command |
| [The project at a glance](https://github.com/AlexandrJustDoIt/OpenDM858/blob/develop/docs/dm858.md) | What works, how the code is laid out, what the stock software taught, and what is open |
| [The release notes](https://github.com/AlexandrJustDoIt/OpenDM858/blob/develop/docs/ReleasePreview.md) | The text of the current release |

## Data sheets

The makers' documents for the measuring chip, the processor, the panel, the clock chip and the temperature sensor, and
Rigol's data sheet for the meter, are in the [datasheet
folder](https://github.com/AlexandrJustDoIt/OpenDM858/tree/develop/docs/datasheet).

## Reading them

Many notes record what was found on one meter on one day. They say how it was measured, so that you can repeat it. Where
a note and the code disagree, the code is right and the note needs correcting.

**See also:** [Architecture](Architecture), [Development workflow](Development-workflow)
