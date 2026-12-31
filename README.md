# Forma CPU 2.0

[Skill para o Muse](forma-cpu/SKILL.md) · [Guia de modelagem](forma-cpu/references/forma.md)

Criação local de torso adulto estilizado, edição de OBJ triangulado, seis vistas em PNG e exportação GLB. Python, NumPy, SciPy e Pillow em Linux. Sem GPU ou aplicativo 3D externo. A consulta de referências públicas é opcional.

## Nova geometria

Superfície implícita, transição de volume por altura, revisão em seis ângulos e iluminação de inspeção com oclusão aproximada. Para migrar, crie uma base nova antes de ajustar parâmetros. Carregar o OBJ anterior mantém a geometria antiga.

## Mensagem para o Muse

> Revise e instale a pasta https://github.com/ximbica12/ximbica12.github.io/tree/muse-forma-cpu/forma-cpu em ~/workspace/custom-skills/forma-cpu. Preserve os projetos. Confirme a descoberta e teste scripts/forma.py em uma pasta nova. Depois desative a skill antiga blender-forge guardando uma cópia fora de custom-skills. Use apenas Forma CPU para o projeto de torso e não inicie o Blender. Confira as seis vistas, o relatório e o GLB. Se só houver .blend, reconstrua pelas referências disponíveis e informe o que precisou estimar.

## Teste na pasta forma-cpu

```sh
python3 scripts/forma.py "$HOME/workspace/forma-teste-01" --motion
```

O teste cria um manequim paramétrico e uma resposta amortecida simples. O modelo é um estudo editável. O pacote não lê .blend nem inclui simulação avançada de tecidos ou rigging. Não use o teste como substituto da revisão visual do projeto.
