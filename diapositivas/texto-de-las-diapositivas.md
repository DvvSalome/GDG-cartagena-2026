# Charla: Qué es la computación cuántica y por qué deberías empezar a aprenderla

DevFest Cartagena 2026 · Salome Arboleda

Texto de cada diapositiva (sin notas del presentador ni fotos).

## 1. cover

Cartagena
Qué es la computación cuántica y por qué deberías empezar a aprenderla
Salome Arboleda
Desarrolladora · Medellín

## 2. sec1

01
¿Como llegue a la cuantica?
desde el colegio, un poco de mi trayectoria

## 3. tendencia

Mi trayectoria
una fotito en el colegio :)

## 4. roadmaps

Mi trayectoria
Yo solo estudiaba lo que decían los roadmaps.
Qué se pide
Lo que piden las vacantes

Qué paga
El sueldo

Me agoté
Y dejé de estudiar unos meses

## 5. semilleros

Mi trayectoria
Semilleros
donde encontre la computacion cuantica c:

## 6. quien-soy

Quién soy
Salome Arboleda
Desarrolladora software

Medellín, Colombia

## 7. mapa

El mapa
Hoy te llevas tres cosas.
Qué es
Sin física, desde lo que ya conoces

Cómo se programa
Puertas, código y algoritmos reales

Una pregunta
Para que te la lleves

Con código de verdad: corre en tu laptop.

## 8. sec2

02
Qué es
La computación cuántica, desde lo que ya conoces

## 9. que-es

Qué es
Computación cuántica: calcular con las reglas de la física cuántica.
fisica subatomica , problemas complejos
Y se programa: con puertas, circuitos y código.

## 10. puente

Qué es
De lo que ya conoces a la cuántica.
Computador normal
Cuántica
Bit: 0 o 1

Qubit: mezcla de 0 y 1

Siempre el mismo resultado

Resultado probabilístico: lo corres muchas veces

Una CPU hace casi todo

Una QPU ayuda con ciertos problemas

## 11. ya-paso

Según Google · 2025
13.000×
más rápido que un supercomputador

## 12. bit

El bit
Un bit es una moneda que ya cayó.
0 o 1. Todo lo que hacemos en código vive aquí.

## 13. qubit

El qubit
Un qubit es una moneda girando.
Mientras gira no es 0 ni 1: es una mezcla de los dos. Eso se llama superposición.
Es una analogía: lo que realmente tiene un qubit son amplitudes, no una moneda.

## 14. medir

Medir
Medir es dejarla caer.
Solo ves un resultado, 0 o 1. La mezcla desaparece.
No prueba todas las respuestas a la vez.

## 15. resultado

Normal vs cuántica
Cada vez que corres, ¿qué sale?
Computador normal
2 + 2 = 4
Siempre el mismo resultado.

Cuántica
00

49%

11

47%

01

2%

10

2%

Lo corres muchas veces y miras qué sale más.

## 16. porque

Por qué
¿Por qué no sale siempre lo mismo?
1. Antes de medir
No es un 0 o un 1: es un estado hecho de amplitudes. Se pueden combinar e interferir entre sí.

2. Las compuertas
Cada compuerta cambia las amplitudes, y con ellas la probabilidad de cada resultado. Con H: (1/√2)² = 50%.

3. El ruido
El hardware no es perfecto: el entorno y las compuertas con error alteran lo esperado. Por eso aparece el 2% de 01 y 10.

4. Por eso lo corres muchas veces y miras la distribución.

## 17. demo

Mini demo
Mil corridas del mismo circuito.

[simulación interactiva]
Simulación ilustrativa con las probabilidades de la diapositiva anterior (00 49%, 11 47%, 01 y 10 2%). No es una corrida en hardware real.

## 18. interferencia

Interferencia
Interferencia: lo malo se cancela.
El truco es diseñar el circuito para que las respuestas incorrectas se cancelen y la correcta se sume.
Analogía con ondas: lo que realmente se suma y se resta son las amplitudes del qubit.

## 19. entrelazamiento

Entrelazamiento
Entrelazamiento: dos monedas conectadas.

No se mandan mensajes: es una correlación que construyes con el circuito.

