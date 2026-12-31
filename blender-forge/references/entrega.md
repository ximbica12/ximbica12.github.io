# Acabamento e controle de qualidade

## Leitura visual

Faça dois testes com a mesma câmera. Primeiro use material cinza e uma luz de área rasante para revelar ondulações, facetas e interseções. Depois use os materiais finais, uma área grande lateral, preenchimento mais fraco e recorte atrás se o contorno desaparecer. Ajuste o tamanho da fonte pelo reflexo e a potência pela exposição. Compare silhueta em miniatura, bordas em 100% e pontos de contato sem profundidade de campo. Não esconda defeitos com névoa ou desfoque.

Para produto, comece com 55–85 mm em sensor de 36 mm e ajuste distância para o enquadramento. Verifique a caixa projetada durante todo o movimento. Em ação rápida, revise primeiro sem motion blur. Para passos, acompanhe a posição mundial do pé durante apoio. Corrija escorregamento no controle IK e reveja a transferência de peso da pelve. Em queda balística não use easing simétrico no impacto.

## UV e materiais

- Posicione costuras em áreas discretas. Abra cilindros com corte longitudinal e tampas separadas. Teste checker numerado, orientação, densidade e sobreposições. Para 8 px em 2048, a distância UV é 0,00390625. Reserve margem suficiente para mipmaps e dilatação.
- Em Principled BSDF use Base Color em sRGB para texturas de cor convencionais. Importe roughness, metalness, AO e normal como Non-Color. Passe normal tangente pelo nó Normal Map e confira o eixo verde com luz lateral. Confirme canais do mapa empacotado antes de separar.
- Tinta sobre aço é dielétrica nas regiões pintadas. Exponha metal somente nas lascas coerentes com uso. Defina escala real da textura e varie rugosidade em vez de adicionar ruído em todos os canais.
- Para bake high → low, alinhe cópias em espaço mundial, fixe a triangulação final e as UVs, selecione a fonte e deixe o alvo ativo com Image Texture de destino selecionada. Em Cycles use Selected to Active e cage sem cruzar peças vizinhas. Salve a imagem e verifique costuras sob luz em movimento.

## Interprete audit.py

O JSON mede as malhas avaliadas na view layer atual e no quadro atual, em coordenadas mundiais. size_BU é uma caixa alinhada aos eixos mundiais. Para cenas métricas converta comprimentos por scale_length e volumes pelo cubo desse fator. A contagem inclui malhas ocultas presentes na camada. Isole a coleção de entrega antes de contar o orçamento.

| Campo | Ação |
|---|---|
| boundary, wire, isolated | Diferencie aberturas intencionais, arestas soltas e vértices soltos. Feche apenas os contornos que devem ser sólidos. |
| fan, nonmanifold_vertices | Procure faces internas, cascas unidas por um único ponto e ramificações. Separe e refaça a junção. |
| flipped_neighbors, mirrored, signed_volume_BU3 | Ative Face Orientation. Trate reflexões e inspecione cascas por componente antes de recalcular normais externas. |
| tiny_faces, short_edges | Inspecione resíduos de Boolean. Faça Merge by Distance só na seleção afetada com tolerância menor que a folga de projeto. |
| uv_layers, materials | Contagens não comprovam que as imagens existem ou que o mapeamento está correto. |

--closed reprova objetos vazios, problemas topológicos sinalizados e volume líquido não positivo. A análise não garante ausência de auto-interseção, cascas internas invertidas, espessura mínima ou colisão entre objetos. Curvas e instâncias não realizadas exigem conversão em cópia. Modificadores podem ter níveis diferentes no render. Para impressão use também análise de interseções, paredes e prévia por camada.

## Entrega por destino

- **Jogo ou web** — preserve pivôs, nomeie LODs, separe colisores, confira triângulos após modificadores e custo por material. Exporte só o conjunto desejado em GLB. Converta shaders procedurais em mapas. Reimporte em cena vazia e compare dimensão, frente, escala, transparência, normais, clipes e poses extremas. Física do Blender exige conversão ou configuração no motor.
- **Impressão** — verifique tolerância e espessura contra o processo informado. STL não registra unidade de forma confiável. Confirme uma dimensão em milímetros no fatiador e a continuidade das camadas.
- **Cena editável** — salve versão mestre, torne caminhos relativos, empacote recursos compatíveis e liste caches externos. Reabra de outra pasta para revelar dependências ausentes.
- **Vídeo** — valide três quadros representativos, renderize sequência PNG ou EXR numerada para permitir retomada, confira lacunas e codifique na taxa correta. Reproduza o arquivo completo antes de afirmar que está pronto.
