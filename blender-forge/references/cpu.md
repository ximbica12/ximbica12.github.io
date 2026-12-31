# Muse com CPU

Use Cycles em CPU. Não exija GPU, CUDA, Eevee, interface gráfica, root ou instalação de pacotes. Verifique a sessão real após mudanças de ambiente. A [Meta](https://muse.ai/blog/security-and-safety-for-ai-agents-our-approach-with-muse) descreve uma VM com saída de rede mediada. Um domínio acessível não prova que outro está liberado. Respeite recusas, cotas e limites. Não altere proxy nem tente contornar políticas.

A partir da pasta da skill, use saídas inéditas em diretório gravável. As consultas externas são opcionais. O comando com --github testa somente o SKILL.md público.

```sh
python3 scripts/profile_cpu.py
python3 scripts/profile_cpu.py --github
blender -b --factory-startup --python-exit-code 1 -P scripts/atelier.py -- ensaio-cpu
blender -b -Y ensaio-cpu/porcelain.blend --python-exit-code 1 -P scripts/views.py -- revisao Cup Handle Saucer
```

- Leia affinity e logical_cpu como limites indicativos. Se cpu.max tiver dois números, divida quota por período para estimar CPUs disponíveis. Se memory.max for numérico, desconte memory.current e deixe folga. null indica desconhecido. MemAvailable pode representar o host inteiro. Meça espaço no volume de saída. Com pouca memória rode um processo por vez.
- timing-256.json separa tempo de render do tempo com construção. A cena usa 4 amostras em 256 px para avaliar forma e custo. Para medir outra cena, faça um recorte representativo dela com iluminação final. Cronometre duas contagens de amostras e separe o custo fixo. O custo variável tende a acompanhar pixels × amostras, mas transparência, reflexos, cache e concorrência alteram o resultado. Não prometa prazo sem medir.
- Para a versão de demonstração maior, acrescente --final ao comando do atelier e escolha outra pasta. Renderiza também 960 px e 64 amostras. O .blend preserva configuração de prévia. Este exercício de produto usa alça e corpo sobrepostos em objetos separados. Para impressão una, suavize as transições, valide espessura e revise o corte. O fundo aberto é intencional.
- views.py cria uma cena temporária com material fosco. Passe nomes exatos após a pasta de saída. Sem nomes inclui geometria visível no render exceto objetos marcados com propriedade studio verdadeira. Exclua pisos e cenários grandes para não perder enquadramento. Realize instâncias numa cópia antes. As vistas servem para forma, sem reproduzir deslocamento de shader, transparência ou coordenadas de câmera da referência.
- Se o orçamento apertar, reduza primeiro amostras e resolução das prévias, limite subdivisão longe da câmera, use instâncias, recorte a área do defeito e reduza texturas invisíveis. Preserve silhueta, espessuras, encaixes e proporções. Teste denoise CPU em um recorte e compare detalhes finos com a versão bruta. Use iluminação de área para reduzir ruído. Em animação amostre alguns quadros antes do lote e salve imagens por quadro para retomada.
- Se Blender estiver ausente, consulte as opções autorizadas do ambiente. Sem meio de execução, forneça script e instruções, separando claramente o que ficou sem validação. Não substitua o modelo por uma imagem gerada. Não relate que uma skill foi instalada ou descoberta sem evidência.