## 20. sec3

03
Cómo se programa
Puertas, código y algoritmos

## 21. puertas

Cuántica · por dentro
Un circuito es una receta de puertas.
X
Voltea
0 pasa a 1 y 1 pasa a 0. Es el NOT de siempre.

H
Pone en superposición
Hadamard: de 0 hace «mitad 0, mitad 1».

CNOT
Conecta dos qubits
Voltea el segundo si el primero es 1. Así se entrelaza.

Pocas piezas, muchas combinaciones. Como Lego.

## 22. codigo

Código
Tu primer circuito: 8 líneas.
import cirq
q0, q1 = cirq.LineQubit.range(2)
circuit = cirq.Circuit(
cirq.H(q0),         # superposition
cirq.CNOT(q0, q1),  # entangle
cirq.measure(q0, q1, key="m"),
)
result = cirq.Simulator().run(circuit, repetitions=1000)
print(result.histogram(key="m"))
# Counter({0: ~500, 3: ~500}) -> 00 or 11
Cirq corre en tu laptop, gratis.
Mil ejecuciones: solo 00 o 11.

## 23. grover

Algoritmo · 3
Grover: buscar con √N pasos.
Buscas un elemento en una lista sin orden. Un empujón: no es magia.
Lista de 1.000.000 de elementos
Clásico
~1.000.000 intentos

Cuántico
~1.000 intentos

Ventaja cuadrática: útil, pero modesta.

## 24. sec4

04
Para qué sirve
Tres familias de problemas y ejemplos reales

## 25. sirve

Para qué sirve
Tres familias de problemas.
Simular la naturaleza
Moléculas, materiales, química

Búsqueda y criptografía
Algoritmos específicos, como Grover

Optimización
Se investiga; la ventaja aún está por demostrar

## 26. qml

Ejemplo real · IA
¿Y el machine learning cuántico?
Lo que se probó
Google, 2022: un modelo aprendió de experimentos cuánticos con 10.000 veces menos mediciones que uno clásico.

Cómo
20 qubits de datos, 40 en total, en el chip Sycamore.

La verdad
Era un experimento diseñado para ese fin. No es un ChatGPT cuántico.

Hoy: aprender de datos cuánticos, no de tu CSV.

Fuente: Google Research, “Quantum Advantage in Learning from Experiments” (2022).

## 27. dinero

Ejemplo real · finanzas
Los bancos ya están probando.
JPMorgan + Quantinuum
1. Qué: generaron números aleatorios y certificaron que lo eran (Nature, 2025).
2. Cómo: 56 qubits, 71.313 bits.
3. Para qué: criptografía. Un PC usa fórmulas; aquí se comprueba que no hay patrón.
Demostración, no servicio en producción.

HSBC + IBM
1. Qué: predecir si una cotización de bonos se ejecuta (2025).
2. Resultado: hasta 34% mejor que técnicas clásicas.
3. Ojo: lo dice el banco, y «hasta» es el mejor caso, no el promedio.

4. Pruebas reales, pero aún no es el día a día.
Fuentes: Nature (mar. 2025); comunicado HSBC–IBM (sep. 2025); resumen en qntonsol.com.

## 28. aviones

Ejemplo real · aviones
Cuántica en aviones.
1. Cargar el avión
IonQ (2025): ubicar la carga sin pasarse de peso ni descuadrar el avión.
12 a 28 qubits, casos pequeños.

2. Diseñar alas
La U. de Hamburgo ganó el reto Airbus–BMW 2024.
Método híbrido: ruido y eficiencia aerodinámica.

3. Más liviano
TU Delft: ordenar las capas de fibra de carbono.
Menos peso, menos combustible.

4. Ojo: es investigación. Ninguna está en operación todavía.

Fuentes: Airbus (abr. y dic. 2024); arXiv 2504.01567 (carga de aviones, IonQ).

## 29. sensores

Ejemplo real · aviones
Un avión que navega sin GPS.
1. La prueba
Boeing, 2024: un avión real voló con sensores cuánticos de movimiento.

2. Por qué importa
El GPS se puede bloquear o fallar. Estos sensores no dependen de una señal externa.

