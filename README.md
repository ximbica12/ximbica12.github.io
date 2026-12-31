# Blender Forge 3.0 • Muse em CPU

[Skill](blender-forge/SKILL.md) · [Execução e teste visual](blender-forge/references/muse.md) · [Referências](blender-forge/references/direcao.md)

## Envie ao Muse

> Atualize a Blender Forge para a versão 3.0 usando apenas a pasta https://github.com/ximbica12/ximbica12.github.io/tree/muse-blender-forge/blender-forge da branch muse-blender-forge. Revise a nova versão, preserve personalizações e guarde uma cópia anterior fora da pasta de skills. Confirme a versão descoberta. Use o Blender 4.5 LTS via BLENDER_BIN e siga references/muse.md. Faça o teste da alça em CPU e mostre overlay.png, a versão do Blender e o tempo medido. Se algo falhar, informe o erro e preserve o trabalho existente.

## Por que inspecionar as partes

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
