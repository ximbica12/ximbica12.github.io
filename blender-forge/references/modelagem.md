# Construção em escala

## Da referência à forma

Escolha uma medida conhecida numa vista sem perspectiva forte. Se 240 px representam 120 mm, 36 px no mesmo plano sugerem 18 mm. Marque centros de furos, distância entre eixos e folgas. Alinhe a câmera à referência antes de alterar proporções para compensar perspectiva. Use uma unidade Blender por metro em cenas físicas novas. Em arquivos importados, meça uma dimensão conhecida antes de converter.

## Peça usinada

Exercício de bancada — flange com diâmetro de 120 mm, furo central de 40 mm, espessura de 8 mm e seis furos de 6 mm em círculo de 90 mm.

1. Adapte ring() de scripts/lab.py numa cópia independente com os imports e dependências finish e s. Passe r=0.060, width=0.040, z=0.008. O perfil percorre exterior, topo, interior e base. A indexação modular fecha a costura sem duplicar vértices. Desative temporariamente o chanfro.
2. Crie cortadores cilíndricos de raio 0.003 e altura 0.012, centrados em (0.045 cos θ, 0.045 sin θ, 0.004) para θ=2πi/6. Atravessar ambas as faces evita superfícies coplanares. Agrupe em coleção exclusiva e use Boolean Difference com solver Exact antes do Bevel. Oculte cortadores no render e exclua da exportação.
3. Use raio de borda de 0,4 mm como ponto de partida, três segmentos e limite angular. Inspecione o reflexo rasante. Se houver pinçamento, procure arestas minúsculas nas interseções e ajuste segmentos ou orientação dos cortadores. Refaça a região se necessário. Normais ponderadas não consertam geometria dobrada.
4. Confirme 12 mm entre o limite externo de cada furo e a borda da peça. Antes do chanfro, compare o volume com π(60²−20²−6×3²)×8 mm³. Permita diferença de discretização e converta BU³ em mm³ multiplicando por 10⁹ se 1 BU = 1 m. Para impressão, inspecione também as camadas no fatiador.

Para definir segmentos, estime o erro radial máximo de uma circunferência inscrita com r(1−cos(π/n)). Para r=60 mm e erro de até 0,05 mm, use pelo menos 77 lados. Arredonde para 96 para manter simetria de ordem seis.

## Forma orgânica e rig

- Bloqueie caixa torácica, pelve, coluna, cabeça e eixos dos membros. Teste a linha de ação e o equilíbrio em silhueta. Construa marcos ósseos antes de músculos e dobras.
- Esculpa em baixa resolução. Suba um nível quando a forma já estiver legível. Remesh antes de UV, pesos e shape keys. Preserve uma cópia da escultura.
- Faça retopologia com Mirror, snapping e Shrinkwrap. Evite projeção para a face oposta em lábios ou dedos. Rodeie olhos e boca com laços contínuos. Afaste polos das dobras. Em cotovelos use anéis de suporte de ambos os lados da articulação.
- Acerte centros articulares e bone roll. Normalize pesos e procure influência cruzada entre membros. Teste flexões de 0°, 45°, 90° e limite da ação. Se perder volume, compare Preserve Volume, ajuste pesos e use corretiva apenas para a pose residual. Confirme suporte no destino.
- Para roupa, separe a superfície de simulação da espessura visual. Confira avesso e folga em pose extrema.

## Procedural

Para ripas ao longo de um caminho, use Resample Curve por comprimento, Curve to Points, Instance on Points e a saída Rotation dos pontos. Ajuste o eixo local do protótipo antes de distribuir. Exponha espaçamento positivo, largura, material e seed. Compare trechos retos, curvas apertadas e fechamento de spline cíclica. Verifique se a distância entre centros comporta a largura. Mantenha instâncias até precisar de vértices reais para Boolean, auditoria ou exportação. Teste o custo antes de Realize Instances.
