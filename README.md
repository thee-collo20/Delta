# DVP-80EH timer sequence

The mnemonic program below is the requested reference for a Delta DVP-80EH.
It uses three timers and drives output `Y0`. It is plain text, not a native
WPLSoft/ISPSoft project file; enter the instructions in a project for the exact
CPU variant.

```text
LD   M1000
TMR  T0 K100
LD   T0
TMR  T1 K10
LD   T1
TMR  T2 K600
LD   M1000
ANI  T0
LD   T1
ANI  T2
ORB
OUT  Y0
END
```

`M1000` is an always-on special relay. `ANI` uses an inverted contact, and
`ORB` joins the two preceding logic blocks in parallel before driving `Y0`.
Timer time bases vary by timer number and CPU variant; check the DVP-80EH manual
to determine the actual delays for `T0`, `T1`, and `T2`.

**Output warning:** `Y0` is a physical PLC output. Keep its terminal
disconnected from external loads while testing this program. If connected
later, verify the output type, wiring, and controlled equipment before putting
the PLC in RUN.

## Run and observe

1. Create a WPLSoft project for the exact DVP-80EH CPU variant and enter the
   instructions in the instruction-list editor, or build equivalent ladder
   rungs.
2. Before downloading anything to a second-hand PLC, use WPLSoft to read/upload
   its existing program and save a backup. Do not write the demo unless you
   intend to replace the current program.
3. If you choose to run the demo, keep external loads disconnected, put the
   PLC in RUN, and monitor `T0`, `T1`, `T2`, and `Y0` online.

## Read existing data over Modbus RTU

`modbus_read.py` performs one read-only Modbus RTU request. It does not write
coils or registers, change PLC settings, or scan addresses automatically.
Install Python 3 and the dependencies with:

```sh
python -m pip install -r requirements.txt
```

Before connecting, confirm that the selected PLC serial port is configured for
Modbus RTU, and identify its unit ID, baud rate, parity, stop bits, and the
Modbus address mapping from the manual or existing project. The default serial
settings are 9600 baud, 8 data bits, even parity, one stop bit, and unit ID 1;
they must match the PLC. Use the correct RS-232/USB adapter and operating
system port name.

This reads Modbus data values only; it does not retrieve or back up the PLC's
ladder program. Use WPLSoft's read/upload function to preserve the existing
program before making changes.

For example, to read ten holding registers beginning at zero-based Modbus
address 0:

```sh
python modbus_read.py --port COM3 --type holding-registers --address 0 --count 10
```

On Linux, use the device path instead, for example
`--port /dev/ttyUSB0`. Other supported read types are `input-registers`,
`coils`, and `discrete-inputs`. Addresses are zero-based Modbus protocol
addresses, not PLC `D`/`M` device labels or `4xxxx` reference numbers; translate
using the correct DVP-80EH and port documentation. Start with a known, permitted
address range and a small count. A timeout or Modbus exception can mean the
serial settings, port, unit ID, or address mapping is wrong.
