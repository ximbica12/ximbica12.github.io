# Do catálogo ao experimento

Use [oppaiXiv](https://oppaixiv.com/) como índice de pesquisa. Respeite a confirmação de idade e as permissões da sessão. Sem acesso ao índice, consulte o repositório técnico público. Verifique a fonte primária e a licença antes de incorporar código. Não envie arquivos privados às páginas consultadas.

## Escolha uma hipótese

- [Tayunamics V1, de Yu-muimi](https://oppaixiv.com/w/h2chg3g) e [documentação original](https://github.com/Yu-muimi/tayunamics). O projeto recebe o movimento da caixa torácica e retorna deslocamentos relativos da superfície. Documenta uma versão Python com NumPy e associação à malha por 11 marcos. Exclui contato dos braços e efeito da roupa externa. O intervalo publicado é de 200 a 1.200 mL por lado. Não atribua medidas ou precisão desse projeto a outra geometria.
- [Tawawa Engine](https://oppaixiv.com/w/q2q4nvw). O autor apresenta uma abordagem leve com estruturas de suporte internas. Use a ideia para perguntar onde a malha deve permanecer ancorada. O tempo divulgado pelo autor não serve como previsão para o Muse.

A Forma CPU 3.1 usa um modelo próprio de dois osciladores. O controle Oscilar aplica uma trajetória vertical suavizada ao tronco e a aceleração da base produz uma resposta relativa. O traço roxo indica a base. Os outros dois traços indicam deslocamentos locais. A soma da base com um controle representa o deslocamento absoluto desse controle em posição ereta, sem contato. O HTML não carrega bibliotecas desses projetos.

## Ensine pelo teste

1. Descreva o que precisa explicar. Por exemplo, um ponto da superfície deve continuar em movimento por um intervalo curto depois que o tronco desacelera. Distinga observação, hipótese e previsão.
2. Separe o ajuste de forma do ajuste dinâmico. Localize a incisura do esterno e, de cada lado, os limites superior, inferior, medial e lateral e o ponto de maior projeção. Marque os 11 pontos em vistas compatíveis. Registre os ocultos como estimativas. Confira se a máscara do HTML desloca o braço indevidamente. Os marcos aqui são de inspeção manual.
3. Fixe câmera, escala e taxa de amostragem. Meça um ciclo no vídeo em que o tronco esteja visível. Para dois picos no mesmo eixo, calcule atraso em milissegundos por 1000 vezes a diferença de quadros dividida pelo FPS. Subtraia o movimento rígido do tronco ao avaliar a deformação relativa. Descarte trechos com rotação de câmera ou oclusão que invalidem a comparação.
4. Rode `node scripts/test-motion.cjs` a partir da skill. O teste usa o mesmo módulo que o gerador incorpora no HTML. Compare passos de 120 e 240 Hz, simetria sob impulso igual, efeito do amortecimento, atraso e retorno ao repouso. São verificações numéricas, sem calibração clínica. O botão Impulso da interface aplica intensidades deliberadamente diferentes.
5. Em uma cópia, mude apenas a rigidez ou o amortecimento. Preveja o efeito, repita o mesmo ensaio e guarde os dois relatórios. Se o atraso parecer correto mas a amplitude estiver errada, confira escala e frequência antes de alterar a malha. Valide um segundo movimento que não entrou no ajuste. Não force o resultado a coincidir com os números internos do exemplo.
6. Verifique esfera e placa separadamente. Esses contatos são aproximações locais. Um teste de oscilação livre não comprova ausência de penetração ou conservação de volume.

Entregue uma tabela breve com fonte, hipótese, parâmetro alterado, medida anterior, medida nova, decisão e limitações. Sem dados de referência mensuráveis, identifique a escolha como artística. Um modelo gerado com os valores iniciais serve como linha de base para a próxima revisão.