3. El ojo
De km a metros es una proyección, no una medición hecha en vuelo.

Fuente: Boeing Innovation Quarterly, “Beyond GPS” (mar. 2025).

## 31. colombia

Aquí en Colombia
Y aquí ya se está haciendo.
1. Quipu
El primer computador cuántico instalado en el país, en la U. de los Andes.

2. Univalle
Semillero de unos 14 estudiantes.
Proyecto de clasificación de imágenes, en desarrollo.

3. Y tú
Con Cirq o Qiskit, gratis, desde tu laptop.
Sin esperar a que llegue a tu empresa.

4. Aprenderlo no requiere un doctorado ni una máquina.

Fuentes: Computer Weekly en español; Impacto TIC (Univalle).

## 32. semaforo

El semáforo
¿Qué tan real es?
1. Ya pasó
· Números aleatorios certificados
· Moléculas medidas (prueba de concepto)
· Aprender con 10.000× menos mediciones

2. En pruebas
· Finanzas
· Química y materiales
· Aviación
· Optimización

3. Todavía no
· Romper el cifrado de internet
· Un ChatGPT cuántico
· Reemplazar tu laptop

4. Si dicen «ya lo cambió todo» o «es humo»: este semáforo.

## 33. sec5

05
Los retos
Willow y el problema del ruido

## 34. willow

Willow, el chip de Google
105
qubits superconductores

## 35. ruido

Google · el reto
El problema: las máquinas se equivocan.
Sin corrección
Cada operación puede fallar. Un cálculo largo acumula errores hasta que el resultado es basura.

Con corrección de errores
Varios qubits físicos forman uno lógico. Google mostró en 2024 que, al agrandar el código, los errores bajan en vez de subir.

## 36. pregunta

Para pensar
¿Cuándo fue la última vez que aprendiste algo solo porque te dio curiosidad?
No hace falta que respondas en voz alta.

## 37. reflexion-cuantica

La reflexión
Con la cuántica pasa igual.
Dentro de la caja
Lo que pide el trabajo y lo que está en tendencia.
Útil, con salida laboral clara.

Fuera de la caja
La computación cuántica.
Sin promesa de trabajo. Entretenida, retadora y gratis para empezar.

## 38. cierre

Para terminar
Las tendencias caducan. La curiosidad se acumula.
Lee la guía de Cirq

quantumai.google/cirq

Repasa álgebra lineal
Vectores y matrices

Corre tu primer circuito
El de 8 líneas, en tu laptop

Aprende lo que te da curiosidad.

## 39. gracias

Cartagena
Gracias.
Pregúntenme lo que quieran. Soy Salome.
github.com/DvvSalome
linkedin.com/in/salomé-arboleda

## 40. fuentes

Dónde verificar todo esto.
Google · Quantum Echoes (13.000×, moléculas)
blog.google/innovation-and-ai/technology/research/quantum-echoes-willow-verifiable-quantum-advantage/

Google Research · QML, 10.000× menos mediciones
research.google/blog/quantum-advantage-in-learning-from-experiments/

Bancos: JPMorgan, HSBC (resumen con fechas y salvedades)
qntonsol.com/learn/banks-and-quantum-computing-pilots.html

Boeing · navegación cuántica sin GPS
boeing.com/innovation/innovation-quarterly/2025/03/beyond-gps-quantum-navigation-flight-test

Airbus · cuántica y descarbonización de la aviación
airbus.com/en/newsroom/stories/2024-04-is-quantum-computing-an-enabler-for-the-decarbonisation-of-aviation

Airbus y BMW · ganadores del Quantum Computing Challenge
airbus.com/en/newsroom/press-releases/2024-12-quantum-leaps-winners-of-airbus-and-bmw-groups-quantum-computing

Carga de aviones con IonQ (arXiv)
arxiv.org/abs/2504.01567

Colombia · Quipu y universidades
computerweekly.com/es/cronica/Colombia-y-la-region-avanzan-hacia-la-adopcion-de-la-computacion-cuantica

Colombia · semillero de Univalle
impactotic.co/tecnologia/univalle-y-computacion-cuantica-alistando-el-futuro-de-colombia/
