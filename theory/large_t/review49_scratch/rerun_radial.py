"""Reapply the archived C evolution, angular readout, and tying experiment."""
import json
from pathlib import Path
import sys
import time

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scratch49"))
import angular
import edges
import radial
import stable
import tie
import numpy as np


def main():
    net = radial.Net("C", 16, 0.25)
    preparation = 0.0
    for step in range(32):
        start = time.process_time()
        net.step(step % 2)
        preparation += time.process_time() - start
        t = (step + 1) / 4
        if t not in (4, 8):
            continue
        start = time.process_time()
        norm, norm_ranks = angular.shell(net, -1, 16)
        escape, escape_ranks = angular.shell(net, 10, 16)
        control, _ = angular.shell(net, 1, 16)
        reading = time.process_time() - start
        print(json.dumps(dict(t=t, P10=escape / norm, P1=control / norm,
                              norm=norm * np.exp(2 * net.logscale), prep=preparation,
                              read=reading, chi=norm_ranks, chi10=escape_ranks)), flush=True)
        if t == 8:
            alternative, _ = stable.shell(net, 10, 16)
            alternative_norm, _ = stable.shell(net, -1, 16)
            print(json.dumps(dict(t=t, Cstar16=alternative / alternative_norm)), flush=True)
    tie.D = HERE
    tie.run("C")


if __name__ == "__main__":
    main()
