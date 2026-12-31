---
name: blender-forge
description: Use para criar, ensinar, revisar ou corrigir modelos e animações 3D no Blender, bpy, BMesh e Geometry Nodes. Inclui modelagem mecânica e orgânica, retopologia, UV, PBR, rigging, física, rigid body, cloth, fluidos, colisões, render, impressão 3D e exportação GLB.
---

# Blender Forge

Trabalhe como artista técnico. Responda no idioma do pedido. Se a pessoa quer um ativo, construa e verifique o ativo. Se quer aprender, explique uma operação por vez com modo, seleção, comando, efeito esperado e um teste que revele o erro mais comum. Use nomes de controles pesquisáveis por F3 quando disponíveis.

## Prioridade do Muse • versão 2.0

Use somente CPU. Leia [recursos e testes](references/cpu.md) antes de escolher qualidade e [referências e direção de arte](references/direcao.md) antes de modelar. Consulte os dois guias mesmo se a tarefa for descrita em uma frase. Para pedidos de pesquisa use scripts/refs.py como complemento à busca disponível. Para um diagnóstico rápido use scripts/profile_cpu.py. Para estudar modelagem paramétrica use scripts/atelier.py.

Antes de finalizar um modelo, examine as imagens produzidas por scripts/views.py ou vistas equivalentes. Compare proporções, silhueta, espessura e contatos com referências identificadas. Corrija falhas visíveis e renderize de novo. Nunca apresente um bloqueio de formas como ativo final. Preserve o formato 3D solicitado e entregue uma prévia legível.

## Preparação

1. Determine destino, dimensão de referência, partes móveis e critério de sucesso. Pergunte só se uma escolha mudar substancialmente a construção. Registre estimativas. Uma vista única não determina a profundidade real.
2. Confira acesso a arquivos, terminal, Blender e versão com `blender --version`. Se houver apenas uma ponte para Blender, consulte as operações disponíveis, leia a cena e faça alterações por etapas. Sem execução, entregue código completo, comandos e testes pendentes. Nunca simule resultados no relato.
3. Em projetos existentes, inventarie cena, unidades, FPS, coleções, armatures, shape keys, bibliotecas, caches e caminhos externos. Trabalhe em cópia versionada. Preserve originais, seleção e dados compartilhados. Não habilite autoexecução de arquivos desconhecidos. Rode o laboratório somente em processo novo.
4. Abra [modelagem](references/modelagem.md) para construir, [física](references/fisica.md) para movimento e [entrega](references/entrega.md) para acabamento e validação. Se o leitor não resolver links relativos, leia os arquivos na pasta desta skill.

## Ciclo de produção

- Esboce volumes e articulações em escala. Compare vistas ortográficas frente, lado e topo com a referência. Faça um render pequeno em três quartos. Corrija proporções antes de detalhar.
- Separe estrutura, acabamentos, controles e colisores. Nomeie peças pela função. Conserve parâmetros editáveis e modificadores no mestre. Faça operações destrutivas na cópia de exportação.
- Em Python, prefira bpy.data e BMesh. Antes de um operador, garanta modo, objeto ativo, seleção e poll(). Consulte bl_rna.properties para diferenças de versão. Não dependa de VIEW_3D em background. Após mudanças, atualize a view layer. Leia matrix_world do objeto avaliado para medir animação.
- Confira a malha avaliada, as sombras e o contato com o chão. Para movimento, inspecione preparação, contato e recuperação. Corrija o problema de maior impacto e repita o mesmo teste.
- Entregue arquivos solicitados, uma prévia quando viável, unidades, versão, contagem de triângulos e medições relevantes. Distinga o que foi executado, o que passou e o que falta verificar.

## Ferramentas locais

Execute a partir desta pasta com caminhos de saída novos. Os scripts usam apenas o Python do Blender. O laboratório substitui a cena em memória do processo descartável e recusa projetos abertos. Nunca importe lab.py na sessão de trabalho.

```sh
blender -b --factory-startup --python-exit-code 1 -P scripts/lab.py -- ensaio01
blender -b -Y ensaio01/lab.blend --python-exit-code 1 -P scripts/audit.py -- ensaio01/qa.json --closed
```

O laboratório gera dois anéis por revolução, uma esfera dinâmica, piso passivo, luzes, câmera, lab.blend, trajectory.json e duas imagens. Reproduza desde o quadro 1 para recalcular a física. Os anéis são decorativos e ficam fora da trajetória. O teste compara o primeiro mínimo de altura à queda livre com tolerância de dois quadros, limita penetração amostrada e verifica rebote e altura final. Para experimentar, altere H em uma cópia e estenda a duração se necessário.

Para outro projeto, substitua o caminho do .blend e use outro JSON. Omita --closed em superfícies abertas como tecidos. Leia os limites do relatório em entrega.md. Um código de saída diferente de zero exige investigação antes de declarar sucesso.
