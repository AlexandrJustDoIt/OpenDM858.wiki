How far can you trust the number on the screen, and how many of its digits mean something? The meter answers the first
question beside every reading. This page explains that figure, and what the digits have to do with it.

## The figure with the ±

± 2.9 mV beside a reading of 4.990 V means: by Rigol's data sheet, the true voltage lies between 4.987 V and 4.993 V.
The figure is a limit from the data sheet, worked out for the reading on show. The meter has not measured it.

It is made of up to three parts, which stand under it:

- **a share of the reading,** such as 0.03 %: it grows with the value;
- **a share of the range,** such as 0.004 %: it is the same all over the range, so it counts most for small values;
- **some counts,** at *MEDIUM* and *FAST*: an allowance of OpenDM858's own, because the data sheet covers only the slow
  rate.

This is why the right range matters. 1 V read on the 10 V range is less certain than on the 1 V range. *AUTO* takes care
of it.

## When it holds

- The meter has warmed up. It watches its own temperature and says *Warming up* until it has settled.
- The room is between 18 and 28 °C.
- The last calibration is less than a year old.

The meter cannot check the last two. Outside of them the reading may be further off than the figure says.

For AC the figure is for a sine wave between 45 Hz and 1 kHz, and the meter says so. Outside that band the data sheet
allows several times more.

## When there is none

The meter then shows a word in its place, such as *Low input* or *No spec*. [The main
screen](The-main-screen#the-reading) lists them. The full tables, and how the figure is worked out, are in the [accuracy
notes](https://github.com/AlexandrJustDoIt/OpenDM858/blob/develop/docs/accuracy.md).

## Digits are not accuracy

The digits say how small a **change** the meter can show. The accuracy says how close the number is to the truth. At the
slow rate the 10 V range shows steps of 0.1 mV, but the reading may be off by some millivolts. Both are useful: the
digits for comparing and for watching a drift, the accuracy for stating a value.

| Rate | Digits | On the 10 V range |
|---|---|---|
| *SLOW* | 5½ | 4.9902 V |
| *MEDIUM*, *FAST* | 4½ | 4.990 V |

A slower rate measures longer for each reading, which averages the noise away and makes room for the extra digit.
Continuity, diode, capacitance, frequency and the sensor function run at a fixed rate of their own.

How the digits follow from the converter and the noise is in the
[resolution notes](https://github.com/AlexandrJustDoIt/OpenDM858/blob/develop/docs/resolution.md).

## Getting the best out of it

1. Let the meter warm up.
2. Use *SLOW*, and *AUTO* or the smallest range that fits.
3. Take the leads out of small resistances and capacitances with [*REL*](Math), or use four wires.
4. Give the reading time to settle before you write it down.
5. For a steady value take the *Average* from the *Statistics* tab.

**See also:** [Calibration](Calibration), [The main screen](The-main-screen)
