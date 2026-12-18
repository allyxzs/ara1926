# ARA 1926 — Cocktail Balance Lab

[English](README.md) · **[Português](README.pt-BR.md)** · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" alt="ARA 1926 logo" width="96">

> Doce, ácido, amargo, diluição — pesado como laboratório, provado como bar.

## O que faz

O Cocktail Balance Lab modela uma receita como índices ponderados de doce/ácido/amargo mais a diluição do método (batido, mexido ou montado), estima o ABV final após a água do gelo e pontua o quão perto a razão doce:ácido está da zona clássica de equilíbrio — com um ajuste concreto quando pende.

- Índices ponderados de doce / ácido / amargo a partir das suas notas 0–10
- Modelo de diluição por método (batido 30%, mexido 22%, montado 10%) e ABV final estimado
- Pontuação de equilíbrio com correção concreta (acidez, xarope, diluição)
- Painel, CLI e API JSON local trilíngues EN/PT/ES; zero dependências

Demo offline determinística (dados fictícios fixos):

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

Print do painel local:

![print](assets/print.png)

Gráfico gerado pela própria ferramenta (comando `grafico`, reproduzível byte a byte):

![grafico](assets/grafico.svg)

## Como rodar

```bash
./bin/ara1926 --version
./bin/ara1926 demo
./bin/ara1926 balance exemplo/margarita.json
./bin/ara1926 grafico assets/grafico.svg
./bin/ara1926 serve   # http://127.0.0.1:19260
```

Depois abra o painel, ou chame a API:

```bash
curl http://127.0.0.1:19260/api/health
curl http://127.0.0.1:19260/api/demo
curl -X POST http://127.0.0.1:19260/api/balance -H 'content-type: application/json' -d @exemplo/margarita.json
```

## API (só local)

- `GET /api/health` → `{"ok":true,"agente":"ara1926","porta":19260}`
- `GET /api/demo` → deterministic demo result
- `POST /api/balance` → analysis of the JSON you send (see `exemplo/margarita.json`)

## Testes

```bash
make check
```

## Privacidade

Tudo roda na sua máquina, ligado só em `127.0.0.1`. Sem contas, sem telemetria, sem chamadas de rede externa, zero dependências (só biblioteca padrão).

## Limites honestos

Limites honestos: este laboratório trata de bebidas alcoólicas e é só para adultos em idade legal para beber — beba com responsabilidade, nunca dirija depois de beber e trate ABV/diluição como estimativas (gelo, temperatura e técnica variam). Doce/ácido/amargo são suas notas de 0–10, não medições. Uma receita equilibrada no papel ainda precisa do seu paladar.

## Licença

MIT — veja [LICENSE](LICENSE). Copyright (c) 2026 allyxzs.
