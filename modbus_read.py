#!/usr/bin/env python3
"""Read a single Modbus RTU address range from a serial device."""

import argparse
import sys

from pymodbus.client import ModbusSerialClient


READ_FUNCTIONS = {
    "coils": ("read_coils", 2000),
    "discrete-inputs": ("read_discrete_inputs", 2000),
    "holding-registers": ("read_holding_registers", 125),
    "input-registers": ("read_input_registers", 125),
}


def parse_args():
    parser = argparse.ArgumentParser(
        description="Read one range from a Modbus RTU device; this tool sends no writes."
    )
    parser.add_argument("--port", required=True, help="Serial port, e.g. COM3 or /dev/ttyUSB0")
    parser.add_argument(
        "--type",
        required=True,
        choices=READ_FUNCTIONS,
        help="Modbus data type to read",
    )
    parser.add_argument(
        "--address",
        required=True,
        type=int,
        help="Zero-based Modbus address (use the PLC manual for address mapping)",
    )
    parser.add_argument("--count", required=True, type=int, help="Number of items to read")
    parser.add_argument("--unit-id", type=int, default=1, help="Modbus unit ID (default: 1)")
    parser.add_argument("--baudrate", type=int, default=9600, help="Serial baud rate (default: 9600)")
    parser.add_argument(
        "--parity", choices=("N", "E", "O"), default="E", help="Serial parity (default: E)"
    )
    parser.add_argument("--stopbits", type=int, choices=(1, 2), default=1)
    parser.add_argument("--timeout", type=float, default=2.0, help="Response timeout in seconds")
    args = parser.parse_args()

    max_count = READ_FUNCTIONS[args.type][1]
    if not 1 <= args.count <= max_count:
        parser.error(f"--count must be between 1 and {max_count} for {args.type}")
    if not 0 <= args.address <= 65535 or args.address + args.count > 65536:
        parser.error("--address and --count must fit in the 0..65535 Modbus address range")
    if not 1 <= args.unit_id <= 247:
        parser.error("--unit-id must be between 1 and 247")
    if args.baudrate <= 0:
        parser.error("--baudrate must be positive")
    if args.timeout <= 0:
        parser.error("--timeout must be positive")
    return args


def main():
    args = parse_args()
    client = ModbusSerialClient(
        port=args.port,
        framer="rtu",
        baudrate=args.baudrate,
        bytesize=8,
        parity=args.parity,
        stopbits=args.stopbits,
        timeout=args.timeout,
    )

    try:
        if not client.connect():
            print(f"Could not open serial port {args.port}", file=sys.stderr)
            return 1

        method_name, _ = READ_FUNCTIONS[args.type]
        response = getattr(client, method_name)(
            address=args.address,
            count=args.count,
            slave=args.unit_id,
        )
        if response.isError():
            print(f"Modbus read failed: {response}", file=sys.stderr)
            return 1

        values = (
            response.bits[: args.count]
            if args.type in ("coils", "discrete-inputs")
            else response.registers
        )
        for offset, value in enumerate(values):
            print(f"{args.address + offset}: {int(value) if isinstance(value, bool) else value}")
        return 0
    except (OSError, ValueError) as error:
        print(f"Read failed: {error}", file=sys.stderr)
        return 1
    finally:
        client.close()


if __name__ == "__main__":
    raise SystemExit(main())
