The meter remembers its readings, about a million of them, and shows them in three ways under the reading: over time, by
how often each value came, and in figures. All three describe the same readings, those since the last *CLEAR*.

## Clearing

At the right of the tabs the meter says how many readings it holds and over what time. *CLEAR* drops them and begins
again. Do this once the thing you measure has settled. Otherwise the moment you connected the leads stays in the average
and in the highest and lowest value.

Picking another function also starts again from none.

## The trend

![The trend with two cursors: the figures at the right cover the 18 seconds between them](images/trend-window.png)

The line is the reading over time, with now at the right edge. Behind it stand the average as a thin line and a band
that is one standard deviation wide on either side. The arrows at the right mark the highest, the average and the lowest
value.

| Do this | And this happens |
|---|---|
| Tap the trend | It stops, and a cursor marks the moment. |
| Tap a second time elsewhere | A second cursor. The figures at the right, and the count beside *LIVE*, are now of the readings between the two. |
| Drag sideways with one finger | You look back in time. |
| Two fingers apart or together, sideways | A shorter or a longer time on show. |
| Two fingers apart or together, up and down | The values larger or smaller. |
| Tap twice quickly | Back to the normal view. |
| Tap *LIVE* | Back to now. |

The meter keeps measuring all the while. Looking back loses nothing.

In the settings under *Display*, *Span* sets the time on show, from 10 seconds to 4 hours or all there is. *Scale* sets
the vertical scale: *Auto* follows the readings, *Range* shows the whole range, and *Hold* keeps the scale it has.

## The histogram

![The histogram of 608 readings near 5 V, with the average and the band of one standard deviation](images/histogram.png)

Each bar says what share of the readings had that value. The shape tells more than a single number:

- One hump: ordinary noise around a steady value. The narrower, the quieter.
- Two humps: the value jumps between two states.
- A long tail to one side: it drifts, or something disturbs it now and then.

Readings without a number, such as overloads, are not in it.

## The statistics

![The statistics: highest, average, lowest, peak to peak, standard deviation, drift and rate](images/statistics.png)

| Name | What it says |
|---|---|
| *Max*, *Min* | The highest and the lowest reading, and when each came, counted from the first reading. |
| *Average* | The mean of all readings. |
| *Peak to peak* | The distance between the highest and the lowest. |
| *Std deviation* | How far the readings scatter around the average. About two thirds lie within one of it. |
| *Drift* | How fast the value moves in one direction, for each minute. |
| *Rate* | Readings for each second. |

The average has one more digit than the reading: the mean of many readings is finer than a single one.

To take the readings to a computer, see [Files and logging](Files-and-logging).

**See also:** [Limit test](Limit-test), [Math](Math), [Files and logging](Files-and-logging)
