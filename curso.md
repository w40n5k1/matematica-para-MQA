# O curso

## 1. Alvo

A matemática necessária para cursar Introdução à Mecânica Quântica (MQA). O mapa completo está em [`fontes/mqa_mapa.md`](fontes/mqa_mapa.md). Em resumo, o MQA cobra:

- na primeira unidade (física clássica e ondas): derivadas e regra da cadeia, o oscilador harmônico como equação diferencial, derivadas parciais, a equação de onda e a separação de variáveis, identidades trigonométricas, a exponencial complexa, e autovetores de matrizes pequenas (modos normais de massas e molas);
- na segunda unidade (equação de Schrödinger): operadores diferenciais e autofunções, integrais de normalização e de valor esperado, sistemas lineares para casar coeficientes, funções pares e ímpares;
- na terceira unidade (vetores e operadores): bases ortonormais, projetores, mudança de base, rotações, matrizes de Pauli, notação de Dirac, operadores auto-adjuntos, comutadores, exponencial de operador, transformada de Fourier como mudança de base, delta de Dirac, integrais gaussianas.

Estatística não é tópico do curso. Problemas de estatística podem aparecer como exemplo.

## 2. Sequência

Estão prontas as listas 0 e 1, recomendadas a todos. O resto é plano, e pode mudar. Das listas seguintes, cada estudante pula o que já conhece.

| Unidade | Fonte | Lista |
|---|---|---|
| Laboratório no plano | applet [Matrizes e Vetores no plano](https://w40n5k1.github.io/vetores-matrizes/) | [Lista 0](listas/lista0/lista0.pdf) |
| Vetores, combinações lineares, base | Essence of linear algebra, vídeos 1 e 2 | [Lista 1](listas/lista1/lista1.pdf) |
| Transformações lineares, produto de matrizes | vídeos 3, 4 e 5 | planejada |
| Números complexos: norma, produto, fórmula de Euler | Lockdown Math, episódios 2 a 5 | planejada |
| Determinante, sistemas lineares, inversa | vídeos 6, 7 e 8 | planejada |
| Mudança de base, autovetores | vídeos 13, 14 e 15 | planejada |
| Cálculo essencial: derivada, regra da cadeia, exponencial | a escolher | planejada |
| Equações diferenciais e ondas; produto escalar e projetores; funções como vetores; álgebra linear para a quântica | a escolher | planejadas |

As duas séries de vídeos são do canal 3Blue1Brown.

## 3. As listas

A Lista 0 é um laboratório, feito com o applet aberto. As outras acompanham um bloco de vídeos e têm cinco partes:

- **A, conferência dos vídeos:** perguntas curtas, que só exigem ter assistido com atenção.
- **B, contas:** a fluência que os vídeos não treinam, no mínimo necessário.
- **C, conceito:** explicar, mostrar, decidir. É a parte principal.
- **D, ponte para o MQA:** o mesmo conteúdo no contexto e na notação da mecânica quântica.
- **E, no computador:** sempre opcional, e não exige saber programar.

**Numeração.** Letra só para a parte; depois, só números. C4 é a quarta questão da parte C, e C4.1, o seu primeiro item. De uma lista para outra, cita-se L1.C4.1.

**Notação.** Um vetor é sempre escrito como combinação linear de vetores de base, e não como uma lista ordenada de números. A notação é a de Dirac, com kets, exceto no início: as partes A a C da Lista 1 usam $\hat\imath$ e $\hat\jmath$, como os vídeos. Os exemplos são em duas dimensões, na medida do possível.

## 4. Para quem quer uma fonte mais formal

Dois livros, para consulta. Não são exigência, e nenhuma lista depende deles. Os dois são em inglês.

- Sheldon Axler, *Linear Algebra Done Right*, 4ª edição, Springer, 2024. Gratuito no site do autor: https://linear.axler.net . Escrito para estudantes de matemática, como segundo curso de álgebra linear: espaços vetoriais abstratos, demonstrações, e os determinantes só no fim.
- Giovanni Landi e Alessandro Zampini, *Linear Algebra and Analytic Geometry for Physical Sciences*, Springer, 2018: https://doi.org/10.1007/978-3-319-78361-1 . Escrito para estudantes de física e engenharia, com cerca de 250 exercícios resolvidos e uma seção sobre os bras e kets de Dirac (8.2). Não é gratuito: procure na biblioteca da sua universidade.

| Assunto | Axler | Landi e Zampini |
|---|---|---|
| vetores, combinações lineares, base | 1B, 2A e 2B | 2.1, 2.3 e 2.4 |
| transformações lineares, matrizes, produto de matrizes | 3A e 3C | 4.1, 7.1 e 7.8 |
| números complexos | 1A | apêndice A |
| determinantes e sistemas lineares | 9C (determinantes) | capítulos 5 e 6 |
| mudança de base | 3D | 7.9 |
| autovetores | capítulo 5 | capítulo 9 |
| produto escalar, bras, projeções | 3F e 6A a 6C | capítulo 3, 8.2 e 10.3 |
| operadores auto-adjuntos e unitários | 7A, 7B e 7D | capítulos 10 e 12 |
| rotações e exponencial de matriz | | capítulo 11 |

**Cuidado com uma convenção.** No produto interno complexo de Axler, a linearidade é no primeiro vetor. Na física, e em Landi e Zampini, é no segundo. O $\langle u, v\rangle$ de Axler é o $\langle v|u\rangle$ dos kets.

## 5. Compilar

Cada lista compila com `pdflatex listaN.tex`, duas vezes, na pasta da lista. A figura da Lista 0 é a tela do applet publicado, tirada por `figs.py`.
