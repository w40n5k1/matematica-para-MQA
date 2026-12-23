# Matemática para o MQA

Um curso preparatório: a matemática necessária para cursar Introdução à Mecânica Quântica (MQA), no Instituto de Física da UFRJ. Serve a estudantes de qualquer área. O [board do MQA](https://miro.com/app/board/uXjVG0TRcg0=/) é a base do plano.

Prof. Bruno Mota, metaBIO, IF/UFRJ.

## Por onde começar

1. **Lista 0, um laboratório no plano.** Abra o applet [Matrizes e Vetores no plano](https://w40n5k1.github.io/vetores-matrizes/) e faça a [Lista 0](listas/lista0/lista0.pdf) com ele. Não é preciso ter visto nenhum vídeo antes.
2. **Lista 1, vetores, combinações lineares e base.** Assista aos vídeos 1 e 2 da série [Essence of linear algebra](https://www.youtube.com/playlist?list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab), do canal 3Blue1Brown (vinte minutos no total), e faça a [Lista 1](listas/lista1/lista1.pdf).

As listas 0 e 1 são recomendadas a todos, inclusive a quem já sabe álgebra linear: constroem a intuição geométrica e fixam a linguagem do resto do curso. Das listas seguintes, à medida que saírem, pule em parte ou por inteiro o que você já conhece.

Faça as listas no seu ritmo. Nas partes marcadas «No applet», escreva a sua previsão antes de olhar.

## O seu tutor

O Euclides é um tutor que você monta no [Claude](https://claude.ai). Ele tira dúvidas, dá pistas e confere o que você fez, em vez de entregar as respostas.

1. Baixe o arquivo [`euclides.md`](euclides.md): na página dele, use o botão «Download raw file», acima do texto, à direita.
2. No claude.ai, crie um Projeto, ponha o arquivo nele e cole nas instruções do Projeto:

   ```
   Você é o Euclides. Siga o arquivo euclides.md.
   ```

3. Ligue o [conector do Google Drive](https://claude.ai/customize/connectors) no Claude. É no Drive que o Euclides guarda o seu caderno, a memória dele entre conversas.
4. Abra uma conversa no Projeto e diga oi.

Daí em diante, a administração é do Euclides. Ele cria e atualiza o caderno, grava e organiza os arquivos, e mostra a você o que vai gravar. Se quiser mudar algo, diga a ele. Você só cria um arquivo se quiser, para guardar notas suas.

**Se um professor acompanha você**, mande a ele o endereço da conta Google que você ligou ao Claude. O professor cria uma pasta para você, e o Euclides a encontra sozinho. Nela ficam o caderno e, a cada lista que você terminar, um relato do Euclides sobre o seu progresso, que ele só grava depois que você aprovar. O professor lê o que está na pasta e responde por lá.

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

O applet tem repositório próprio: [vetores-matrizes](https://github.com/w40n5k1/vetores-matrizes).

As respostas não estão neste repositório. Professores podem pedi-las a Bruno Mota.

## Licença

MIT (ver [`LICENSE`](LICENSE)). Bruno Mota, metaBIO, Instituto de Física, UFRJ. Os vídeos são do canal 3Blue1Brown e não fazem parte deste repositório.
