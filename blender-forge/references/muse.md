# Muse • do primeiro teste à entrega

## Escolha a instalação e o orçamento

Use o terminal do Muse e o Python do sistema para os comandos abaixo. Os scripts com bpy são executados pelo próprio Blender. Não instale bpy no Python externo. Não copie credenciais ou diagnósticos privados para projetos públicos.

Na pasta ~/workspace/custom-skills/blender-forge, verifique o caminho já usado para iniciar o Blender 4.5 LTS. Se necessário, liste candidatos com `find "$HOME/workspace" -type f -name blender -executable -print`. Verifique a origem da instalação antes de executar. Defina BLENDER_BIN na sessão com o caminho absoluto real. Exemplo de sintaxe — substitua o valor ilustrativo.

```sh
export BLENDER_BIN="/caminho/verificado/blender"
"$BLENDER_BIN" --version
python3 scripts/profile_cpu.py
```

Confirme a versão na saída. O lançador exige 4.5.x por padrão. Use --allow-other-version antes da tarefa apenas para um teste deliberado de compatibilidade. Não configure essa exceção como padrão. Em nova sessão confirme a variável novamente.

Trabalhe em pasta persistente de projeto com nomes de versão. Não grave resultados dentro da skill. Exemplo a partir da pasta da skill para uma pasta de teste inédita.

```sh
D="$HOME/workspace/forge-teste-01"
mkdir "$D" || exit 1
python3 scripts/forge.py atelier "$D/estudo"
python3 scripts/forge.py views "$D/estudo/porcelain.blend" "$D/completa" Cup Handle Saucer
python3 scripts/forge.py views "$D/estudo/porcelain.blend" "$D/sem-alca" Cup Saucer
python3 scripts/compare.py "$D/completa/front.png" "$D/sem-alca/front.png" "$D/revisao"
```

Verifique o sucesso de cada etapa antes da seguinte. Abra revisao/overlay.png. A alça deve aparecer em laranja. Esse teste confirma a comparação de silhueta, sem provar que o modelo está pronto.

O lançador escolhe até quatro threads de acordo com afinidade e quota legível. Com menos de 1536 MiB disponíveis ou limite desconhecido de memória disponível, reduz para até duas threads, vistas de 256 px com três amostras e laboratório com oito amostras. Use --light antes da tarefa para forçar esse perfil. É uma heurística, sem garantia contra falta de memória. A memória muda durante o trabalho. Evite processos simultâneos, caches pesados, subdivisão global e texturas 4K em prévias. Reavalie antes do render final. --final é explícito e mantém o custo integral do atelier.

Em trabalho longo, salve o mestre antes de renderizar. Se o executor transferir o processo para segundo plano, acompanhe a mesma execução. Não duplique a tarefa. Verifique o código de saída, o último quadro e os arquivos antes de concluir. Para animações, retome a partir do primeiro quadro ausente após verificar o cache. Remova da memória dados temporários criados pelo próprio processo. Preserve outros trabalhos.

## Referências que orientam a forma

Prefira a foto ou desenho do usuário para identidade. Localize cotas no manual da variante exata. Para imagens públicas adicionais use scripts/refs.py com Commons. Use a busca do navegador quando os resultados não mostrarem a face necessária. O cliente de linha de comando e a API de um mesmo serviço podem ter autenticações independentes. Se o cliente não estiver autenticado, prossiga pelas ferramentas disponíveis sem solicitar chaves em texto. Não envie modelos ou imagens privadas a uma API sem autorização.

Poly Haven e ambientCG podem fornecer materiais e iluminação. Confirme licença, escala, tamanho e mapas do ativo específico. Comece com 1K. Um status HTTP 200 da página inicial não valida a transferência do ativo. Não baixe pesos de modelos ou bibliotecas de visão pesadas para comparar duas imagens. Use o leitor visual disponível para abrir as referências e os resultados locais.

## Compare e corrija

Use Python externo com Pillow e NumPy. A primeira imagem é a referência, a segunda é o render. Forneça PNG transparente com alfa limpo ou máscara em tons de cinza, objeto branco e fundo preto. Fotos opacas exigem recorte revisado. Se o recorte for incerto, use marcos manuais. Remova sombras, textos e suporte de apenas uma das imagens ajustando os dois enquadramentos para conter as mesmas partes. Compare poses e projeções compatíveis. Não compare uma foto grande angular diretamente com uma vista ortográfica.

```sh
python3 scripts/compare.py referencia.png modelo.png analise-v01
```

O script recorta o contorno, normaliza a altura para 256 px e procura o melhor deslocamento horizontal. A escala absoluta e o posicionamento no mundo precisam de conferência separada. Em overlay.png, cinza indica interseção, laranja mostra volume ausente e azul-claro mostra excesso. shape.json registra IoU (interseção / união), razões de aspecto e oito faixas de cima para baixo. Procure diferenças concentradas em juntas e vazios mesmo com IoU alto. Uma diferença de pose invalida conclusões sobre anatomia.

Corrija primeiro o desvio estrutural. Salve uma nova versão e repita com as mesmas câmeras. Revise frente e lado juntos para evitar que uma correção achate o modelo. Confira depois os detalhes internos sob luz rasante. Não use o escore como certificado de beleza, espessura ou funcionalidade.

## Exemplo de personagem • torso

1. Identifique incisura do esterno, clavículas, acrômios, base das costelas, cristas ilíacas, eixo da coluna e relação da pelve com a caixa torácica. Use as proporções da referência e registre marcos ocultos.
2. Modele caixa torácica, abdome e pelve como volumes com profundidade e inclinações próprias. Trace cortes na axila, tórax, arco costal, cintura e pelve. Em cada corte confira largura, profundidade, posição do centro e assimetria. Compare a linha esterno–umbigo com a curvatura das costas no perfil.
3. Construa transições contínuas entre pescoço, trapézio, clavícula e deltoide. Separe os planos do peitoral e da axila pela inserção no braço. Faça a escápula acompanhar a caixa torácica. Evite esferas coladas nos ombros e sulcos repetidos para representar músculos.
4. Teste luz rasante pela frente e por trás. Compare o espaço negativo sob os braços e a projeção lateral do tórax. Se houver rig, verifique braço baixo, horizontal e elevado, com rotação da cintura escapular. Corrija colapsos antes de adicionar pele e poros.
5. Apresente uma folha com vistas frontal, lateral e posterior em três quartos, além do render principal. Diga quais regiões dependem de inferência. Se a referência só mostrar o torso, preserve o recorte pedido.
