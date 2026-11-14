# Volume V calculation tools for agents

[tools.json](tools.json) describes two tools on the existing V.8 exact
calculation module. Inputs and outputs are JSON on standard streams.
Run in the Python environment described in the candidate reader guide.

```sh
printf '%s\n' '{"scale":"3","gw":[["5/9","-11/72"]]}' | python tool.py inverse
python example.py
```

The example retrieves the winding convention, inverts a new coefficient
table, checks the recovered values against an independent genus-zero
calculation and replays the forward map. Inverse returns rational
candidates and the positions of any noninteger entries. Its domain is a
finite connected positive-degree series on one free ray. A successful
round trip verifies the arithmetic and leaves state existence and other
physical premises to the reader.
