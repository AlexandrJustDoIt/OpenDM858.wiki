The meter can show something other than the plain reading: the difference from a reference, a level in decibels, or the
highest, lowest or average value so far. *REL* has a button of its own in the top row, and the others are in the list of
*MATH*.

## REL: the difference from a reference

Tap *REL* and the reading on show becomes the zero. From then on the meter shows how far the input is from it. A second
tap switches it off.

![REL switched on at 4.999 V: the meter shows 0.012 V, the reference stands above the trend, and its zero is a dashed line](images/math-rel.png)

The reference stands at the right above the trend. *REL* is useful for:

- **taking the leads out of a resistance:** hold the tips together, press *REL*, then measure the part;
- **taking the leads out of a capacitance:** the same, with the tips apart;
- **watching a change:** how far a supply sags when a load comes on;
- **comparing parts** with one that you know is good.

The readings are kept as they were measured, so switching *REL* on and off loses nothing. A new tap always takes the
reading of that moment.

## DBM and DB: levels in decibels

These are for signals such as audio, in DC and AC volts. They need a range that you have set by hand: with *AUTO* on,
the meter refuses them and says so. Pick a range, then open *MATH*.

- ***DBM*** shows the reading as a power, compared with 1 mW, in a resistor of a known value. That value is the
  *Reference resistance* in the settings (*Measurement*, under *dB and dBm*). It starts at 600 Ω, the custom in audio.
  Set 50 Ω for radio.
- ***DB*** shows how far the level is from a reference. *SET 0 dB*, beside the reading, makes the level on show the
  reference:

![DB: after SET 0 dB at one level, a voltage twice as high reads about 6 dB](images/math-db.png)

To measure an amplifier's gain, connect the meter to its input, press *SET 0 dB*, then move the leads to its output. For
how a filter falls off, set 0 dB at a frequency in the middle and then go up or down.

Rules of thumb: 6 dB is twice the voltage, 20 dB ten times, and a minus sign means less.

## MIN, MAX and AVERAGE

These put the lowest, the highest or the average reading since the last *CLEAR* into the large digits. The meter keeps
measuring. Like the decibels they need a range set by hand.

The *Statistics* tab shows all of them at once, on any range, beside the live reading. That is usually more convenient.

*NONE* returns to the plain reading, and so does *AUTO*.

**See also:** [Trend, histogram and statistics](Trend-histogram-and-statistics), [The main screen](The-main-screen)
