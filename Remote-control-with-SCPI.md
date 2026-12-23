A program on a computer can set the meter up, start measurements and collect the readings over the network. It uses
SCPI, the text commands that bench instruments have in common. This page shows how to connect and gives examples to
start from. Every command is listed in the
[reference](https://github.com/AlexandrJustDoIt/OpenDM858/blob/develop/docs/scpi.md).

## Before you start

The meter answers programs as soon as it is [on the network](Network). In the settings, *Network → Programs* shows the
addresses to use and who is connected. *Remote programs* switches it off and on.

| | Address |
|---|---|
| For a VISA library | `TCPIP::<meter>::INSTR` |
| For a plain network connection | `<meter>`, port `5025` |

There is no password, so use this on a network you trust.

## A first try

Without writing a program, from a terminal on Linux or macOS:

```
nc <meter> 5025
```

Now type a command and press Enter. A command that ends in `?` gets an answer:

```
*IDN?
MEAS:VOLT:DC?
```

The first answers with the maker, the model, the serial number and the version. The second measures a DC voltage and
answers with a number such as `+1.50000000E+00`, which is 1.5 V. End with Ctrl+C.

## With Python

This needs nothing but Python itself. It reads ten voltages and prints their average:

```python
import socket

METER = "192.0.2.10"  # your meter's address

with socket.create_connection((METER, 5025), timeout=10) as connection:
    meter = connection.makefile("rw", newline="\n")

    def send(command):
        meter.write(command + "\n")
        meter.flush()

    def ask(command):
        send(command)
        return meter.readline().strip()

    print(ask("*IDN?"))
    send("CONF:VOLT:DC 10")  # DC volts, 10 V range
    send("SAMP:COUN 10")  # ten readings for each READ?
    volts = [float(x) for x in ask("READ?").split(",")]
    print(sum(volts) / len(volts))
```

With the PyVISA library, which also finds instruments and works the same with those of other makers:

```python
import pyvisa

resources = pyvisa.ResourceManager()
meter = resources.open_resource("TCPIP::192.0.2.10::INSTR")
print(meter.query("*IDN?"))
print(meter.query("MEAS:VOLT:DC?"))
```

## The commands you need most

Words may be written in full or by their capitals: `CONFigure:VOLTage:DC` and `CONF:VOLT:DC` are the same.

| Command | What it does |
|---|---|
| `CONF:VOLT:DC 10` | Sets up DC volts on the 10 V range. `AUTO` in place of the number lets the meter pick. |
| `CONF:VOLT:AC`, `CONF:CURR:DC`, `CONF:CURR:AC` | The same for AC volts and for currents. |
| `CONF:RES`, `CONF:FRES` | Resistance with two wires and with four. |
| `CONF:CAP`, `CONF:FREQ`, `CONF:TEMP TC,K` | Capacitance, frequency, a type K thermocouple. |
| `READ?` | Measures, and answers with the readings. |
| `MEAS:VOLT:DC?` | Sets up and measures in one go. |
| `SAMP:COUN 100` | How many readings `READ?` takes. |
| `VOLT:DC:NPLC 20` | How long each reading takes, in cycles of the mains: 0.4, 5 or 20 for fast, medium and slow. |
| `SYST:ERR?` | The oldest error, or `+0,"No error"`. |
| `SYST:LOC` | Gives the meter back to the person in front of it. |

**Give your program time.** `READ?` answers only when all its readings are done: 100 readings at 20 cycles take 40
seconds. Set the timeout of your program accordingly.

**Ask for errors.** The meter does not answer a wrong command, it only notes the error. While you write a program, send
`SYST:ERR?` after each step.

## Average, spread and limits

```
CONF:VOLT:DC 10
SAMP:COUN 10
CALC:AVER:STAT ON
READ?
CALC:AVER:ALL?
```

The last line answers four numbers: the average, the standard deviation, the lowest and the highest reading.

For a limit test set the upper limit first, as the meter refuses a lower limit that is above the upper one:

```
CALC:LIM:UPP 1.2
CALC:LIM:LOW 1
CALC:LIM:STAT ON
READ?
STAT:QUES:COND?
```

The last answer is a sum of flags. It contains 2048 if a reading was below the lower limit, and 4096 if one was above
the upper limit.

## Who has the meter

![The screen while a program has the meter: LOCAL in the place of RUN, and the controls dimmed](images/web-scpi-remote.png)

From a program's first command on, the meter belongs to the program. The screen shows *LOCAL* where *RUN* was, and what
would disturb the measurement is dimmed. Looking around is still possible.

To take the meter back, tap *LOCAL* or press **SHIFT** on the front panel. It also comes back when the program closes
its connection.

## Programs written for other meters

The meter speaks the language of Keysight's Truevolt meters, which scripts for Rigol's DM858 use too. For older
programs, *Commands* in *Network → Programs* switches to the language of the HP 34401A.

## Trying it without a meter

OpenDM858 runs on a Linux computer with a simulated input and answers the same commands. After
[building it](https://github.com/AlexandrJustDoIt/OpenDM858/blob/develop/README.md#getting-started), start it with
`opendm858 --serve` and connect to `127.0.0.1`, port 5025.

**See also:** [Network](Network), [Files and logging](Files-and-logging)
