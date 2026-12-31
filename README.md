# Forma CPU 4.0

[Skill para Muse](forma-cpu/SKILL.md) · [Estúdio interativo](forma-cpu/references/studio.md) · [Geometria](forma-cpu/references/forma.md)

[Pesquisa no oppaiXiv e testes de movimento](forma-cpu/references/oppaixiv.md)

[Biblioteca de assets, créditos e ensaios](forma-cpu/references/assets.md) · Anatomia em camadas, dois rigs MIT, teste opcional de tecido Physika e ajustes de movimento secundário.

O HTML contém duas malhas. Booboink abre por padrão com as cinco partes do [modelo MIT de SlimeCodex](https://github.com/SlimeCodex/Booboink/tree/cad0cb95ab4d29d7bbd499ac45cdf587d77e9e27), cores próprias e movimento guiado pelos pesos originais. Torso 360° é a base fechada redesenhada que gera OBJ e GLB. Se você editar a forma via configuração ou pincel, o HTML abrirá no torso personalizado.

## Mensagem para o Muse

> Revise e atualize a skill Forma CPU 4.0 a partir de https://github.com/ximbica12/ximbica12.github.io/tree/muse-forma-cpu/forma-cpu . Copie a pasta completa incluindo assets/booboink.glb, assets/Booboink-MIT.txt e todos os scripts. Leia references/assets.md e references/oppaixiv.md, rode node scripts/test-motion.cjs e compare duas configurações alterando apenas o amortecimento. Preserve os projetos e personalizações. Siga references/studio.md. Gere uma base nova com braços curtos sem reutilizar o OBJ ou os parâmetros antigos. Teste o HTML interativo em CPU e entregue studio.html, GLB, OBJ e as seis vistas.

## Teste local

Dentro de forma-cpu, com Python 3.12, NumPy, SciPy e Pillow em Linux, escolha uma pasta de saída inédita.

```sh
python3 scripts/forma.py "$HOME/workspace/forma-teste-03" --studio --motion
```

Abra delivery/studio.html no navegador. A malha e os controles funcionam localmente. Use uma grade de 94 × 94 como configuração de amostragem para prévias leves conforme o guia. A versão detalhada serve para revisão de forma. A simulação interativa usa molas e contato aproximado. O GLB reproduz apenas uma resposta amortecida predefinida.
