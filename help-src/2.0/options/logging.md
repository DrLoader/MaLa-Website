title: Credits, Help and Logging
menu: Credits, Help and Logging
order: 110

The **Credits, Help and Logging** tab has the credits, links to this website and the forum, and the setting for MaLa's log file.

![Credits, Help and Logging. In a beta the logging level is locked at Debug.](logging.png)

## The log file {#log}

MaLa writes what it does to `MaLa.log` in its own folder. When the file gets big, MaLa starts a new one and keeps the older ones as `MaLa.1.log` to `MaLa.4.log`.

| Logging Level | What is written |
|---|---|
| **Normal** | Errors, and the changes you confirm. A few lines per session. |
| **Debug** | Everything MaLa does. Use it when you report a problem. |

In a MaLa 2.0 beta the level is locked at **Debug**, so every tester's log is a full one.

## Reporting a problem {#report}

1. Set the level to **Debug** and press OK.
2. Make the problem happen again.
3. Email `MaLa.log` (and `MaLa.1.log` to `MaLa.4.log`, if they are there) to [malatesters@malafe.net](mailto:malatesters@malafe.net).

Please say:

- what happened, and what you expected instead
- how to make it happen again, as best you can
- your Windows version, and the emulator or tool you were using
- MaLa's version: it's at the bottom left of Options, and at the start of each run in the log

If the problem happened the **first** time MaLa 2.0 started on your settings, send the log from that run before starting MaLa again. Some problems only show once.

More help: [Troubleshooting and FAQ](/help/2.0/faq/).

## Credits {#credits}

MaLa was written by Stefan "swindus" Windus and is maintained by Simon "Loadman" Loader. The credits box names everyone who has helped, and the libraries MaLa uses; the full licences are in `LICENSES.txt` in the download.
