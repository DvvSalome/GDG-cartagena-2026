import cirq

q0, q1 = cirq.LineQubit.range(2)
circuit = cirq.Circuit(
    cirq.H(q0),         # superposition
    cirq.CNOT(q0, q1),  # entangle
    cirq.measure(q0, q1, key="m"),
)
result = cirq.Simulator().run(circuit, repetitions=1000)
print(result.histogram(key="m"))  # {0: ~500, 3: ~500} -> 00 y 11
