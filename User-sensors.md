Many sensors do not measure temperature: a pressure transmitter gives a current, a humidity probe a voltage, a flow
meter a frequency. Tell the meter once what the signal stands for, and it shows the pressure, the humidity or the flow
itself, in its own unit.

## The idea

A sensor of your own is a list of **points**. Each says: when the meter reads this, the real value is that. The meter
draws a curve through the points and reads every value from it. Two points are enough for a sensor that is linear. More
points follow one that is not.

![A sensor's page: its name, what it reads and its unit, and the curve through its points](images/user-sensor-curve.png)

## Making one

1. In the settings open *Measurement* and tap *User sensors*, then *NEW*. The *NEW* button in the *Sensor* tab does the
   same.

   ![The list of user sensors, with NEW above it](images/user-sensors.png)

2. Give it a *Name*.
3. Under *Reads* pick what its signal is: DC volts, DC current, resistance with two or four wires, or frequency.
4. Type its *Unit*: bar, %RH, l/min, or whatever you want to see after the number.
5. Set its points, as below. A new sensor starts with two points to change.

## Its points

Tap a point to change it, or *ADD* for a new one. Each is made in one of two ways:

- ***Typed*:** you know the figures from the sensor's data sheet or its calibration certificate. Type the *Input*, which
  is what the meter reads, and the *Output*, which is what that stands for.
- ***Measured*:** you have the sensor and something to compare it with. Bring it to a value you know, press *MEASURE*,
  and the meter takes the mean of its next 32 readings as the input. Then type the *Output*.

![Making a point: the input measured as 6.0004 mA, the output typed as 1.250 bar](images/user-sensor-point.png)

*OK* keeps the point and *CANCEL* leaves everything as it was. The popup's *Help* tab shows how to connect the sensor
for what it reads.

## Between the points and past them

![The lower half of the page: lines or a fit between the points, and the list of the points](images/user-sensor-points.png)

*Between the points* there are two choices:

- *Lines* go straight from each point to the next. Use them when you trust every point, as from a certificate.
- *Fit* lays one smooth curve among all the points, and the meter says how far it misses them. Use it when the points
  are measured and scatter a little. *Degree* sets how much the curve may bend. Take the lowest that misses by little
  enough.

Past the first and the last point the curve carries on, but the meter marks those readings as *Extrapolated*. Better:
add points that cover the whole span you use.

## Measuring with it

Tap *SENSOR*, open the *Sensor* tab with the button in the top row that names the sensor, pick *Your sensors* and tap
yours.

![A pressure of 4.965 bar read by the sensor Pressure, with what its input reads and the uncertainty beside it](images/user-sensor-reading.png)

Beside the reading stand what the input reads, which curve is in use, and a figure with a ±. That figure is the meter's
own part of the uncertainty, in the sensor's unit. How good the sensor and your points are is not in it.

The trend, the statistics, the limits and the log all work in the sensor's unit.

## Example: a pressure transmitter of 4 to 20 mA, for 0 to 10 bar

Transmitters of this kind stand in a loop with their supply and set the loop's current: 4 mA at the bottom of their
scale, 20 mA at the top.

1. *Reads*: DC current. *Unit*: bar.
2. First point: input 4 mA, output 0. Second point: input 20 mA, output 10.
3. *Between the points*: *Lines*.
4. Open the loop at one of its wires and put the meter into the gap, as in [Measuring current](Measuring-current).

At 12 mA the meter shows 5 bar.

A current below 4 mA reads as a pressure below zero. On these sensors that usually means a fault, such as a broken wire.

## Example: a humidity probe with a voltage output

1. *Reads*: DC volts. *Unit*: %RH.
2. Type the points from its data sheet, for instance 5, 25, 50, 75 and 92 %RH with the voltage for each.
3. *Between the points*: *Fit*, with a *Degree* of 2 if the data sheet's curve bends.
4. Connect the probe's output to **HI** and its ground to **LO**, and give it its supply.

**See also:** [Temperature and sensors](Temperature-and-sensors), [Measuring current](Measuring-current)
