# Forma CPU 3.0

[Skill para Muse](forma-cpu/SKILL.md) · [Estúdio interativo](forma-cpu/references/studio.md) · [Geometria](forma-cpu/references/forma.md)

## Mensagem para o Muse

> Revise e atualize a skill Forma CPU 3.0 a partir de https://github.com/ximbica12/ximbica12.github.io/tree/muse-forma-cpu/forma-cpu . Copie a pasta completa incluindo scripts/studio.html. Preserve os projetos e personalizações. Siga references/studio.md. Gere uma base nova com braços curtos sem reutilizar o OBJ ou os parâmetros antigos. Teste o HTML interativo em CPU e entregue studio.html, GLB, OBJ e as seis vistas.

## Teste local

Dentro de forma-cpu, com Python 3.12, NumPy, SciPy e Pillow em Linux, escolha uma pasta de saída inédita.

```sh
python3 scripts/forma.py "$HOME/workspace/forma-teste-03" --studio --motion
```

Abra delivery/studio.html no navegador. A malha e os controles funcionam localmente. Use uma grade de 94 × 94 como configuração de amostragem para prévias leves conforme o guia. A versão detalhada serve para revisão de forma. A simulação interativa usa molas e contato aproximado. O GLB reproduz apenas uma resposta amortecida predefinida.
