What each function measures, where the leads go, how far it reaches, and what to watch for. Current, power and
temperature have pages of their own, linked below. The meter shows the wiring too: open the settings, then *Help*.

| Key | Measures | Leads | Ranges |
|---|---|---|---|
| *DCV* | DC voltage | HI, LO | 100 mV, 1 V, 10 V, 100 V, 1000 V |
| *ACV* | AC voltage, true RMS | HI, LO | 100 mV, 1 V, 10 V, 100 V, 750 V |
| *DCI*, *ACI* | DC and AC current | A, LO | 100 µA, 1 mA, 10 mA, 100 mA, 1 A, 3 A, 10 A |
| *DCW*, *ACW* | DC and AC power | HI, LO, A | those of the current, with up to 40 V |
| *RES* | resistance, two wires or four | HI, LO; with four wires also SENSE | 100 Ω to 10 MΩ in decades, 50 MΩ |
| *CAP* | capacitance | HI, LO | 1 nF to 10 mF in decades |
| *CONT* | continuity | HI, LO | fixed, up to 1 kΩ |
| *DIODE* | a diode's forward voltage | HI, LO | fixed, up to 2 V |
| *FREQ* | frequency or period | HI, LO | the signal's voltage: 100 mV to 750 V |
| *SENSOR* | temperature, or your own sensor | depends on the sensor | set by the sensor |

The DM858E's current ranges end at 3 A.

Most ranges read up to 20 % past their name: the 10 V range reads to 12 V. The highest ranges for voltage and current
stop at their name.

> **Warning:** the meter's voltage limits are 1000 V DC and 750 V AC, and on circuits connected to the mains 300 V
> (measurement category II: what is plugged into a socket, not the building's wiring). Use leads rated for what you
> measure, and keep your fingers behind their guards.

## DC and AC voltage

Red lead in **HI**, black lead in **LO**, and the tips across the two points: the circuit stays closed and switched
on. A minus sign on a DC voltage means that the leads are the other way round.

- **AC voltage is the true RMS of the AC part only.** A DC voltage under it does not count. To know both, measure once
  with each function.
- **AC voltage is specified from 20 Hz to 8 kHz**, most accurately from 45 Hz to 1 kHz, and from 5 % of a range up.
  Below that the meter says *Low input*: take a lower range.
- **The meter loads what it measures a little.** Its input is about 10 MΩ, which matters only on circuits of very high
  resistance. On the 100 mV and 1 V ranges of DC volts it can be raised to more than 10 GΩ: in the settings,
  *Measurement*, under *DC volts*, *Input impedance*. Open leads then drift and show some voltage of their own, which is
  normal.

## Resistance

**Switch the circuit off first**, and let its capacitors discharge: the meter sends its own small current through the
part, and any other voltage makes the reading wrong. A part still in its circuit reads together with everything
connected to it, so free one of its ends.

**Two wires** are enough for most parts. The leads' own resistance, some tenths of an ohm, is in the reading. To take
it out, hold the two tips together, wait for the reading to settle and press *REL*. From then on the meter shows the
difference.

**Four wires** are for small resistances, where the leads matter:

1. Tap *4W* at the foot of the reading, so that it is lit.
2. Red lead from HI and black lead from LO to the part's two ends.
3. A second pair from the **SENSE** jacks, HI and LO, to the same two ends, inside the first pair.

The first pair carries the current and the second reads the voltage right at the part, so what the leads lose does
not count.

![Four-wire resistance in the meter's Help: HI and LO to the resistor's ends, SENSE HI and SENSE LO inside them](images/help-resistance-4-wire.png)

![A resistor of 120 ohms read with four wires, with 4W lit under the specification](images/resistance-4-wire.png)

Above 1 MΩ, fingers on the tips and even damp air read as a resistance beside the part. Touch only one tip.

## Capacitance

**Discharge the capacitor first.** A charged one makes the reading wrong, and a large one can spark. Then red lead to
its plus side, if it has one, and black lead to the other.

- Small values: the leads themselves have a capacitance. Hold them as you will for the measurement, with nothing between
  the tips, press *REL*, then connect the part. The data sheet's accuracy holds only with *REL* on, and the meter says
  *Needs REL* until then.
- Large values take a few seconds, as the meter charges and discharges the part for each reading.
- UL in place of the number, with *Too small* beside it, means less than the range can tell. Pick a lower range or
  *AUTO*.

## Continuity

For finding out whether two points are joined. **Switch the circuit off first.** Touch the two points: the meter beeps
while the resistance between them is low, and it answers quickly enough to run a tip along a row of pins.

It beeps below 10 Ω as it comes. To change that, go to *Measurement* in the settings and type a value beside
*Beeps below*. The beeper itself is a switch in the curtain.

## Diode

Red lead to the anode, black lead to the cathode, the end with the band. The reading is the voltage at which the diode
conducts: 0.5 to 0.7 V for a silicon diode, less for a Schottky diode.

- One short beep: a working junction.
- A steady beep: a short circuit.
- OL: turned round, or open. Swap the leads. A good diode conducts one way only.

Many LEDs need more than the 2 V this function reaches and read OL though they are good.

## Frequency and period

Red lead to the signal, black lead to its ground. The meter counts the signal and shows the frequency, with the period
beside it. A tap on the period makes it the reading, and the frequency then stands beside it. Under them are the
*Duty cycle* and the *Pulse width*.

![A frequency of about 1 kHz, with the period beside it and the duty cycle and the pulse width under it](images/frequency.png)

It is specified from 20 Hz to 100 kHz. *AUTO* here follows the signal's voltage, not its frequency. A small signal in a
noisy place can count wrong: a steady reading that is far too high is usually noise.

## Current, power and temperature

- [Measuring current](Measuring-current): the meter goes **into** the circuit. Read this before the first time.
- [Measuring power](Measuring-power): volts and amps at once.
- [Temperature and sensors](Temperature-and-sensors): thermocouples, RTDs and thermistors.

**See also:** [First steps](First-steps), [The main screen](The-main-screen)
