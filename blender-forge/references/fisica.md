# Simulação orientada por medidas

## Calibre primeiro

Trave unidades, gravidade, FPS efetivo (fps/fps_base), escala temporal e quadro inicial. Aplique escala em cópias das malhas antes de montar os sistemas. Mudar a unidade exibida não corrige uma cena montada na dimensão errada. Registre parâmetros e versão por tentativa. Faça testes curtos com geometria simples, alterando uma variável por vez.

## Sólidos, mecanismos e impactos

1. Coloque a origem no centro de massa estimado. Para peça homogênea fechada, estime m=ρV em kg com V em m³. Desconte vazios. Use uma caixa para o piso, esfera para bola e envoltória convexa para peça compacta. Uma envoltória fecha cavidades. Para aro dinâmico, monte um colisor composto de segmentos convexos. Para cenário côncavo imóvel, avalie Mesh.
2. Comece sem interpenetração. Desenhe colisores em wireframe sobre a malha visual. Ajuste margem à menor espessura e verifique o vão aparente. Para movimento guiado, anime o estado cinemático e confira os dois quadros em torno da soltura.
3. Para dobradiça, posicione uma Hinge no eixo do pino, alinhe o Z local ao eixo de giro, conecte as duas peças e teste os limites. Desative colisões entre as peças conectadas apenas se o encaixe as fizer brigar com a restrição. Para pêndulo simples de 1 m em ângulo pequeno, espere cerca de 2,01 s por ciclo. Um braço com massa distribuída altera o período.
4. Se atravessar a parede, estime avanço por subpasso v/(FPS × subpassos) para escala temporal 1. A 6 m/s, 60 fps e 10 subpassos são 10 mm. Para barreira de 5 mm reduza o avanço bem abaixo dessa espessura e repita. Se a junta oscila ou a pilha cede, investigue massas extremas e aumente as iterações do solver.
5. Meça do centro da esfera até o piso descontando o raio. Em queda livre sem arrasto, t=√(2h/g). Estime restituição efetiva por √(altura do rebote/altura da queda), ambas relativas ao contato. Não confunda o coeficiente observado com o ajuste de um material isolado. Amostras por quadro podem perder o instante exato do impacto.
6. Duplique a resolução temporal e compare quadro de contato, pico e posição final. Defina tolerâncias de acordo com o plano. Registre desvios, especialmente em colisões rápidas. Uma simulação artística não certifica segurança mecânica.

## Tecido, cordas e deformação

Teste uma cortina de 1 × 1,5 m com grade de 40 × 60 faces. Atribua a fileira superior a um grupo de pinagem com peso 1. Use Cloth, depois Subdivision para acabamento e Solidify para espessura. Em corpo animado, avalie o deformador antes da simulação quando ele deve mover os pontos fixos. Ative Collision nos obstáculos. Comece com folga superior à distância de colisão combinada.

- Escorre como borracha → compare comprimento das bordas sob carga e eleve rigidez à tração. Dobra como papelão → reduza rigidez de flexão. Tremor → confira escala, sobreposição inicial e distâncias antes de subir qualidade.
- Para dobras sobrepostas, ative autocolisão com distância compatível com a grade. Ao refinar, mantenha massa total coerente se o controle for massa por vértice. Compare flacidez e comprimento pendente.
- Para um cabo com elos rígidos use restrições entre segmentos. Para cordão flexível use uma cadeia de pontos com restrições de comprimento ou Soft Body com arestas e extremidades fixadas. Gere a seção visual depois. Meça o alongamento máximo e confira se a curva atravessa quinas.

## Líquido, fumaça e cache

Delimite um domínio justo que comporte todo o movimento. Escolha Liquid ou Gas. Faça um emissor Geometry para volume inicial ou Inflow para fluxo contínuo com desligamento animado. Configure obstáculos como Effector. Estime tamanho de célula por maior dimensão do domínio dividida pela resolução. Em 2 m com 64 divisões, uma célula mede cerca de 31 mm. Um jato de 10 mm não ficará resolvido. Reduza o domínio ou aumente a resolução até cobrir várias células.

Faça primeiro um teste de baixa resolução. Verifique vazamentos, paredes do domínio, velocidade e duração da emissão. Em modo modular, calcule dados antes de malha líquida ou ruído de gás. Dobrar resolução em três eixos pode multiplicar por oito o número de células. Verifique espaço e tempo antes do bake final.

Use uma pasta por versão e por sistema. Salve o .blend antes de caches externos. Invalide o cache da cópia após mudar topologia, FPS, escala, forças ou colisores. Reabra e confira início, contato, pico e fim. Para exportar, converta movimento rígido em keyframes na cópia ou use cache geométrico aceito pelo destino para deformação. Entregue os arquivos externos necessários.
