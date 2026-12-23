With a temperature sensor on its input the meter reads degrees. It knows thermocouples, platinum RTDs, thermistors and
even a plain 1N4148 diode. This page helps you to pick one, connect it and tell the meter what it is.

## Picking a sensor

| Sensor | Good for | Good to know |
|---|---|---|
| Thermocouple | ovens, soldering irons, wide spans | two wires welded together; the cheapest probe for heat |
| RTD, such as a Pt100 | the most accurate readings | slower, and long leads matter |
| Thermistor | room and body temperatures | very sensitive, over a smaller span |
| 1N4148 diode | experiments | calibrate it once at a temperature you know |

## Telling the meter

1. Tap *SENSOR* at the bottom right.
2. Tap the button left of the rate in the top row. It names the sensor in use, and opens the *Sensor* tab.
3. Pick the kind at the left. The meter reads by it at once.
4. Set what the tab shows at the right for that kind.

![The Sensor tab with a type K thermocouple: the kinds at the left, the types and the cold junction at the right](images/sensor-thermocouple.png)

The same settings are in *Measurement*, under *Temperature*, together with the *Unit*: °C, °F or K.

Beside a temperature the meter says *No spec*, because how accurate it is depends on your sensor.

## Thermocouples

Connect the plus leg to **HI** and the minus leg to **LO**, straight or through a plug made for the type. Then pick the
letter that is printed on the probe or its plug under *Type*. Type K is the common one.

A thermocouple gives only the difference between its tip and the place where it meets the meter, so the meter has to
know the temperature there. That place is called the cold junction:

- *Internal*: the meter measures it beside its jacks. Leave it at this for everyday use. Give a probe that you have just
  plugged in a few minutes, until the jacks and the plug have the same temperature.
- *Fixed*: you type the temperature. This is for a junction outside the meter that is held at a known temperature, such
  as an ice bath.

If the temperature falls while the tip gets warmer, the legs are the wrong way round.

## RTDs

![The Sensor tab with an RTD: its curve, its resistance at 0 degrees and its wires](images/sensor-rtd.png)

- ***Curve*** is the standard it was made to. 385 (IEC 60751) is right for nearly every Pt100 sold today.
- ***R0*** is its resistance at 0 °C: 100 Ω for a Pt100, 1 kΩ for a Pt1000.
- ***Wires*** is how it is connected. With *2-wire* it goes to HI and LO, and the leads' resistance counts as
  temperature: for a Pt100 about 2.6 °C for each ohm. With *4-wire* the second pair goes to SENSE HI and SENSE LO, and
  the leads drop out.

A probe with three wires can be connected as a two-wire one: use one of the two wires that are joined, and leave the
other free.

## Thermistors

Pick the part under *Thermistor*. The list has common probes and the YSI 44000 series. For a part that is not in it,
type the two figures from its data sheet:

- ***R25***, its resistance at 25 °C.
- ***B constant***, how strongly it changes, in kelvin.

*Wires* is the same choice as for an RTD. Two wires are enough for most thermistors, as they have thousands of ohms.

## A 1N4148 diode

The voltage across a diode falls by about 2 mV for each degree, so a glass diode makes a small, quick sensor. Connect
its anode to **HI** and its cathode, the end with the band, to **LO**.

No two diodes are quite alike. Bring it to a temperature you know, let the reading settle, and type that temperature
beside *Calibrate*. *Slope* is best left alone, unless you have measured it at two temperatures.

## Other sensors

For pressure, humidity, flow or anything else that gives a voltage, a current, a resistance or a frequency, make
[a sensor of your own](User-sensors). It then appears under *Your sensors* in the same tab.

**See also:** [User sensors](User-sensors), [Measurement functions](Measurement-functions)
