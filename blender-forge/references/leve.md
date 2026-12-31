# Revisão de forma sem Blender

Em tarefas de torso com CPU e memória limitada, prefira o editor local scripts/lite.py para variações de forma. Ele usa Python 3, NumPy e Pillow. Funciona sem GPU, rede ou compilação. Trabalha sobre uma malha existente. Para criar uma forma do zero, mantenha o bloqueio paramétrico em Python ou construa a base no Blender conforme o projeto.

## Escolha a entrada

- Com OBJ triangulado já disponível, confira se representa a versão correta, Z para cima e frente em −Y. Vá diretamente às vistas. Se a área já estiver em outra orientação, ajuste uma cópia antes de medir.
- Com apenas .blend, use o Blender verificado conforme muse.md para exportar somente as malhas relevantes uma vez. Para uma única inspeção ou quando precisar de materiais, pode ser mais útil ir direto ao Blender. Se o Blender não abrir por falta de memória, procure um OBJ anterior no projeto e sinalize sua versão. O modo leve não lê .blend.
- Trate menos de 1536 MiB disponíveis como sinal para usar uma cópia simples. Prefira 10 a 50 mil triângulos e um processo por vez. O leitor limita vértices e triângulos a 250 mil cada. Não reduza o mestre. Em cópia, reduza primeiro a subdivisão de exibição sem destruir o perfil, a dobra ou a axila. O exportador não simplifica sozinho.

A partir da pasta da skill, ajuste D e Torso ao projeto real. Cada saída deve ser nova. O primeiro comando Python só é necessário se a cópia OBJ ainda não existir.

```sh
D="$HOME/workspace/projeto"
python3 scripts/forge.py proxy "$D/torso-v01.blend" "$D/base-v01.obj" Torso
python3 scripts/lite.py "$D/base-v01.obj" "$D/vistas-v01" --size 256
```

Também é possível usar `python3 scripts/forge.py views entrada.obj vistas`. A extensão OBJ seleciona o editor leve antes de procurar Blender. O exportador captura a malha avaliada no quadro atual em coordenadas mundiais. Inclui modificadores de exibição e junta objetos em um só arquivo. Preserve o original para outras poses.

## Ajuste local por região

Leia minimum e maximum em mesh.json. Localize o ponto de interesse nas coordenadas da malha e escolha os raios em X, Y e Z. Crie um arquivo JSON de operações. Exemplo sintático em unidades arbitrárias, sem vínculo com medidas humanas.

```json
[
  {"center":[1,0,0],"radii":[0.7,0.7,0.7],"delta":[0.08,0,0]}
]
```

Cada operação desloca vértices no interior de um elipsoide. O peso cai suavemente até zero na borda. O deslocamento máximo é delta no centro. As operações atuam na ordem indicada. Faça alterações pequenas em cópias, começando pelo contorno. Limite a profundidade da região para não mover costas, braços ou o lado oposto. O pincel age por distância espacial, mesmo sobre superfícies separadas. Ele não preserva volume automaticamente nem resolve colisões.

```sh
python3 scripts/lite.py "$D/base-v01.obj" "$D/v02" --brush "$D/ajustes.json"
python3 scripts/compare.py "$D/vistas-v01/right.png" "$D/v02/right.png" "$D/diferenca"
```

Abra as seis imagens e confira os extremos numéricos. Guarde a base e o JSON para reproduzir a mudança. A saída edited.obj é geometria estática triangulada, sem UV, materiais, grupos, esqueleto ou shape keys. Use como guia de escultura em uma cópia do mestre. Não substitua o mestre por ela. O enquadramento automático muda conforme o contorno. As vistas têm iluminação simplificada, sem sombras projetadas, texturas ou física. Use Blender para validar contatos, deformação, animação, acabamento e exportação do projeto editável. Se o pedido for apenas uma malha estática, valide o OBJ reabrindo-o e confira a escala antes de entregar.
