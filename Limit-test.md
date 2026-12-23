The limit test judges the reading against a lowest and a highest allowed value and says PASS or FAIL, in large letters
and with a sound. It is made for checking many parts one after another without reading the number each time.

## Setting it up

1. Pick the function, and connect one good part.
2. Open the *Limits* tab.
3. Switch *Limit test* on.
4. Tap the box beside *Low limit* and type the lowest value you accept, then the same for *High limit*.

![A part that passes: 5.022 V, with limits of 4.9 V and 5.1 V](images/limits-pass.png)

The verdict is PASS when the reading, exactly as the meter shows it, lies between the limits. A reading right on a limit
passes.

Under the verdict the meter says how far the reading is from the nearer limit, and a small ruler shows where it lies
between the two. The limits also stand on the bar graph, and a dot on the tab's name shows the verdict from the other
tabs.

![A part that fails: 5.129 V, with the bar in red and the count of failed parts at 1](images/limits-fail.png)

## Counting parts

The meter counts a part once its verdict has held for a moment, by default one second. So moving the tips from part to
part is no failure, and a part you stay on counts once.

*Passed* gives the number of good parts and their share, *Failed low* and *Failed high* the parts below and above the
limits. *CLEAR* starts the count again.

## The sounds

They are in the settings under *Sound*:

![The Sound settings: the beeper and its tone, and what the limit test plays on PASS and FAIL](images/settings-sound.png)

- ***On PASS*:** *Chime* plays two rising notes for each good part.
- ***On FAIL*:** a low note *Once*, or *Repeat* every two seconds until the part is taken off.
- ***Steady for*:** how long a verdict must hold before it counts and sounds. Raise it for parts that take time to
  settle.
- ***Length*:** how long the notes are.

With the beeper switched off nothing sounds, but the parts are judged and counted all the same.

## Choosing the limits

The meter's own uncertainty is not taken into account. A reading just inside a limit may belong to a part that is just
outside it. The figure with the ± beside the reading says how large that doubt is. Where a wrong PASS matters, move each
limit inward by that figure: for 5 V ± 0.1 V, with ± 3 mV beside the reading, test between 4.903 V and 5.097 V.

While *REL* is on, the limits apply to the difference that the meter shows, which is handy for comparing parts with a
good one.

**See also:** [Trend, histogram and statistics](Trend-histogram-and-statistics), [Math](Math)
