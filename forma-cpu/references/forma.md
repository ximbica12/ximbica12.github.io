# Forma, proporções e revisão

## Construção editável

O gerador combina um campo de distâncias aproximadas com uma grade de células (Surface Nets). Os contornos superior e inferior usam curvaturas distintas e a união com o tórax varia conforme a altura. O perfil base interpola cortes do torso com SciPy PCHIP. Cada linha de sections contém altura, meia largura, raio anteroposterior e deslocamento em Y, em metros. Use alturas crescentes. A linha do esterno, a caixa torácica, o arco costal, a cintura e a pelve guiam a leitura. A malha é contínua e as extremidades são fechadas para inspeção de sólido.

Copie source/design.json para a versão de trabalho ou use um JSON parcial. Exemplo de ajuste de volume para uma personagem adulta estilizada.

```json
{"projection":0.185,"center":0.447,"spacing":0.095,"width":0.098,"height":0.118,"drop":0.034,"spread":0.028}
```

projection controla o avanço para a frente, center a altura de implantação, spacing a distância de cada centro à linha mediana. width e height controlam a extensão da região de influência. drop redistribui o volume para baixo e spread desloca os flancos. São parâmetros de forma e não medidas finais. Altere uma família de parâmetros por vez. Para a primeira iteração pequena use {"around":96,"levels":97}. A grade usa o menor valor entre around e levels como controle conjunto. A célula varia entre 4,9 e 9 mm. O gerador preserva uma distância mínima entre os centros de acordo com spacing + 0,39 × spread ≥ width + 0,001. Se houver erro, reveja a largura e a separação. Para refinar, mantenha as proporções e aumente a amostragem até o limite da grade. Mais polígonos não corrigem uma base mal definida.

Para um busto de grande volume, confira implantação lateral, separação no esterno, transição superior, projeção e contato inferior com o tronco. No perfil, procure ponta aguda ou dobra que atravessa o abdome. Na frente, observe fusão central ou simetria artificial. Em três quartos confira transição até a axila. Ajuste largura e implantação antes de reduzir volume. Preserve assimetrias aprovadas. A fórmula não resolve contato por si só.

## Pincel elipsoidal

Inspecione minimum e maximum em views/mesh.json. Use o referencial do OBJ em metros. Uma operação contém o centro, os três raios positivos e o deslocamento máximo. Exemplo para um ponto do estudo padrão, sujeito a ajuste conforme o modelo.

```json
[{"center":[0.11,-0.24,0.42],"radii":[0.09,0.12,0.12],"delta":[0.003,-0.004,-0.002]}]
```

O peso cai até zero na borda do elipsoide. Movimentos são cumulativos e podem afetar superfícies vizinhas. Use passos pequenos. Preserve offsets, escala e versão de origem. Para inspecionar uma superfície aberta sem gerar GLB use `python3 scripts/lite.py entrada.obj vistas`. O leitor aceita até 250 mil vértices e 250 mil triângulos.

## Controle de qualidade

Confira front, right, left, front3qR, front3qL e back. Use a mesma orientação da referência. Sem imagem, registre as escolhas artísticas e compare com a versão anterior. Para máscaras de objeto branco em fundo preto ou PNGs transparentes execute `python3 scripts/compare.py referencia.png estudo.png diferenca`. A altura é normalizada e a posição horizontal ajustada por sobreposição. Em overlay.png, laranja indica ausência e ciano indica excesso. O relatório shape.json não mede dimensão absoluta. Verifique profundidade no perfil e leia também os limites em mesh.json.

A auditoria procura bordas abertas, excesso de faces por aresta, orientações vizinhas incompatíveis, degeneração, vértices soltos e volume assinado. Ela não prova ausência de auto-interseção, deformação indevida ou erros anatômicos. Compare a região de contato nas vistas oblíquas. Em caso de falha volte ao último conjunto de parâmetros válido. Não esconda problemas por meio do material.
