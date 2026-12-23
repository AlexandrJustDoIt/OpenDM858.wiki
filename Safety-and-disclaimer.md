A multimeter is connected to things that can hurt you. This page gathers the limits of the instrument, the habits that
keep you safe, and what the project does not promise. It does not replace the safety chapter in Rigol's own manual.

## The limits of the instrument

| | Limit |
|---|---|
| Voltage in a circuit apart from the mains | 1000 V DC, 750 V AC |
| Voltage in a circuit connected to the mains | 300 V, measurement category II |
| Current on a DM858 | 10 A, and above 7 A for 30 seconds at a time |
| Current on a DM858E | 3 A |
| Voltage in the power functions | 40 V |

**Category II** means equipment with a plug, and the socket it is plugged into. It does not include the building's
wiring, its fuse box or anything before that. A fault there can release far more energy than this meter is built to
withstand.

The limits belong to the instrument. OpenDM858 cannot raise them.

## Before you measure

- Voltages above 30 V AC or 60 V DC are dangerous to touch. If you have not been trained to work on them, do not.
- Look at the leads. Do not use any with cracked insulation or loose plugs. They must be rated for the voltage too.
- Check which jack the red lead is in, **every time**. A lead left in **A** turns a voltage measurement into a short
  circuit.
- Try the meter on a voltage you know, then measure, then try it again. A dead reading does not prove a dead circuit.
- Keep your fingers behind the guards of the tips. Where you can, connect with clips while everything is switched off.
- Capacitors stay charged after switching off. Discharge them before you measure resistance or capacitance.

## Current is different

In the current functions the meter is nearly a plain wire. Read [Measuring current](Measuring-current) before the first
time. Replace a blown fuse only with the same type. A larger one, or a piece of wire, takes away what protects you.

## Do not rely on the screen alone

The meter's software can fail like any other: it can stop, show an old value, or be wrong. A program or a browser on
your network can change its function while you work. For anything where a wrong reading can injure somebody, use a
tester that is made and certified for that purpose.

## Disclaimer

OpenDM858 is experimental software for a piece of test equipment. It is not made by Rigol, nor supported by them.

- It can be wrong, and in places it will be.
- It is not calibrated to any standard. The readings are as good as the meter's own calibration files, and as good as
  our understanding of the hardware, which was gained by studying it.
- Nothing in this manual or on the meter's screen is a promise about the accuracy of your instrument.
- Installing it replaces the software the meter starts. The stock software stays in the meter, and the installer makes
  backups first, but the risk is yours.
- **Do not use it for anything that matters.**

The software comes without any warranty, as its
[licence](https://github.com/AlexandrJustDoIt/OpenDM858/blob/develop/LICENSE) says.

**See also:** [Measuring current](Measuring-current), [Accuracy and resolution](Accuracy-and-resolution)
