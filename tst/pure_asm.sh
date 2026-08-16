#!/usr/bin/env bash

objdump -d --no-addresses --no-show-raw-insn -M intel "$1" > "$2"
