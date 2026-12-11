# DVP-80EH internal timer demo

A first PLC exercise for a Delta DVP-80EH with only power and a PC connected.
It uses no physical inputs or outputs: the timer runs continuously and internal
relay `M0` alternates so it can be watched in the programming software.

## Program

Enter these instructions in order in a project for the exact DVP-80EH CPU
variant. In ladder form, each row is one rung:

```text
LD   M1000
TMR  T0 K10

LD   T0
ALT  M0

LD   T0
RST  T0

END
```

`M1000` is the always-on special relay. `T0` is the timer-completion contact;
when it becomes true, `ALT` changes `M0` and `RST T0` restarts the timer. On
models where `T0` has a 100 ms time base, `K10` gives about one second per
toggle (about a two-second full on/off cycle). Confirm the timer base in the
manual for the precise CPU variant.

`plc_demo.il` contains the same instruction sequence as a readable reference,
not a native WPLSoft/ISPSoft project file. If your software has no instruction
list editor, create the three rungs shown above.

## Run and observe

1. Create a project for the exact DVP-80EH model in Delta's compatible
   programming software and enter the program.
2. Compile, connect to the PLC, and write the program.
3. Put the PLC in RUN and monitor `M0` online. It should alternate without any
   field wiring.

No `Y` output is addressed, so this demo does not intentionally switch an
external output. Verify the CPU variant, communication cable, and timer details
against its manual before downloading.
