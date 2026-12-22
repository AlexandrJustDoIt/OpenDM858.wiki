The meter has just started OpenDM858 for the first time. This page takes you through a first measurement, the touch
screen, the keys on the front panel, and switching the meter off.

## When it starts

The meter measures as soon as it is on, in DC volts. For a while it says *Warming up* beside the reading. The
reading is already good to look at, but the inside of the meter is still changing temperature, so the meter does not
yet promise the data sheet's accuracy. When it has settled, a figure with a ± takes the place of the words.

## A first measurement: a battery

1. Put the red lead into **HI** and the black lead into **LO**, the two input jacks. There is a second pair of the
   same names marked **SENSE**, for four-wire resistance; leave it empty.
2. Tap *DCV* at the bottom left of the screen, if it is not lit already.
3. Hold the red tip to the battery's plus and the black tip to its minus.
4. Read the voltage. A minus sign in front of it means that the leads are the other way round, which does no harm.

*AUTO* in the top row means that the meter picks the range by itself. Leave it there until you have a reason to
choose one.

The meter shows this for every function, with a drawing of the jacks. Open the settings, go to *Help* and pick what
you want to measure:

![The meter's own help for DC volts: the red lead from HI to the plus side, the black lead from LO to the minus side](images/help-dc-volts.png)

> **Warning:** never put a lead into the **A** jack to measure a voltage. That jack is for current, and inside the
> meter it is nearly a plain wire to LO: across a battery or a supply it is a short circuit. When you have measured
> a current, move the red lead back to **HI** before you do anything else.

## Touch

| Do this | And this happens |
|---|---|
| Tap a button | It does what it says. |
| Pull down from the short bar in the middle of the top row, or tap it | The curtain opens: quick switches, brightness, how the meter stands, and its messages. |
| Drag a list or a settings page | It scrolls. |
| Tap on the trend | A cursor marks that moment. A second tap marks another, and the figures cover the time between them. |
| Drag sideways on the trend | You look back in time. *LIVE* returns to now. |
| Two fingers apart or together on the trend | Sideways: a shorter or a longer time on show. Up and down: the values larger or smaller. |
| Tap twice on the trend | The view returns to normal. |

## The keys on the front panel

The function keys measure what they are named for, and **SHIFT** before a key picks its second name:

| Key | Alone | After SHIFT |
|---|---|---|
| **DCV**, **ACV**, **DCI**, **ACI** | DC and AC volts, DC and AC current | |
| Resistance | with two wires | with four wires |
| Continuity | continuity | the diode test |
| Capacitance | capacitance | the sensor function |
| Frequency | frequency | period |
| **2ND** | the second measurement | |

The others:

| Key | What it does |
|---|---|
| **AUTO**, up, down | automatic range, the next higher range, the next lower one |
| **RUN** | holds the reading, or measures on |
| **SINGLE**, and the trigger key | take one reading and hold it |
| **MATH** | opens the list of calculations |
| Measure | shows all the functions to pick from |
| Utility | opens and closes the settings |
| Back, left | go back one step, or close what is open |
| Power | opens the power menu |

DC and AC power have no key of their own on the panel. They are *DCW* and *ACW* on the screen.

While a program controls the meter over the network, the keys and the screen are locked, and **SHIFT** gives the
meter back to you.

## Switching it off

Press the power key. The meter asks what to do: *SHUT DOWN*, *RESTART* or *CANCEL*. Pressing the power key again
while the question is open shuts the meter down.

If you do not answer, the meter switches itself off after about fifteen seconds. Press *CANCEL* to keep it on.

**See also:** [The main screen](The-main-screen), [Network](Network)
