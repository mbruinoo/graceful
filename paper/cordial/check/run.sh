#!/bin/sh
cd "$(dirname "$0")" && python3 short_proof.py && python3 short_proof.py no-gadget | tail -1
