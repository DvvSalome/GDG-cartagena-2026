# Qué es la computación cuántica y por qué deberías empezar a aprenderla

Charla de **Salome Arboleda** en el **DevFest Cartagena** (Google Developer Groups), 28 de noviembre de 2026.

## Qué hay aquí

| Carpeta | Contenido |
| --- | --- |
| [`diapositivas/`](diapositivas) | [`diapositivas.pdf`](diapositivas/diapositivas.pdf): la charla tal como se vio. [`texto-de-las-diapositivas.md`](diapositivas/texto-de-las-diapositivas.md): solo el texto. |
| [`guias/`](guias) | [`01-fuentes-y-temas.pdf`](guias/01-fuentes-y-temas.pdf): de dónde sale cada dato y qué estudiar de cada tema. [`02-material-de-estudio.pdf`](guias/02-material-de-estudio.pdf): ruta de 4 semanas, cursos, ejercicios, caso real y glosario. |
| [`codigo/`](codigo) | Los circuitos de la charla: entrelazamiento y Grover en Cirq, y Grover en OpenQASM para el IBM Composer. |
| [`fuentes.md`](fuentes.md) | Todas las fuentes y enlaces de estudio en texto. |

## Corre el código

```
pip install cirq
python codigo/bell_cirq.py     # 00 y 11, mitad y mitad
python codigo/grover_cirq.py   # siempre 11
```

Para hardware real, pega `codigo/grover.qasm` en el [IBM Quantum Composer](https://quantum.cloud.ibm.com/composer) y córrelo con el plan Open (gratis). En la charla salió 11 en 984 de 1024 shots (96%) en `ibm_kingston`.

Las barras de 49% / 47% / 2% / 2% de las diapositivas son ilustrativas.
