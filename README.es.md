# ARA 1614 · Laboratorio de Movimiento de Proyectiles

**English** · [Português](README.pt-BR.md) · [Español](README.es.md)

![ARA 1614 demo](assets/demo.gif)

<img src="assets/logo.svg" alt="ARA 1614 logo" width="96" align="left">

**Alcance, ápice y tiempo de vuelo de un lanzamiento ajustable.**

Laboratorio de Movimiento de Proyectiles is a local, private Python agent (launch trajectory arc, accent #fbbf24). Interfaz trilingüe: inglés por defecto, portugués y español en el selector visible EN/PT/ES, preferencia guardada en `localStorage`.
Everything runs on your machine: no account, no telemetry, no external
network, zero dependencies (standard library only), server bound to
`127.0.0.1:16140`.

<br clear="left">

![Interfaz](assets/print.png)

## Qué hace

Entradas:
- `speedMps` — Velocidad de lanzamiento (m/s), demo 20, range 0.1–1000
- `angleDeg` — Ángulo de lanzamiento (°), demo 45, range 0–90
- `heightM` — Altura de lanzamiento (m), demo 2, range 0–10000
- `gravity` — Gravedad (m/s²), demo 9.81, range 0.1–100

Salidas:
- `range` — Alcance (m)
- `maxHeight` — Altura máxima (m)
- `flightTime` — Tiempo de vuelo (s)
- `vx` — Velocidad horizontal (m/s)
- `vy` — Velocidad vertical inicial (m/s)

![Gráfico generado por el agente](assets/grafico.svg)

## Ejemplo real (demo determinística)

```console
$ ./bin/ara1614 demo
ARA 1614 Projectile Motion Lab — demo (2026-12-18)
  range = 42.6852 m
  maxHeight = 12.1937 m
  flightTime = 3.0183 s
  vx = 14.1421 m/s
  vy = 14.1421 m/s
```

## Cómo ejecutarlo

```console
./bin/ara1614 demo
./bin/ara1614 calculate exemplo/input.json
./bin/ara1614 grafico assets/grafico.svg
./bin/ara1614 serve   # http://127.0.0.1:16140
./bin/ara1614 --version
```

`--lang en|pt|es` is accepted on the CLI demo heading.

## API

- `GET /api/health` → `{"ok":true,"agente":"ara1614","porta":16140}`
- `GET /api/demo` → demo input and values
- `POST /api/calculate` with the JSON inputs above → `{"values":[...]}`

## Pruebas

```console
make check
```

Tests cover the physics core against known values, input validation,
the trilingual page (same i18n key set in EN/PT/ES, selector and saved
preference), the three linked READMEs, and the deterministic chart diff.

## Privacidad

Local-first: inputs never leave the machine, the server listens only on
`127.0.0.1:16140`, and there are no external requests, CDNs or telemetry.

## Límites honestos

Sin arrastre del aire, viento ni relieve: los proyectiles reales vuelan menos y caen más inclinados. Educational model, not a substitute for professional
measurement, engineering sign-off or official guidance.

## Licencia

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
