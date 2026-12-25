How this manual is kept right as OpenDM858 changes. It is for everybody who edits these pages. The wiki is a git
repository of its own, with a script that checks the pages against the source code.

## Two kinds of documentation

- **This wiki** is for people who use the meter, and for those who start to work on it. It says how to do things.
- **The `docs` folder** in the repository is the [engineering record](Engineering-notes). It says how things work and
  why, and it changes together with the code.

Do not copy from one into the other. Tables that belong to the code, such as the SCPI commands or the accuracy figures,
stay in `docs`, and the wiki links to them.

## Getting the wiki

```sh
git clone https://github.com/AlexandrJustDoIt/OpenDM858.git
git clone https://github.com/AlexandrJustDoIt/OpenDM858.wiki.git
```

Edit the pages with any editor. What is pushed is public at once, so run the checks first.

## The checks

```sh
cd OpenDM858.wiki
python3 tools/check.py --repo ../OpenDM858 --ref origin/develop
```

They find:

- links, anchors and pictures that lead nowhere, and pages missing from the sidebar;
- links into the repository to files or headings that are not there, and notes in `docs` that
  [Engineering notes](Engineering-notes) lacks;
- words in italics that the meter does not show;
- private addresses, and wording that goes out of date.

## After a change to the meter

1. Bring your clone of the repository up to date.
2. Ask which pages may be out of date. `tools/sources.tsv` names the source files behind each page, and the commit it
   was last compared with:

   ```sh
   python3 tools/check.py --repo ../OpenDM858 --ref origin/develop --stale
   ```

3. Read those pages against the change, and correct them.
4. Make the pictures again. Only those that really changed will differ:

   ```sh
   (cd ../OpenDM858/src/meter && ./build.sh wiki ../../../OpenDM858.wiki)
   ```

5. Put the new commit into the pages' lines in `tools/sources.tsv`, run the checks, and push.

## The pictures

They come from the simulated meter, never from a real one, so everybody can make them again and nothing private is in
them. The scripts are `src/meter/tests/wiki*.txt` in the repository. The line `shot target/test-shots/wiki-NAME.png`
makes `images/NAME.png`. As they run with the project's tests, a renamed button is noticed at once.

The scripts begin with `second none`. This hides a second measurement that only the simulated meter has.

Pictures whose names begin with `web-` are the exception. They were made by hand, of a browser or of the meter under a
program's control.

## The examples for programs

The commands in [Remote control with SCPI](Remote-control-with-SCPI) are listed in `tools/scpi-examples.tsv` with the
answers they should get. The first lines of that file say how to try them against a simulated meter.

## Writing a page

- **For whom:** somebody who has never done this. Say what a thing is for, then how it is done.
- **Shape:** a paragraph that says what the page is about, then sections. Steps are numbered. A few links at the end
  lead on.
- **Names:** exactly as the meter shows them, in italics. Italics are for nothing else. For emphasis use bold.
- **Leave out** what soon goes out of date: versions, sizes, dates, and how things were before.
- **Leave out** everything private: names, addresses, serial numbers. Write `<meter>` for the meter's address, or
  `192.0.2.10`.
- **Try it** before you write it. A script or a simulated meter shows quickly whether a step works.

A new page needs a line in `_Sidebar.md`, one in the list on [Home](Home), and one in `tools/sources.tsv`. Do not rename
a page: its name is its address, and other sites link to it.

**See also:** [Development workflow](Development-workflow), [Engineering notes](Engineering-notes)
