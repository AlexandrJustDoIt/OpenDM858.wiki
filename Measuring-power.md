The meter reads the volts and the amps of a load at the same moment and shows the watts. This works for DC and for
low-voltage AC, and the meter adds the energy up over time. The stock software has no such function.

> **Warning:** power reads 40 V at most and is **not for mains**. Between **A** and **LO** the meter is nearly a plain
> wire. Never put those two across a supply or a battery: that is a short circuit through the meter, and the fuse blows.

If you have not measured a current before, read [Measuring current](Measuring-current) first. The meter goes into the
circuit here in the same way.

## Connecting it

Power takes three leads. The current flows in at A and out at LO, and the volts are read from HI to LO. Because LO is
shared by the two, there is only one place for the meter: **between the load and ground**.

![DC power's wiring: the supply's plus to the load and to HI, the load's other end to A, LO to ground](images/help-dc-power.png)

1. Check the source: a bench supply or a battery of 40 V at most, or for AC a low-voltage transformer's output that is
   isolated from the mains.
2. Switch the circuit off.
3. Open the circuit between the load and ground.
4. Connect **A** to the load's free end, and **LO** to the ground side.
5. Connect **HI** to the supply's plus, where the load's other end is.
6. Tap *DCW* or *ACW*, switch on and read.
7. Afterwards switch off, close the circuit again, and take the lead out of A.

## Reading it

![DC power: 1.017 W as the reading, with 12.02 V and 84.60 mA beside it](images/power-dc.png)

The large number is the power, and beside it stand the volts and the amps it came from. The ranges are those of the
current, and *AUTO* picks one. A minus sign means that the power flows the other way, out of what you took for the load.

AC power shows the RMS volts and amps, and under them the power factor and the apparent power:

![AC power: 0.540 W, with 12.00 V, 45.00 mA, a power factor of 1.000 and 0.540 VA](images/power-ac.png)

- **The reading in watts** is what the load really takes.
- **PF**, the power factor, is that share of volts times amps. It is 1 for a heater or a lamp, and lower for motors,
  transformers and many power supplies.
- **VA**, the apparent power, is volts times amps: what the source and the wires have to carry.

When there is no number, the meter says why in its place:

| The meter says | What it means |
|---|---|
| *Overload*, with the amps | More current than the range takes. Pick a higher one, or *AUTO*. |
| *Overload*, with the volts | More than 40 V on HI. |
| *Unsteady load* | The load changes about ten times a second, which the meter cannot follow. DC power still shows the volts and the amps. |
| *Sense LO open* | *SENSE* is on, but the lead from SENSE LO is not on the load. |

## The volts at the load itself

The meter drops a little voltage between A and LO, and with three leads that is counted as if it were the load's. At low
voltages it can be a few percent of the power. A fourth lead takes it out, for DC power:

![The wiring with the volts at the load: as before, and SENSE LO on the load's lower end](images/help-dc-power-sense.png)

1. Connect the DC power wiring as above, with HI right at the load's own plus end.
2. Connect a lead from **SENSE LO** to the load's other end, where A is connected.
3. Tap *SENSE* at the foot of the reading, so that it is lit.

The meter keeps *SENSE* on until you tap it again. AC power cannot do this and reads the volts at the meter's jacks.

## Energy

In the power functions a tab named *Energy* adds the power up over time:

![The Energy tab: the energy, the charge and the time, with the average power and current and when it began](images/power-energy.png)

*Energy* is in watt-hours and *Charge* in ampere-hours, so the tab answers how much a battery gave or what a device
takes in a day. *RESET* starts it from zero, and *CLEAR* does not touch it. It counts while the meter measures on, not
while the reading is held. Picking another function ends the count: write the figures down before you do.

## How far to trust it

Rigol gives no specification for power, so the meter shows none. To get the best from it, give it zeros and scales of
its own once: in the settings, *Calibration*, then *Power*. This matters most from the 1 A range up, where the readings
are otherwise off by a small fixed current.

What has been checked against other instruments, and what has not, is in the project's [notes on
power](https://github.com/AlexandrJustDoIt/OpenDM858/blob/develop/docs/components/DCPower.md). Still open there are DC
currents above 5 A, AC currents from the 1 A range up, and AC loads whose power factor is far from 1.

**See also:** [Measuring current](Measuring-current), [Measurement functions](Measurement-functions)
