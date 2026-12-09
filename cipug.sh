#!/usr/bin/env bash

SCRIPT_DIR=$( cd -- "$( dirname -- "${BASH_SOURCE[0]}" )" &> /dev/null && pwd )

export PYTHONPATH=$SCRIPT_DIR
# use -u = unbuffered output. Otherwise output of python (print()) and tools that get called might not be in
# the correct order.
python3 -u -m cipug "$@"
