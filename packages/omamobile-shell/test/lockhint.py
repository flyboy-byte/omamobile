#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""omamobile-lockhint against a made-up compositor socket and busctl."""
import os
import runpy
import socket
import tempfile
import threading

m = runpy.run_path('bin/omamobile-lockhint', run_name='lockhint_under_test')
told = []
m['step'].__globals__['tell'] = lambda v: told.append(v) or True
os.environ.pop('HYPRLAND_INSTANCE_SIGNATURE', None)

with tempfile.TemporaryDirectory() as run:
    assert m['step'](run, None) is None and not told, 'no compositor says nothing'
    os.makedirs(f'{run}/hypr/x')
    server = socket.socket(socket.AF_UNIX)
    server.bind(f'{run}/hypr/x/.socket.sock')
    server.listen()
    answers = [b'{"locked": true}', b'{"locked": true}', b'nonsense', b'{"locked": false}']

    def serve():
        for answer in answers:
            c, _ = server.accept()
            with c:
                assert c.recv(64) == b'j/locked'
                c.sendall(answer)

    threading.Thread(target=serve, daemon=True).start()
    said = None
    for _ in answers:
        said = m['step'](run, said)
    assert told == [True, False], told
