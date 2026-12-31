# Torso adulto • forma, peso e deformação

## Recupere a intenção

Procure o .blend, imagens e renders anteriores no projeto autorizado, inclusive versões que o usuário já tenha comentado. Identifique o que foi aprovado e o que precisa mudar. Preserve o recorte, a pose, a linguagem visual e o volume pedido. Não publique os arquivos do projeto nem envie imagens pessoais para buscas. Sem imagem disponível, use uma interpretação original do texto e sinalize as proporções escolhidas. Não afirme fidelidade visual sem uma fonte comparável.

Para um busto muito volumoso, preserve essa característica em perfil e três quartos. Não reduza o volume para resolver interseções. Ajuste a área de implantação, a orientação e os contatos. Determine se a pose é ereta, inclinada ou deitada e se há suporte externo. Sem indicação, comece em pé, braços afastados do tronco e material de escultura fosco. Para um estudo sem referência, produza primeiro uma prévia de forma. Caso haja ambiguidade, compare duas hipóteses mantendo a mesma caixa torácica e câmera, uma com base mais larga e outra com maior projeção.

## Construa no Blender

1. Trabalhe numa cópia versionada. Oriente a frente para −Y e a vertical para +Z. Modele a caixa torácica em cortes ovais de profundidade variável. Marque esterno, clavículas, região axilar, arco costal e início do abdome. Confira costas e flancos no perfil. Guarde uma duplicata oculta da parede torácica para medir projeção.
2. Delimite a implantação de cada mama sobre a curvatura das costelas. Separe mentalmente largura da base, projeção à frente, altura do ponto de maior projeção e posição da dobra inferior. Ajuste cada dimensão de forma independente. Ampliar duas esferas uniformemente produz uma junção circular artificial.
3. Em Sculpt Mode, use Grab com raio grande para estabelecer as massas. Com Clay Strips em baixa intensidade, conecte o volume superior e a lateral à região peitoral. Verifique a axila em três quartos. Use Smooth localmente para eliminar degraus sem apagar a dobra inferior. Preserve a região do esterno onde estiver visível. Evite um sulco central uniforme ou uma linha circular gravada em toda a base.
4. Para volume com peso em pose ereta e sem suporte, experimente redistribuir parte da massa para baixo, com transição superior mais longa e mudança de direção mais marcada na região inferior. Ajuste o contato com a parede torácica ou o abdome quando a pose exigir. Preserve o volume lateral. Se houver suporte, modele as zonas de compressão e deslocamento conforme a peça. Não imponha um formato universal.
5. Se o estudo começou com objetos separados, crie continuidade na área de implantação antes da retopologia. Evite fundir contatos que precisam deslizar, como a dobra sobre o tronco. Não use remesh global em malha com rig, UV ou shape keys. Na malha de animação, acompanhe a dobra e a axila com laços de suporte e mantenha polos fora da compressão.
6. Confira cortes verticais passando pela projeção máxima de cada lado em uma duplicata. Procure faces internas, superfícies que atravessam o tronco e vãos sob a base. Em vista frontal, confira largura e separação. Em perfil, confira projeção e posição inferior. Em três quartos, confira a passagem até a axila e a forma do lado oposto. Só acrescente detalhes finos após corrigir a estrutura.

## Revisão em seis ângulos

Se houver OBJ triangulado do projeto, comece pelo [modo leve](leve.md). Para abrir o projeto .blend, configure BLENDER_BIN conforme [o guia de execução](muse.md). Substitua Torso pelo nome real da malha e inclua as demais partes necessárias, separadas por espaços. O diretório de saída deve ser novo.

```sh
python3 scripts/forge.py --light views "$HOME/workspace/projeto/torso-v01.blend" "$HOME/workspace/projeto/vistas-v01" --torso Torso
```

Abra front.png, left.png, right.png, front3qL.png, front3qR.png e back.png. Os sufixos L e R indicam a posição da câmera no eixo X, não o lado anatômico. Isole o torso de piso, cabelo e acessórios que prejudiquem a leitura. Para uma comparação quantitativa, use a mesma pose, distância e projeção. O enquadramento automático varia entre versões. Meça também em coordenadas do modelo.

Registre largura da base de cada lado, projeção em relação à parede torácica guardada e altura da dobra. Normalize pela largura da caixa torácica na mesma pose. Compare com a versão anterior. Sem referência, apresente os valores como decisões artísticas. Uma boa sobreposição frontal pode esconder um perfil achatado. Renderize a versão corrigida com as mesmas vistas.

## Movimento quando solicitado

Para imagem estática, resolva o caimento na escultura. Para animação, comece com uma malha leve de deformação. Ancore a implantação ao movimento do tórax, suavize a influência rumo à região mais móvel e use shape keys corretivas para compressão e elevação dos braços. Teste primeiro uma inclinação lenta do tronco, uma parada e o retorno à postura inicial. Observe contato, atraso e estabilização nas duas laterais. Se houver oscilação persistente, reduza a amplitude e ajuste amortecimento. Se a base deslizar, revise os pesos antes de aumentar a rigidez. Uma corretiva artística não equivale a uma simulação física validada.
