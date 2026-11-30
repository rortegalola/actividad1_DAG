### Peor caso de A

| n | A recursiva CPU (ms) | A recursiva memoria (KiB) | B Hirschberg CPU (ms) | B Hirschberg memoria (KiB) | C tabular CPU (ms) | C tabular memoria (KiB) |
|---|---|---|---|---|---|---|
| 4 | 0.049 | 0.3 | 0.019 | 0.5 | 0.012 | 0.5 |
| 6 | 0.491 | 0.3 | 0.038 | 0.7 | 0.018 | 0.7 |
| 8 | 8.46 | 0.3 | 0.054 | 0.8 | 0.03 | 1.0 |
| 10 | 109 | 0.3 | 0.069 | 1.2 | 0.032 | 1.3 |
| 12 | 1.56e+03 | 0.3 | 0.097 | 1.3 | 0.048 | 1.7 |
| 14 | 2.26e+04 | 0.3 | 0.128 | 1.4 | 0.059 | 2.1 |

### Cadenas cortas

| n | A recursiva CPU (ms) | A recursiva memoria (KiB) | B Hirschberg CPU (ms) | B Hirschberg memoria (KiB) | C tabular CPU (ms) | C tabular memoria (KiB) |
|---|---|---|---|---|---|---|
| 8 | 0.491 | 0.7 | 0.065 | 0.8 | 0.028 | 1.0 |
| 12 | 20.3 | 0.8 | 0.097 | 1.3 | 0.037 | 1.7 |
| 16 | 1.69e+03 | 1.0 | 0.22 | 1.3 | 0.066 | 2.7 |
| 20 | >60s | - | 0.29 | 1.7 | 0.133 | 3.9 |
| 24 | >60s | - | 0.397 | 1.8 | 0.148 | 5.4 |

### Cadenas largas

| n | B Hirschberg CPU (ms) | B Hirschberg memoria (KiB) | C tabular CPU (ms) | C tabular memoria (KiB) |
|---|---|---|---|---|
| 250 | 29 | 10.5 | 15.6 | 505.3 |
| 500 | 109 | 20.6 | 58.6 | 2122.0 |
| 1000 | 516 | 53.5 | 219 | 11729.2 |
| 2000 | 2.28e+03 | 138.2 | 1.23e+03 | 54714.2 |
| 4000 | 9.28e+03 | 312.0 | 4.27e+03 | 234361.8 |

