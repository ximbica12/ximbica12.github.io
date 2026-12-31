# Blender Forge 3.1 • Muse em CPU

[Guia de torso adulto](blender-forge/references/torso.md) · [Skill](blender-forge/SKILL.md) · [Configuração](blender-forge/references/muse.md)

## Atualização para o Muse

> Atualize a Blender Forge para 3.1 pela pasta https://github.com/ximbica12/ximbica12.github.io/tree/muse-blender-forge/blender-forge e preserve suas personalizações. Confira a versão, leia references/torso.md e use o Blender 4.5 LTS em CPU. Para estudos de torso, recupere as referências do projeto e use views com --torso para conferir a forma em seis ângulos.

## Revisão de anatomia

A versão 3.1 inclui construção do tronco, volume do busto, distribuição de peso, contato e deformação. As câmeras ortográficas cobrem frente, dois perfis, dois ângulos frontais de três quartos e costas. O guia distingue proporções observadas de decisões artísticas.

## Teste opcional de comparação de silhuetas

O exemplo a seguir usa um produto para testar o comparador de imagens. Para anatomia, use as vistas do próprio projeto.

![Alça ausente destacada em laranja](alca.png)

O teste compara a xícara completa com uma variante sem alça. As dimensões da silhueta continuam iguais e a interseção sobre união chega a 91,4% no teste local. A área laranja revela a peça que falta. O comparador usa Python externo com Pillow e NumPy. O lançador seleciona até quatro threads e reduz o custo das prévias sob pressão de memória. A busca de referências começa pelo Wikimedia Commons. Openverse é opcional.

![Estudo original de porcelana](porcelana.jpg)

## O que foi testado

Estudo original com perfil de revolução, 40 caneluras, seção elíptica ao longo de curva Bézier e acabamento dourado. Teste local em Blender 4.3.2 com Cycles CPU. A prévia de 256 px levou 0,91 s de render e a versão de 960 px levou 80,84 s. Os tempos variam por ambiente. As imagens abaixo mostram as vistas em material neutro. O exemplo é para visualização de produto. A alça continua separada do corpo para edição.

![Inspeção da forma](vistas.jpg)

A CLI gratuita usa Python padrão e consultas públicas a Wikimedia Commons e Openverse. Não exige chave. Pode haver limites, erros de rede ou metadados incompletos. A instalação de terceiros por URL depende dos recursos que a sessão oferece.

## Exercício adicional de física

Peça ao Muse para rodar o laboratório em pasta nova, auditar os quatro sólidos e explicar a diferença entre queda calculada e observada. Depois, peça a flange de seis furos do guia, com relatório de medidas e prévia em três quartos.

Blender 4.3.2 • 60 fps • 150 quadros • queda de 1,20 m • primeiro mínimo medido em 0,500 s • previsão de 0,495 s. O laboratório usa Blender em segundo plano, sem pacotes Python adicionais. A instalação da skill não instala o Blender.

A pasta agents contém metadados opcionais para outros leitores de skills. O Muse pode usar SKILL.md e skill.yaml diretamente.
