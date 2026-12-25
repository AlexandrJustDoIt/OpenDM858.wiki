Everything that runs on the meter can be built on a Linux computer: the application, the kernel, the loader and the
update file. You need no meter to build, nor to try the application, as it also runs on the computer with a simulated
input.

## Trying the application on a computer

This needs only [Rust](https://rustup.rs) and a C compiler. The version of Rust is pinned in the repository, and
`rustup` fetches it by itself.

```sh
git clone https://github.com/AlexandrJustDoIt/OpenDM858.git
cd OpenDM858
git switch develop
cargo run -p opendm858 -- --serve
```

Open the address it prints in a browser: that is the meter, with a simulated input. Type `input 5` in the command box to
put 5 V on it. Other ways to start it:

| Option | What it does |
|---|---|
| `--serve` | The screen in a browser, and SCPI on this computer |
| `--script FILE` | Runs a test script and stops at the first check that fails |
| `--shot FILE.png` | Saves a picture of the screen |
| `--repl` | Takes script commands from the terminal |

## Setting up for a full build

The kernel and the loader are built inside Docker, so that everybody gets the same result. One script installs what is
needed on Debian or Ubuntu. Read it before you run it, as it installs packages and adds you to groups:

```sh
sudo kernel/sunxi/setup-host.sh
```

Log out and in again afterwards.

## Building it all

Run these in the repository's folder and in this order, as later steps pack the results of earlier ones:

```sh
kernel/sunxi/build.sh                   # the Linux kernel
kernel/sunxi/uboot/build.sh             # U-Boot, the loader
(cd src/meter && cargo build --release --target armv7-unknown-linux-musleabihf)
kernel/sunxi/initramfs.sh               # the system in memory, with the application in it
python3 kernel/sunxi/mkbootimg.py       # the image the loader starts
python3 kernel/sunxi/build-gel.py       # the update file
```

The results are in `kernel/sunxi/out/`. `OpenDM858Update.GEL` is the file to [install](Installing).

After the first time you rarely need all of it. For a change to the application the last four steps are enough. For the
kernel use `kernel/sunxi/build-fast.sh`, which builds only what changed.

> **Warning:** do not install your own build before you have tried it from memory. That writes nothing to the meter's
> system, and switching the meter off brings back what was there. See [Development
> workflow](Development-workflow#trying-a-build-on-a-meter).

## More detail

The [build notes](https://github.com/AlexandrJustDoIt/OpenDM858/blob/develop/docs/dm858-build.md) explain each step, how
builds are kept reproducible, and how a release is made.

**See also:** [Development workflow](Development-workflow), [Architecture](Architecture)
