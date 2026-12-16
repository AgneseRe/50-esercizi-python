<div align="center">

<img src="assets/50-esercizi-python-banner.png" alt="50 esercizi Python: un percorso pratico per consolidare le basi e andare oltre con sicurezza" width="84%">

<br>
<br>

![Python](https://img.shields.io/badge/Python-3.10%2B-90C2F2?style=flat-square&logo=python&logoColor=white&labelColor=101C35)
![Esercizi](https://img.shields.io/badge/Esercizi-50-90C2F2?style=flat-square&labelColor=101C35)
[![Scarica PDF](https://img.shields.io/badge/Scarica-PDF-90C2F2?style=flat-square&labelColor=101C35)](https://github.com/AgneseRe/50-esercizi-python/releases/latest/download/50-esercizi-python.pdf)
![Stato](https://img.shields.io/badge/Stato-in%20corso-FFD43B?style=flat-square&labelColor=101C35)

**Un percorso pratico e graduale per consolidare le basi di Python.**<br>
Dalle strutture fondamentali alla programmazione a oggetti, con un'introduzione agli algoritmi di Machine Learning.

[Percorso](#percorso) · [Come iniziare](#come-iniziare) · [Struttura](#struttura-del-repository) · [Contributi](#contributi) · [Licenza](#licenza)

</div>

---

## Panoramica

Il repository raccoglie 50 esercizi, organizzati secondo un livello di difficoltà crescente. L'obiettivo è favorire un apprendimento graduale del linguaggio e consolidare via via le competenze acquisite. Ogni esercizio include una consegna chiara, un esempio di input dove previsto, indicazioni e suggerimenti utili per la risoluzione, oltre che una soluzione commentata.

## Percorso

Il materiale è organizzato in sei sezioni, ciascuna dedicata a uno specifico macroargomento. La sesta sezione è attualmente in fase di completamento.

| #  | Sezione                              | Esercizi   |
| -- | ------------------------------------ | :--------: |
| 01 | Variabili e operatori aritmetici     | 1-7        |
| 02 | Condizioni, operatori logici e cicli | 8-16       |
| 03 | Liste, tuple, set e dizionari        | 17-27      |
| 04 | Funzioni                             | 28-35      |
| 05 | Programmazione a oggetti             | 36-44      |
| 06 | Introduzione al Machine Learning     | 45-50      |

## Come iniziare

**Requisiti:** Python 3.10 o superiore.

```bash
# 1. Clona il repository
git clone https://github.com/AgneseRe/50-esercizi-python.git
cd 50-esercizi-python/soluzioni

# 2. (Consigliato) crea un ambiente virtuale
python -m venv .venv
source .venv/bin/activate        # su Windows: .venv\Scripts\activate

# 3. Installa le dipendenze, necessarie solo per la sezione 06
pip install -r requirements.txt
```

Per eseguire un esercizio:

```bash
python 01_variabili_operatori/perimetro_area.py
```

## Struttura del repository

```text
50-esercizi-python/
├── assets/                  # immagini e materiale grafico
├── docs/
│   ├── pages/
│   │   ├── page_001.webp
│   │   └── ...
│   └── index.html
├── soluzioni/               
│   ├── 01_variabili_operatori/
│   ├── 02_condizioni_cicli/
│   ├── 03_liste_tuple_set_dizionari/
│   ├── 04_funzioni/
│   ├── 05_programmazione_oggetti/
│   └── 06_machine_learning/
├── 50-esercizi-python.pdf
├── README.md
└── requirements.txt
```

## Contributi
Gli esercizi sono stati realizzati a scopo esclusivamente didattico e preparati e revisionati con la massima attenzione. Tuttavia, non si garantisce l'assenza di errori, imprecisioni o refusi. Il materiale ha finalità puramente formative e le soluzioni proposte rappresentano possibili approcci alla risoluzione dei problemi, senza pretesa di essere gli unici o necessariamente i più efficaci.

Eventuali segnalazioni di errori, suggerimenti o proposte di miglioramento sono benvenuti. Ogni contributo sarà apprezzato e rappresenterà un prezioso aiuto per migliorare la raccolta.

## Licenza
Il materiale è gratuito, liberamente consultabile e scaricabile per finalità di studio e apprendimento personale.