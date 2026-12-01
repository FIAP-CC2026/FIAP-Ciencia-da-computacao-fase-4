# SIGIC - Aurora Siger

Sistema de gerenciamento da infraestrutura da colônia, feito em Python puro. A base marciana vira um grafo: os módulos são os vértices e as conexões entre eles são as arestas, com a distância em metros como peso.

## Como rodar

```
python codigo_fonte.py
```

## Arquivos

```
codigo_fonte.py                     menu, consulta de módulos e simulações (arquivo principal)
arquivos_auxiliares/
  dados_colonia.py                  módulos e conexões da rede
  rede.py                           lista e matriz de adjacência, Dijkstra
  exploracao.py                     BFS, DFS, conectividade e conexões críticas
  modelagem_energia.py              perda de energia, eficiência, crescimento do consumo
rede_colonia.pdf                    desenho da rede
link_video.txt                      link do vídeo no YouTube
```

## A rede

| Código | Módulo | Consumo (kWh/dia) | Prioridade | Status |
|---|---|---|---|---|
| ARM | Armazenamento de energia | 15 | 5 | ativo |
| CTR | Centro de controle | 40 | 5 | ativo |
| OXI | Produção de oxigênio | 80 | 5 | ativo |
| HAB | Habitação | 60 | 4 | ativo |
| MED | Suporte médico | 35 | 4 | ativo |
| AGR | Agricultura | 70 | 3 | manutenção |
| LAB | Laboratório científico | 50 | 2 | ativo |
| COM | Comunicação | 30 | 3 | alerta |

Conexões: ARM-CTR 80, ARM-OXI 60, ARM-HAB 120, OXI-HAB 50, HAB-MED 40, HAB-AGR 90, CTR-LAB 70, CTR-MED 110, LAB-AGR 100, CTR-COM 60.

O armazenamento fica no centro, ligado direto aos módulos de sobrevivência (oxigênio, habitação e controle). A comunicação depende só do centro de controle, então essa conexão é um ponto crítico da rede.

## Equipe

- Gabriel Ferreira da Silva, RM574677
- José Kauan Medeiros Machado, RM574820
- Murilo Ribeiro Falconeri, RM576351
- Gustavo Rocha Caxias, RM576609
