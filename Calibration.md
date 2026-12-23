Calibration is the table that turns what the meter's converter counts into volts, amps and ohms. The meter came with one
from the factory, and OpenDM858 uses it. If you have a precise reference you can measure points of your own. The
factory's table is never changed, so there is always a way back.

> **Warning:** your own calibration is only as good as the reference you make it with. Without a reference that is
> clearly better than the meter, such as a calibrator or an instrument with a fresh certificate, leave the factory's in
> place.

## What the meter reads by

In the settings open *Calibration*. The line at the top says what is in use, and there is a tile for each function:

![The Calibration section: every range reads by the factory's calibration, with a tile for each function](images/calibration.png)

Tap a function, then a range, to see its values.

## Before you begin

- Let the meter warm up until *Warming up* is gone from the screen. Give the reference its own time too.
- Work at an ordinary room temperature, and keep draughts and the sun away.
- Use short leads, and touch the metal of the tips as little as possible.

## Measuring a value

1. Open the range. Each value has a card with a *+* at its right. Tap the *+* of the value that your reference gives.
2. Connect the reference. The popup's *Help* tab shows where the leads go.
3. If your reference is not exactly at that value, type what its certificate says under *Reference's exact value*.
4. Type *Its uncertainty*: a share of the value, plus a fixed part. The certificate or the data sheet gives both.
5. Press *MEASURE*. The meter takes 32 steady readings and shows their mean and how far they scatter. Repeat it if you
   like.
6. Press *OK*.

![A measurement of +100 mV: the reference's exact value, its uncertainty, and the count the meter found](images/calibration-measure.png)

**A zero is measured with HI and LO shorted together,** by a short piece of wire. Open leads are not zero.

## Choosing what a value uses

![The 100 mV range with one value on a measurement of one's own, and the factory's point under it](images/calibration-yours.png)

Every value keeps all its measurements with their dates. One of them is in use, and a tap on another changes that:

- **a measurement of yours,** by its date;
- *Factory*, the point the meter came with;
- *Inactive*: the value is left out, and the range reads between its neighbours.

The three dots beside a measurement open a menu to edit or delete it. *Back to the factory's*, at the foot of the page,
sets the whole range back. Your measurements stay in the list.

A reading on a range with your values says *My calibration* where it said 1 year, with your reference's uncertainty
added.

## Frequency and power

*Frequency* shows the error of the meter's own clock crystal. The meter can time it against the network's time, or you
can type a figure you have measured.

*Power* has three steps of its own, for the [power functions](Measuring-power): *Zeros*, with every lead taken out, then
the volts' scale and the amps' ratio, each with a steady source connected. Each page shows the wiring. The zeros are
worth taking if you measure power at 1 A and above.

## Keeping a copy

*EXPORT* writes the factory's files, your own values and a table of everything to the USB stick, in
`OpenDM858/calibration`. Do this after every calibration.

**See also:** [Accuracy and resolution](Accuracy-and-resolution), [Settings](Settings)
