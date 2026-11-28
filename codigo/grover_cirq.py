# Grover con 2 qubits en Cirq: busca la respuesta 11 entre 00, 01, 10 y 11.
import cirq

q0, q1 = cirq.LineQubit.range(2)
circuit = cirq.Circuit(
    cirq.H.on_each(q0, q1),   # 1. superposición: 25% cada resultado
    cirq.CZ(q0, q1),          # 2. oráculo: marca 11 con un signo menos
    cirq.H.on_each(q0, q1),   # 3. difusor: amplifica la respuesta marcada
    cirq.X.on_each(q0, q1),
    cirq.CZ(q0, q1),
    cirq.X.on_each(q0, q1),
    cirq.H.on_each(q0, q1),
    cirq.measure(q0, q1, key="m"),  # 4. medir
)
print(circuit)
result = cirq.Simulator().run(circuit, repetitions=1000)
print(result.histogram(key="m"))  # Counter({3: 1000}) -> 3 en binario es 11
