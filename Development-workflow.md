How a change to OpenDM858 is made: write it, test it on the computer, try it on a meter without installing it, and send
it in. This page assumes that you can [build it](Building-from-source).

## Tests

The tests that need no meter are also what the project's automatic checks run. Run these before you send a change:

```sh
cargo fmt --all --check
cargo clippy --workspace --all-targets -- -D warnings
cargo test --workspace
(cd src/meter && ./build.sh test)
```

The last one builds the application for the meter too, and then runs every UI script.

## UI scripts

A script drives the application the way a person does, and checks what it shows. The scripts are in `src/meter/tests/`,
and a short one looks like this:

```
input 5
press DCV
frames 20
expect function DCV
press Statistics
shot target/test-shots/statistics.png
```

`press` touches the button with that name, `frames` lets time pass, `expect` checks something and stops the script if it
is not so, and `shot` saves a picture. Scripts run on a simulated clock, so two runs give the same pictures to the last
pixel. A change to the look can be judged by comparing the pictures before and after.

Every command is described at the top of
[script.rs](https://github.com/AlexandrJustDoIt/OpenDM858/blob/develop/src/meter/src/script.rs). To run one script:

```sh
cd src/meter
cargo run -- --script tests/limits.txt
```

## Trying a build on a meter

The processor of the meter can be started over USB, straight into memory. Nothing is installed: switch the meter off and
on, and what was there before starts. The way there, with the cable and the commands, is in the [guide to starting over
USB](https://github.com/AlexandrJustDoIt/OpenDM858/blob/develop/docs/dm858-fel-from-stock.md).

The way there leads through the stock's loader. A meter that starts with OpenDM858's own does not follow the command to
wait on USB, so set [*Starts with*](Choosing-what-boots) to *Stock* first.

A normal build started this way still writes its settings to the meter's storage. For tests make a copy that cannot
write there:

```sh
kernel/sunxi/test-image.sh
INITRAMFS=kernel/sunxi/out/test/initramfs.cpio.zst kernel/sunxi/fel-boot.sh
```

## Driving a running meter

The application on the meter takes the same commands as the scripts, through a pipe:

```sh
ssh root@<meter> 'echo "press DCV" > /tmp/opendm858-cmd'
ssh root@<meter> tail -f /tmp/opendm858.log
```

> **Warning:** some commands write directly to the measuring chip or to the relays (`reg`, `patch`, `rawcfg`). Used
> without knowing the circuit they can damage the meter. Take the leads out first, and read the [notes on the front
> end](https://github.com/AlexandrJustDoIt/OpenDM858/blob/develop/docs/components/FrontEnd.md).

## Sending a change

1. Start a branch from `develop`, with one subject in it.
2. Make the change, with a test that fails without it. Where it changes what a user sees, a UI script is the best test.
3. Correct the notes in `docs/` that it makes wrong.
4. Open a pull request to `develop`. Say what it changes, why, and how you tested it. If you tried it on a meter, say on
   which model.
5. The automatic checks must pass: format, lints, tests, UI scripts, and the installers with simulated power cuts.

`main` holds the releases, so nothing is sent there directly.

If the change alters what this manual describes, the manual needs it too: see
[Maintaining the documentation](Maintaining-the-documentation).

**See also:** [Architecture](Architecture), [Engineering notes](Engineering-notes)
