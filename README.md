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
2. Compile, connect to the PLC, and write the program.
3. Keep external loads disconnected, put the PLC in RUN, and monitor `T0`,
   `T1`, `T2`, and `Y0` online.
