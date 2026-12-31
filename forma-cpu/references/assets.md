# Biblioteca técnica para CPU

Comece pelo problema do projeto. Use referências anatômicas para marcos, rigs para entender controles e testes de tecido para analisar restrições. Não substitua a geometria do usuário automaticamente.

## Obter os arquivos

Para uso offline, extraia o pacote Forma-Assets-3.2.zip em uma pasta nova e leia FONTES.md, CREDITS.md e inventory.json. Alternativamente, para recuperar os modelos de origem, execute na pasta da skill um dos comandos abaixo, escolhendo uma saída inédita.

```sh
python3 scripts/assets.py "$HOME/workspace/ativos-01" --download
python3 scripts/assets.py "$HOME/workspace/ativos-02" --local "$HOME/workspace/pacote-extraido"
```

O primeiro comando faz seis leituras públicas de arquivos em raw.githubusercontent.com, com revisões fixas e verificação SHA-256 dos três GLBs. O segundo usa os arquivos locais. Não executam código dos modelos. As duas rotas produzem os GLBs, créditos e dois OBJs por camada. As vistas e a pesquisa de links do ZIP são complementos locais.

## Estudo de estrutura

[Human in Motion](https://human-in-motion.ai/) distingue a geometria do corpo da anatomia interna. As fontes têm licenças distintas. O pacote usa o [Écorché original](https://github.com/Charleeh/ecorche) e não o personagem modificado do site.

1. Compare o esterno, as clavículas, escápulas e costelas em torso-skeleton.obj com os peitorais, deltoides, serráteis e músculos das costas em torso-muscles.obj. As camadas compartilham origem e escala. O visualizador ajusta o enquadramento por arquivo. Evite sobrepor PNGs sem alinhar marcos.
2. Use os nomes dos objetos e os registros structures-*.json para identificar cada região. Localize três marcos no modelo do projeto. Confira o espaço entre a axila e o braço, a continuidade do ombro e a inclinação do esterno. O Écorché é uma referência masculina única. Evite usar o seu contorno como padrão de proporção do busto.
3. Para conferir uma camada rode `python3 scripts/lite.py caminho/torso-skeleton.obj vistas-novas`. Faça o mesmo com a camada muscular em outra pasta. Não some as duas em uma única entrada do leitor leve. Juntas elas excedem seu orçamento de triângulos. Não trate estruturas separadas como sólido único.
4. Preserve os créditos e a licença CC BY-SA 4.0 da anatomia e de suas adaptações ao compartilhar. Consulte [atribuição original](https://github.com/Charleeh/ecorche/blob/main/ATTRIBUTION.md).

## Estudo de rig e movimento

[Touch My Boobs](https://touchmyboobs.web.app/) atribui sua base ao [Booboink](https://github.com/SlimeCodex/Booboink). A aplicação original separa [entrada](https://github.com/SlimeCodex/Booboink/blob/main/site/js/input.js), [física](https://github.com/SlimeCodex/Booboink/blob/main/site/js/physics.js) e [configuração por figura](https://github.com/SlimeCodex/Booboink/blob/main/site/js/figures.js). Os dois GLBs originais do pacote são MIT e têm esqueleto sem animações gravadas. A versão 4.0 inclui a cópia principal em assets/booboink.glb e o crédito em assets/Booboink-MIT.txt. scripts/rig.py importa essa cópia para o estúdio. Os dois GLBs não são entradas para o leitor OBJ. Examine-os em visualizador glTF compatível com skinning. Não execute um processo de reconstrução dos modelos.

Na Forma CPU, rode `node scripts/test-motion.cjs`. Primeiro fixe variação em zero, aplique o mesmo impulso nos dois controles pelo teste e verifique a simetria. Depois varie a frequência em ±3% mantendo a rigidez de referência. Meça a diferença máxima entre os controles. No HTML, compare movimento secundário em 0 e 25% com as outras configurações iguais. Um seguidor com atraso modifica a superfície sem retroalimentar a massa principal. O gráfico acompanha os controles primários. O botão Impulso aplica intensidades distintas, por isso o teste automatizado é a referência para a simetria. A implementação é própria e não acrescenta contato lateral entre as duas massas.

## Experimento opcional de tecido

[Physika em Python](https://github.com/voyager-so/physika/blob/main/docs/standalone.md) oferece simulação independente. Use a versão testada em ambiente virtual separado. Não é dependência do estúdio. Se não houver instalação disponível, use o relatório do pacote como exemplo e sinalize que o ensaio local está pendente.

```sh
python3 -m venv "$HOME/workspace/physika-env"
"$HOME/workspace/physika-env/bin/python" -m pip install --only-binary=:all: physika==0.5.0
"$HOME/workspace/physika-env/bin/python" scripts/cloth-test.py "$HOME/workspace/tecido-01"
```

O teste compara um painel de algodão de 28 cm de lado em repouso inicial com e sem vento ascendente. São 81 vértices, nove presos, 31 quadros a 30 fps e duas threads. Leia cloth.json. Confira a deriva dos pontos fixos e a altura média da borda livre. Antes de testar outro material, preveja o resultado e mantenha o restante constante. Esse teste não simula roupa sobre o torso nem substitui o teste de colisão.
