How OpenDM858 is put together, for somebody who wants to change it: the parts, the way of a reading from the jacks to
the screen, and what happens at switch-on. Each section names the note that goes deeper.

## The parts

The DM858 is a small computer with a measuring chip. The processor is an Allwinner A40i, with four ARM cores. The
measuring chip is a HYCON HY3131. Relays in front of it choose what of the input reaches it.

OpenDM858 replaces all the software on the processor: the loader (U-Boot), the kernel (mainline Linux with patches for
this board) and the application, which is written in Rust. There is no Android and no desktop under it. The whole system
is unpacked into memory at the start, and the application draws straight to the screen.

## The source tree

| Folder | What it holds |
|---|---|
| `src/hal` | The hardware: the measuring chip, the relays, the calibration files, the front panel's keys, and a simulated meter |
| `src/dmm` | The measuring: functions, ranges, readings, statistics, math, limits, and the SCPI language |
| `src/remote` | SCPI over the network, and how the meter is found there |
| `src/render` | A canvas of pixels, and the writer of PNG files |
| `src/meter` | The application: the screens, the settings, the files, updates, and the page in a browser |
| `kernel/sunxi` | The kernel, the loader, the system in memory, and the installers |
| `utilities` | Tools beside the firmware: `restore-stock`, the kit that brings the stock software's loader back |
| `docs` | The [engineering notes](Engineering-notes) |

`src/hal` and `src/dmm` know nothing of the screen. This is what lets the same measuring code run in tests, on a
computer and on the meter.

## The way of a reading

```mermaid
flowchart TD
    J["Jacks"] --> R["Relays, divider, shunts"]
    R --> C["HY3131: converter"]
    C -->|"SPI"| H["src/hal: counts, calibration"]
    H --> D["src/dmm: one reading"]
    D --> M["Memory of readings"]
    M --> S["Screen"]
    M --> W["Browser"]
    M --> P["Programs, by SCPI"]
    M --> F["Log on a USB stick"]
```

1. For the function and range in use the relays are set and the chip is given its configuration.
2. The chip converts many times a second. After a change the first conversions are dropped, until the input has settled.
3. The calibration turns each count into volts, amps or ohms.
4. The conversions of one time window, set by the rate, are combined into one reading. It carries its number, its time,
   how it was made, and flags for all that may be wrong with it.
5. A reading is never changed afterwards. It goes into the memory, and everything else reads it from there.

So the screen, a program and a log all start from the same number. *REL* and the limits are applied to what is shown,
not to what is kept.

The rules in detail are in the
[notes on the measurement core](https://github.com/AlexandrJustDoIt/OpenDM858/blob/develop/docs/dm858-measurement.md).

## The application

All that a user does becomes an **action**, whether it comes from a finger, a key, a script or a browser. One place
applies the actions to the state, and the screen is drawn from the state. The screens never change anything by
themselves.

The screens are described in Slint (`src/meter/ui/`), and drawn by the processor alone. Only the parts that changed are
drawn again. The trend and the histogram are drawn in Rust, as they change with every reading.

How to add a screen or a setting is in the
[notes on the UI](https://github.com/AlexandrJustDoIt/OpenDM858/blob/develop/docs/ui.md).

## From the switch to the first reading

1. The processor's built-in program looks for a loader at a fixed place in the meter's storage.
2. If OpenDM858's loader is there, it loads the kernel and the system from the recovery slot and starts them. This is
   fast, because it skips everything else.
3. If the stock loader is there, it looks at two marks that say whether to start the recovery slot, with OpenDM858 in
   it, or the stock software.
4. If there is no valid loader, the processor waits on USB. That is also how a build is tried without installing it.

[Choosing what boots](Choosing-what-boots) shows it from the user's side, and the
[boot notes](https://github.com/AlexandrJustDoIt/OpenDM858/blob/develop/docs/dm858-boot.md) have every detail.

**See also:** [Building from source](Building-from-source), [Development workflow](Development-workflow)
