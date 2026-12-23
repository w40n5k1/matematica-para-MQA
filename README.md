# Matemática para o MQA

Este é um curso preparatório para Introdução à Mecânica Quântica (MQA), do Instituto de Física da UFRJ, aberto a estudantes de qualquer área. Você estuda no seu ritmo, com vídeos curtos, um applet interativo e listas de exercícios em que há mais conceito do que conta. Nada vale nota. Dois tutores acompanham você: um professor e o Euclides, um tutor de inteligência artificial que você cria no Claude, seguindo os passos abaixo. O Euclides tira dúvidas, dá pistas e confere o que você fez, sem entregar as respostas, e mantém o professor a par do seu progresso.

Prof. Bruno Mota, metaBIO, IF/UFRJ.

## Crie o seu Euclides

Você precisa de uma conta no [Claude](https://claude.ai) e de uma conta Google. Use a mesma conta Google em todos os passos. Os nomes dos botões podem variar um pouco com o idioma e a versão.

**1. A pasta no Google Drive.** É por ela que você, o Euclides e o professor trocam arquivos.

- *Se o professor já criou a sua pasta*, ela está em «Compartilhados comigo», no seu [Google Drive](https://drive.google.com), com o nome «Euclides MQA - » e o seu nome. Vá ao passo 2.
- *Se não criou*, crie você:
  1. No [Google Drive](https://drive.google.com), clique em «Novo» e em «Nova pasta». Dê à pasta o nome `Euclides MQA - Seu Nome`, com o seu nome no lugar.
  2. Clique na pasta com o botão direito e escolha «Compartilhar».
  3. Escreva o e-mail do professor, deixe a permissão em «Editor» e envie.

**2. O arquivo do Euclides.** Abra [`euclides.md`](euclides.md) e clique em «Download raw file», acima do texto, à direita. O arquivo vai para o seu computador.

**3. O Projeto no Claude.**

1. Em [claude.ai](https://claude.ai), abra «Projects», no menu à esquerda, e clique em «New project». Dê o nome que quiser, por exemplo «Matemática para o MQA». Se aparecer a opção «Project coordinator», deixe-a desligada.
2. Na página do Projeto, clique no «+» dos arquivos e ponha ali o `euclides.md`.
3. Clique no «+» de «Instructions», cole a linha abaixo e salve:

   ```
   Você é o Euclides. Siga o arquivo euclides.md.
   ```

**4. O Drive ligado ao Euclides.** Abra a página de [conectores](https://claude.ai/customize/connectors) do Claude, escolha «Google Drive», conecte e entre com a sua conta Google, a mesma do passo 1. Autorize o acesso que o Google pedir.

**5. A primeira instrução.** No Projeto, abra uma conversa. No «+» da caixa de mensagem, veja se o Google Drive está ligado. Então escreva:

```
Oi, Euclides. Vamos começar.
```

Pronto. Daqui em diante, o Euclides conduz.

## O que acontece depois

Você não precisa decorar nada disto: o Euclides diz a cada momento qual é o próximo passo.

1. **Uma conversa inicial.** Ele encontra a pasta e pergunta de onde você vem, o que já conhece e quando pretende cursar o MQA.
2. **Lista 0, um laboratório no plano.** Feita com o applet [Matrizes e Vetores no plano](https://w40n5k1.github.io/vetores-matrizes/). [PDF da Lista 0](listas/lista0/lista0.pdf). Não é preciso ter visto nenhum vídeo antes.
3. **Lista 1, vetores, combinações lineares e base.** Feita depois dos vídeos 1 e 2 da série [Essence of linear algebra](https://www.youtube.com/playlist?list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab), do canal 3Blue1Brown, vinte minutos no total. [PDF da Lista 1](listas/lista1/lista1.pdf).
4. **As listas seguintes**, à medida que saírem. O que você já conhece, pule, em parte ou por inteiro: basta avisar ao Euclides. As listas 0 e 1 são recomendadas a todos, inclusive a quem já sabe álgebra linear, porque constroem a intuição geométrica e fixam a linguagem do curso.

**Os arquivos são com o Euclides.** Ele cria e atualiza na pasta o seu caderno, que é a memória dele entre conversas, e mostra a você o que vai gravar. Se quiser mudar algo, diga a ele. Você só cria um arquivo se quiser, para guardar notas suas.

**O professor.** A cada lista que você terminar, o Euclides escreve um relato sobre o seu progresso e o grava depois que você aprovar. O professor lê o que está na pasta, inclusive o caderno, e responde por lá. A conversa com o Euclides ele não vê. Você também pode falar com o professor diretamente, quando quiser.

**Sem professor**, o Euclides funciona do mesmo jeito, sem os relatos. Pule o passo 1: ele cria a pasta do caderno no seu Drive, e só você a vê.

## O que há aqui

| Onde | O quê |
|---|---|
| [`curso.md`](curso.md) | o plano do curso: alvo, sequência, formato e notação das listas |
| [`euclides.md`](euclides.md) | o tutor, num arquivo só: é este que vai para o Claude |
| [`tutor/`](tutor) | as regras do tutor e o script que monta `euclides.md` a partir das fontes |
| [`listas/`](listas) | cada lista em PDF, com a fonte em LaTeX |
| [`fontes/3b1b_algebra_linear.md`](fontes/3b1b_algebra_linear.md) | notas sobre o conteúdo dos 16 vídeos; `check_3b1b.py` confere a aritmética |
| [`fontes/mqa_mapa.md`](fontes/mqa_mapa.md) | a matemática que o MQA cobra, bloco a bloco |
| [`fontes/applet.md`](fontes/applet.md) | o que o applet mostra e as matrizes do menu |

O plano parte do [board do MQA](https://miro.com/app/board/uXjVG0TRcg0=/). O applet tem repositório próprio: [vetores-matrizes](https://github.com/w40n5k1/vetores-matrizes).

As respostas não estão neste repositório. Professores podem pedi-las a Bruno Mota.

## Licença

MIT (ver [`LICENSE`](LICENSE)). Bruno Mota, metaBIO, Instituto de Física, UFRJ. Os vídeos são do canal 3Blue1Brown e não fazem parte deste repositório.
