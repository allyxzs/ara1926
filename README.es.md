# ARA 1926 — Cocktail Balance Lab

[English](README.md) · [Português](README.pt-BR.md) · **[Español](README.es.md)**

![demo](assets/demo.gif)

<img src="assets/logo.svg" alt="ARA 1926 logo" width="96">

> Dulce, ácido, amargo, dilución — pesado como laboratorio, probado como bar.

## Qué hace

Cocktail Balance Lab modela una receta como índices ponderados de dulce/ácido/amargo más la dilución del método (agitado, removido o directo), estima el ABV final tras el agua del hielo y puntúa qué tan cerca está la razón dulce:ácido de la zona clásica de equilibrio — con un ajuste concreto cuando se inclina.

- Índices ponderados de dulce / ácido / amargo desde tus notas 0–10
- Modelo de dilución por método (agitado 30%, removido 22%, directo 10%) y ABV final estimado
- Puntuación de equilibrio con corrección concreta (acidez, jarabe, dilución)
- Panel, CLI y API JSON local trilingües EN/PT/ES; cero dependencias

Demo offline determinista (datos ficticios fijos):

```bash
./bin/ara1926 demo
```

```json
{
  "method": "shaken",
  "verdict": "balanced",
  "tip": "hold the recipe; adjust only by taste",
  "score": 100,
  "volumeMl": 100.0,
  "dilutionWaterMl": 30.0,
  "finalVolumeMl": 130.0,
  "finalAbv": 20.0,
  "indices": {
    "sweet": 2.85,
    "sour": 2.45,
    "bitter": 0.9
  },
  "sweetSourRatio": 1.16,
  "kpis": [
  ...
}
```

Captura del panel local:

![print](assets/print.png)

Gráfico generado por la propia herramienta (comando `grafico`, reproducible byte a byte):

![grafico](assets/grafico.svg)

## Cómo ejecutarlo

```bash
./bin/ara1926 --version
./bin/ara1926 demo
./bin/ara1926 balance exemplo/margarita.json
./bin/ara1926 grafico assets/grafico.svg
./bin/ara1926 serve   # http://127.0.0.1:19260
```

Luego abre el panel, o llama a la API:

```bash
curl http://127.0.0.1:19260/api/health
curl http://127.0.0.1:19260/api/demo
curl -X POST http://127.0.0.1:19260/api/balance -H 'content-type: application/json' -d @exemplo/margarita.json
```

## API (solo local)

- `GET /api/health` → `{"ok":true,"agente":"ara1926","porta":19260}`
- `GET /api/demo` → deterministic demo result
- `POST /api/balance` → analysis of the JSON you send (see `exemplo/margarita.json`)

## Pruebas

```bash
make check
```

## Privacidad

Todo se ejecuta en tu máquina, enlazado solo a `127.0.0.1`. Sin cuentas, sin telemetría, sin llamadas de red externas, cero dependencias (solo biblioteca estándar).

## Límites honestos

Límites honestos: este laboratorio trata de bebidas alcohólicas y es solo para adultos en edad legal para beber — bebe con responsabilidad, nunca conduzcas después de beber y trata el ABV/la dilución como estimaciones (hielo, temperatura y técnica varían). Dulce/ácido/amargo son tus notas de 0–10, no mediciones. Una receta equilibrada en papel aún necesita tu paladar.

## Licencia

MIT — ver [LICENSE](LICENSE). Copyright (c) 2026 allyxzs.
