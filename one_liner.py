"""
Turn this into a onliner function
temps_celsius = [0, 20, 100]
temps_fahrenheit = []

for c in temps_celsius:
     f = (c * 9/5) + 32
     temps_fahrenheit.append(f)
"""


def c_to_f(temps):
    return [(i * 9/5) + 32 for i in temps]


print(c_to_f([0, 20, 100]))
