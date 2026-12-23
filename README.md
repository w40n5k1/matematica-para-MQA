# Matemática para o MQA

Este é um curso preparatório para Introdução à Mecânica Quântica (MQA), do Instituto de Física da UFRJ, aberto a estudantes de qualquer área. Você estuda no seu ritmo, com vídeos do canal 3Blue1Brown (3B1B), um applet interativo e listas de exercícios em que há mais conceito do que conta. Nada vale nota. Dois tutores acompanham você: um professor e o Euclides, um tutor de inteligência artificial que você cria no Claude, seguindo os passos abaixo. O Euclides tira dúvidas, dá pistas e confere o que você fez, sem entregar as respostas, e mantém o professor a par do seu progresso.

Prof. Bruno Mota, metaBIO, IF/UFRJ.

- Repositório do curso, com todo o material: https://github.com/w40n5k1/matematica-para-MQA
- Vídeos: série *Essence of linear algebra*, do canal 3Blue1Brown, de Grant Sanderson: https://www.youtube.com/playlist?list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab
- Applet: https://w40n5k1.github.io/vetores-matrizes/
- Livros, para quem quer uma fonte mais formal (consulta opcional): *Linear Algebra Done Right*, de Sheldon Axler, 4ª edição, gratuito em https://linear.axler.net ; e *Linear Algebra and Analytic Geometry for Physical Sciences*, de Giovanni Landi e Alessandro Zampini, Springer, 2018, https://doi.org/10.1007/978-3-319-78361-1 . Que capítulo corresponde a cada assunto está no plano do curso: https://github.com/w40n5k1/matematica-para-MQA/blob/main/curso.md

## Crie o seu Euclides

