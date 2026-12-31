# Experimento de deformação

## Escolha do corpo

A demonstração 4.0 abre no recorte frontal Booboink. O leitor scripts/rig.py confirma o SHA-256 da cópia MIT, lê as cinco partes, converte os eixos e ajusta a escala. A pele, os dois bojos e os acabamentos usam cores locais. Os quatro pesos de deformação por ponto guiam o movimento de cada lado e o atraso das extremidades. A câmera limita a órbita horizontal a ±90° porque o recorte termina aberto. A física e a pintura são próprias.

Torso 360° seleciona o corpo fechado gerado por scripts/torso.py. O botão troca posições, índices e pesos e reinicia o ensaio. Use este corpo para revisar costas, cintura, quadris e edição de forma. O GLB exportado corresponde a ele. Com parâmetros de forma personalizados ou pincel, forma.py abre o HTML diretamente nessa opção. Alterar apenas levels e around mantém a demonstração inicial. Para abrir manualmente na malha própria, execute `python3 scripts/studio.py source/study.obj novo.html --full` com os caminhos corretos.

## Teste

Crie uma saída nova com o perfil atual. Para revisar mais rapidamente no navegador, reduza a densidade da grade em uma segunda execução. Mantenha idênticos os parâmetros de forma nas duas versões.

```sh
D="$HOME/workspace/forma-ensaio"
mkdir "$D" || exit 1
printf '%s\n' '{"around":94,"levels":94}' > "$D/leve.json"
python3 scripts/forma.py "$D/interativo" --config "$D/leve.json" --studio --motion
python3 scripts/forma.py "$D/detalhado" --size 512 --motion
```

Abra interativo/delivery/studio.html localmente em navegador com JavaScript. A página contém a geometria, usa Canvas 2D com rasterização em software e não precisa de servidor nem de arquivos remotos. Não abra scripts/studio.html diretamente, pois é o molde sem a malha.

- Gire a câmera arrastando o fundo. Use a roda para aproximar. Com uma ferramenta ativa, Shift e arraste para girar.
- Escolha Esfera, arraste sobre a parte frontal e altere Avanço. Experimente Placa e confira a compressão em Perfil. O quadriculado segue os pontos do modelo. Desative-o para revisar o contorno.
- Em Girar, use Impulso para um retorno livre ou Oscilar para excitação periódica. Varie rigidez, amortecimento e inclinação separadamente. Pause, compare os dois traços e reinicie antes de outro ensaio.
- Avalie se as regiões de apoio permanecem estáveis e se a superfície retorna após o contato. Inspecione o contorno em três quartos. Descarte testes com recortes, dobras invertidas ou travamento visível. O botão Reiniciar deve devolver os traços a zero.

O estudo usa dois osciladores acoplados com integração em passos de 1/120 s, deslocamento limitado, pesos espaciais e correção local contra superfícies de contato. A placa é uma sobreposição visual. O gráfico mostra o movimento da base em roxo e os deslocamentos relativos dos dois controles na vertical local. Para medir o atraso consulte [o protocolo](oppaixiv.md). Mantenha scripts/motion.cjs ao lado de studio.html e regenere o HTML depois de alterar a dinâmica. Não mede forças e não garante volume constante ou ausência de interpenetração. O modelo não é um solver de elementos finitos. O mapeamento foi ajustado à base padrão e precisa de revisão se a escala ou posição do torso mudar.

A interação existe apenas no HTML. O GLB detalhado inclui uma curva curta de amortecimento quando --motion é usado. Ele não incorpora os controles nem regrava o ensaio feito pelo usuário. Confira os artefatos separadamente.
