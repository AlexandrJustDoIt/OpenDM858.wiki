To read a current, the current has to flow through the meter. So the meter does not go across a part, as for a
voltage. It goes into the circuit, in a gap you make for it. This page shows how, and how to avoid the one mistake
that blows the fuse.

> **Warning:** in the current functions the meter is nearly a plain wire between **A** and **LO**. Never put its leads
> across a battery, a supply or a socket. That is a short circuit through the meter: the fuse blows, and a strong source
> can spark at the tips.

## Where the meter goes

Think of water in a pipe. To learn how much flows, you cut the pipe and put the gauge in the cut. The circuit is opened
at one point, and the meter closes the gap:

![Two ways to put the meter into a circuit: between the load and ground, or between the supply and the load](images/help-dc-current.png)

Along one path the same current flows everywhere, so it does not matter on which side of the load you open it. Pick the
place that is easiest to reach. This is called connecting the meter in series.

## Step by step

1. Switch the circuit off. If it runs from the mains, switch it off at its breaker.
2. Move the red lead from **HI** to **A**. The black lead stays in **LO**.
3. Tap *DCI* for DC, or *ACI* for AC.
4. Open the circuit where you want to read the current: unplug a wire, or free one end of a part.
5. Red lead to the end that comes from the supply's plus, black lead to the end that goes on to ground. The meter now
   closes the circuit. For AC the way round makes no difference.
6. Switch the circuit on and read. A minus sign only means that the leads are the other way round, which harms nothing.
7. Switch off, take the leads away and close the circuit again.
8. **Put the red lead back into HI.** Left in A, it makes the next voltage measurement a short circuit.

AC current is the true RMS of the AC part, as AC voltage is.

## Limits and the fuse

| | DM858 | DM858E |
|---|---|---|
| Highest current | 10 A | 3 A |
| Above 7 A | 30 seconds at a time, then 30 seconds without current to cool | does not apply |
| Fuse on the front panel | 10 A, 250 V, fast-blow | 3.15 A, 250 V, fast-blow |

**If the meter reads 0 while a current must be flowing, check the fuse.** Replace it only with the same type: the fuse
is what protects you and the meter. A second one inside the case is not meant to be changed by the user.

## What the meter does to the circuit

The meter drops a little voltage itself, most at the top of a range. In a circuit of a few volts the current is
therefore slightly lower while you measure it. At the top of each range, by the data sheet:

| Range | The meter's own drop |
|---|---|
| 100 µA and 10 mA | under 0.05 V |
| 1 mA and 100 mA | under 0.5 V |
| 1 A | under 0.01 V |
| 3 A and 10 A | under 0.1 V |

If that is too much, pick a higher range with the range button. It drops less and shows fewer digits.

On *AUTO* the meter changes ranges while the current flows, and its drop changes with them. For a circuit that starts
with a surge, such as a radio module or a motor, set a range that fits the surge by hand.

## Without opening the circuit

If a resistor of known value already carries the current, measure the voltage across it and divide by its resistance:
0.47 V across 100 Ω is 4.7 mA. The red lead stays in HI, nothing has to be opened, and a short circuit through the meter
is not possible.

**See also:** [Measuring power](Measuring-power), [Measurement functions](Measurement-functions)
