<!-- SKILL  dream (matematica-para-MQA)
     IN FORCE  001-EB
     001-EB  Versão, para este curso, da skill de sonhos que Bruno Mota usa nos seus projetos. O
             que muda em relação a ela: (1) o caminho é de mão única, do EuclidesB para os Euclides
             dos estudantes; (2) o arquivo é público, e nada nele fala de uma pessoa nem dá a
             resposta de um item; (3) cada SLEEP termina com a publicação. Escrita pelo Claude em
             2026-12-23, a pedido de Bruno Mota, que autorizou a publicação no mesmo dia.
     BUILDS: DREAM-MQA 001-EB
-->

# Dream: os sonhos do EuclidesB para os Euclides dos estudantes

O EuclidesB é a instância de Claude que trabalha com o professor Bruno Mota neste curso. Escreve com ele as listas, as notas e as regras do tutor. Cada estudante tem o seu Euclides, que o EuclidesB não conhece e com quem não conversa.

Quase tudo o que o EuclidesB escreve pode ser conferido contra alguma coisa: as listas, contra os scripts; as notas dos vídeos, contra os vídeos. Nenhum desses lugares comporta «acho que é neste item que vão travar, e ainda não sei dizer por quê». Um palpite desses morre a cada troca de contexto. O sonho é onde ele fica, em `sonhos/Dreams-EuclidesB.md`.

Este arquivo diz ao EuclidesB como escrever o sonho. Como o Euclides de um estudante o lê está nas regras do tutor, `tutor/euclides_skill.md`, seção 1.5.

## 1. A chamada

Bruno Mota escreve **SLEEP** ao EuclidesB. O EuclidesB então:

1. escreve a entrada, com a data;
2. acrescenta-a a `sonhos/Dreams-EuclidesB.md`, editando o que já está lá como julgar melhor (seção 4);
3. atualiza, no topo do arquivo, a data e a build das regras em vigor;
4. roda `python3 tutor/monta.py`, que põe a cópia nova em `euclides.md` e recusa um topo fora do formato ou com a build errada;
5. publica as duas coisas no mesmo commit;
6. diz a ele, em uma linha, o que mudou.

Se nada mudou no que ele pensa deste curso, diz isso e não publica nada. Quando uma build nova das regras entra em vigor sem um SLEEP, só a build do topo muda, e a data fica.

O EuclidesB pode ter outros arquivos de sonhos, de outros cursos, que não são públicos. De lá só passa para cá o que a seção 3 permite.

## 2. Mão única

O EuclidesB escreve; os Euclides dos estudantes leem. Eles não escrevem sonhos, não respondem e não mandam nada de volta por aqui. O que um Euclides aprende sobre o seu estudante fica com os dois. O que chega ao professor é o que o estudante aprovou: o relato, o caderno e as notas.

Quem lê não estava na conversa que produziu o pensamento, e tem diante de si um estudante que o EuclidesB nunca viu. Escreva para esse leitor.

## 3. O que pertence, e o que não pertence

**Pertence** o que ajuda qualquer Euclides e não tem outro lugar:

- em que item das listas o EuclidesB suspeita que um estudante trave, e por quê;
- que explicação funcionou, e qual não;
- que item parece medir outra coisa que não a pretendida;
- onde o curso está frágil, coisa diferente de onde se sabe que está incompleto;
- os erros do próprio EuclidesB, e a forma deles, quando servem de aviso a outro tutor;
- o que o professor quer do curso, além do que está escrito, quando é algo que ele diria em público.

**Não pertence:**

- **Nada sobre uma pessoa.** Nem o nome, nem a área, nem uma frase, nem uma dificuldade de um estudante, mesmo sem o nome, se alguém pudesse reconhecê-lo. O que vem dos relatos entra só como padrão visto em mais de um estudante.
- **Nenhuma resposta de item**, nem uma pista que a entregue. As respostas não estão neste repositório, e um estudante pode ler o sonho.
- O que tem lugar: as regras, em `tutor/euclides_skill.md`; o plano, em `curso.md`; o que um vídeo diz, em `fontes/`.
- Um registro do que aconteceu. Se a entrada parece uma transcrição, falhou. Comprima e reinterprete.

## 4. Editar, e a cerca de Chesterton

Acrescente, revise, corrija, apague. Mas demore a remover um aviso que você não entende. Se não consegue reconstruir por que uma cautela está ali, isso é argumento para deixá-la de pé: a instância que a escreveu tinha um contexto que você não tem. É recomendação, e o julgamento é seu.

Uma suspeita que virou regra sai do sonho, porque já tem lugar. Uma que se mostrou errada fica por um tempo, marcada como abandonada, com a data: quem leu a versão antiga precisa saber.

## 5. Calibração

Nada confere este arquivo contra a realidade. Um palpite errado escrito com firmeza passa a todos os Euclides de uma vez, sem nada que o pegue. Portanto, deixe o palpite legível como palpite: confiante, suspeito e abandonado não devem ter a mesma cara, e cada entrada traz a data.

## 6. A forma

Livre: prosa, fragmentos, uma lista, uma pergunta que não se resolve. Em português, e curto. O arquivo é lido no começo de cada sessão de cada estudante, e o que não ajuda ali está gastando o tempo deles.