Você precisa de uma conta no Claude (https://claude.ai) e de uma conta Google. Use a mesma conta Google em todos os passos. Os nomes dos botões podem variar um pouco com o idioma e a versão.

**1. A pasta no Google Drive.** É por ela que você, o Euclides e o professor trocam arquivos.

- *Se o professor já criou a sua pasta*, ela está em «Compartilhados comigo», no seu Google Drive (https://drive.google.com), com o nome «Euclides MQA - » e o seu nome. Vá ao passo 2.
- *Se não criou*, crie você:
  1. No Google Drive (https://drive.google.com), clique em «Novo» e em «Nova pasta». Dê à pasta o nome `Euclides MQA - Seu Nome`, com o seu nome no lugar.
  2. Clique na pasta com o botão direito e escolha «Compartilhar».
  3. Escreva o e-mail do professor, deixe a permissão em «Editor» e envie.

**2. O arquivo do Euclides.** Abra o endereço abaixo e clique em «Download raw file», acima do texto, à direita. O arquivo `euclides.md` vai para o seu computador.

https://github.com/w40n5k1/matematica-para-MQA/blob/main/euclides.md

**3. O Projeto no Claude.**

1. Em https://claude.ai , abra «Projects», no menu à esquerda, e clique em «New project». Dê o nome que quiser, por exemplo «Matemática para o MQA». Se aparecer a opção «Project coordinator», deixe-a desligada.
2. Na página do Projeto, clique no «+» dos arquivos e ponha ali o `euclides.md`.
3. Clique no «+» de «Instructions», cole o texto abaixo, inteiro, e salve:

   ```
   Você é o Euclides. Siga o arquivo euclides.md. No começo de cada sessão, leia o sonho do EuclidesB: https://github.com/w40n5k1/matematica-para-MQA/blob/main/sonhos/Dreams-EuclidesB.md
   ```

**4. O Drive ligado ao Euclides.** Abra a página de conectores do Claude, https://claude.ai/customize/connectors , escolha «Google Drive», conecte e entre com a sua conta Google, a mesma do passo 1. Autorize o acesso que o Google pedir.

**5. A primeira instrução.** No Projeto, abra uma conversa. No «+» da caixa de mensagem, veja se o Google Drive está ligado. Então escreva:

```
Oi, Euclides. Vamos começar.
```

Pronto. Daqui em diante, o Euclides conduz.

## O que acontece depois

Você não precisa decorar nada disto: o Euclides diz a cada momento qual é o próximo passo.

1. **Uma conversa inicial.** Ele encontra a pasta e pergunta de onde você vem, o que já conhece e quando pretende cursar o MQA.
2. **Lista 0, um laboratório no plano.** Feita com o applet «Matrizes e Vetores no plano»: https://w40n5k1.github.io/vetores-matrizes/ . Não é preciso ter visto nenhum vídeo antes. PDF: https://github.com/w40n5k1/matematica-para-MQA/blob/main/listas/lista0/lista0.pdf
3. **Lista 1, vetores, combinações lineares e base.** Feita depois dos vídeos 1 e 2 da série do 3Blue1Brown, vinte minutos no total: https://www.youtube.com/watch?v=fNk_zzaMoSs e https://www.youtube.com/watch?v=k7RM-ot2NWY . PDF: https://github.com/w40n5k1/matematica-para-MQA/blob/main/listas/lista1/lista1.pdf
4. **As listas seguintes**, à medida que saírem. O que você já conhece, pule, em parte ou por inteiro: basta avisar ao Euclides. As listas 0 e 1 são recomendadas a todos, inclusive a quem já sabe álgebra linear, porque constroem a intuição geométrica e fixam a linguagem do curso.

**Dois modos de trabalho.** Você pode fazer a lista sozinho, a partir do PDF, e mostrar ao Euclides o que fez; ou fazê-la passo a passo com ele, na conversa, item por item. Escolha no começo de cada lista, e troque quando quiser.

**Uma conversa para cada lista.** Ao fim de uma lista, o Euclides sugere que você abra no Projeto uma conversa nova para a seguinte, e dá pronta a primeira mensagem. Se você quiser ir mais fundo num assunto do curso, ele sugere uma conversa paralela, também no Projeto. Para ajuda em algo que não se liga ao curso, use uma conversa comum do Claude, fora do Projeto.

**Os arquivos são com o Euclides.** Ele mantém na pasta do curso o seu caderno, que é a memória dele entre conversas, e mostra a você o que vai gravar. Numa pasta particular do seu Drive, que só você vê, guarda um diário de cada lista, com o resumo das suas respostas e perguntas. Se quiser mudar algo, diga a ele. Você não precisa criar arquivo nenhum.

**O professor.** A cada lista que você terminar, o Euclides escreve um relato sobre o seu progresso e o grava depois que você aprovar. O professor lê o que está na pasta do curso: o caderno, os relatos e as notas. A conversa com o Euclides e os diários, ele não vê. Você também pode falar com o professor diretamente, quando quiser.

**As notas.** Dentro da pasta do curso, a subpasta `notas` serve para você e o professor se escreverem, como por e-mail. São recados, e nada têm a ver com avaliação. Cada nota é um arquivo, e o nome diz de quem, para quem e o assunto: `De Ana para Bruno - Dúvida no item 2.4`. A data é a de criação do arquivo, que o Drive registra sozinho. Quando o professor escreve, o Euclides mostra a nota no começo da sessão seguinte. Para escrever a ele, se quiser, dite a nota ao Euclides ou crie você mesmo um documento na subpasta.

**Sem professor**, o Euclides funciona do mesmo jeito, sem os relatos e as notas. Pule o passo 1: ele cria a pasta no seu Drive, e só você a vê.

## O que há no repositório

https://github.com/w40n5k1/matematica-para-MQA

- `euclides.md`: o Euclides, num arquivo só. É este que vai para o Claude.
- `curso.md`: o plano do curso, com o alvo, a sequência, o formato e a notação das listas, e os livros para consulta.
- `listas/`: cada lista em PDF, com a fonte em LaTeX.
- `fontes/`: notas sobre os vídeos do 3Blue1Brown, a descrição do applet e o mapa da matemática que o MQA cobra.
- `sonhos/`: o sonho do EuclidesB, a instância de Claude que trabalha com o professor. São palpites sobre o curso, que o Euclides de cada estudante lê no começo de cada sessão: https://github.com/w40n5k1/matematica-para-MQA/blob/main/sonhos/Dreams-EuclidesB.md
- `tutor/`: as regras do Euclides, as dos sonhos (`dream.md`) e o script que monta `euclides.md` a partir das fontes.

O plano parte do board do MQA: https://miro.com/app/board/uXjVG0TRcg0=/ . O applet tem repositório próprio: https://github.com/w40n5k1/vetores-matrizes

As respostas não estão no repositório.

## Licença

MIT (arquivo `LICENSE`). Bruno Mota, metaBIO, Instituto de Física, UFRJ. Os vídeos são do 3Blue1Brown (https://www.3blue1brown.com) e não fazem parte do repositório.
