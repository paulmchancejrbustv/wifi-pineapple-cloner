# Offline Android/Termux training simulator

This standard-library Python program is a terminal-based demonstration, not an
Android APK or a virtual machine. It provides a fake `root@pineapple-sim` prompt
and mock device dashboard for offline training.

Run it in Termux or another Python 3 environment:

```sh
python app/pineapple_simulator.py
```

The simulator only responds to the exact commands shown by `help`. It never
starts a shell, invokes subprocesses, uses Termux, accesses Android root, reads
device files, installs modules, or connects to a network. All device, firmware,
interface, and privilege details are fictional demonstration output.
