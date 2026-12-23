# Mapa do MQA: a matemática que o curso de Introdução à Mecânica Quântica cobra

Registro de fonte do curso. Escrito em 2026-12-01 pelo Claude, a pedido de Bruno Mota. É o alvo contra o qual o plano de `curso.md` se mede.

## 1. Proveniência e limites

Fonte: o board Miro do curso de Bruno Mota, https://miro.com/app/board/uXjVG0TRcg0=/ , lido pelo conector do Miro em 2026-12-01. O board tem 102 quadros com título (mais um "Frame 1" vazio). Li todas as caixas de texto de todos os quadros.

O que não foi lido: as equações. No board elas são imagens (871 imagens) e o conector só devolve o texto. Este mapa vem dos títulos e das frases, nunca das fórmulas. Onde o enunciado de um exercício está numa imagem, aparece só o número. Convenções que dependem das fórmulas (sinais na transformada de Fourier, unidades, definição exata de u e v na molécula diatômica) estão em aberto.

Ordem: o board não numera os quadros. A ordem abaixo é a da posição, de cima para baixo e da esquerda para a direita. É uma inferência. A numeração dos exercícios (1.x, 2.x, 3.x) é do próprio board e é compatível com essa ordem; as três "unidades" abaixo seguem essa numeração.

O asterisco em exercícios (1.2*, 3.9*) é do board. Segundo Bruno Mota, os exercícios com asterisco formam a lista a ser entregue antes de cada prova. Os que encontrei no texto do board: 1.2*, 1.5*, 1.5a*, 1.6*, 1.8*, 1.9*, 1.11*, 1.14*, 2.2*, 2.3*, 3.2*, 3.9*, 3.10*, 3.11*.

## 2. O board, bloco a bloco

### Unidade 1: física clássica e ondas

| # | Quadros | Matemática que o texto usa | Exercícios |
|---|---|---|---|
| 1 | A física clássica: partículas ou ondas; Física newtoniana (4) | trajetória X(t) e suas derivadas como vetores em 3D; EDOs com estado inicial X(0), X'(0); conservação de energia como dE/dt = 0; aceleração tangencial e normal, movimento circular | 1.1, 1.2* |
| 2 | OHS (4) | aproximação quadrática de um potencial perto do mínimo; EDO do oscilador e soluções seno e cosseno, amplitude e fase; separação de variáveis e integração; espaço de fase (plano p-x); Hamiltoniana e derivadas parciais de H(x, p); soluções exponenciais complexas e a pergunta sobre independência em relação a seno e cosseno | 1.5*, 1.5a*, 1.5b, um extra, 1.6*, 1.7 |
| 3 | Eletromagnetismo (2) | equações de Maxwell sem cargas; derivadas parciais; chegada à equação de onda | 1.3, 1.4 |
| 4 | A onda plana em 1D; em 2D e 3D | funções de duas, três e quatro variáveis; equação de onda em mais dimensões | |
| 5 | Soluções da equação de onda (6 quadros: propagantes, estacionárias, soma, condições de contorno) | regra da cadeia para uma função arbitrária de um argumento linear em x e t; relação de dispersão; separação de uma EDP em duas EDOs; onda estacionária como soma de duas propagantes; condições de contorno que restringem k e ω; coeficientes de Fourier, apresentados como "componentes de um vetor" | 1.8*, 1.9* |
| 6 | A exponencial complexa; Ondas planas, uma solução à procura de uma equação | fórmula de Euler; cosseno e seno por exponenciais imaginárias; plano complexo e vetor tangente ao círculo unitário; cosh e senh; o número z = a + ib como matriz que age no plano | 1.10 (a-d), 1.11* |
| 7 | Velocidade do som (3); Equação de onda 1D, 2D ou 3D | mola, densidade, módulo de Young; velocidade de propagação | 1.12 |
| 8 | Modelo discreto (4); Um caso simples: molécula diatômica (2); Molécula diatômica: um método matricial (3); Matrix Redux; Matrix Reloaded; Um exemplo | EDOs acopladas; variáveis u e v que desacoplam; forma matricial; matriz real e auto-adjunta; vetor de estado; nova base formada pelos autovetores; a equação "se diagonaliza"; autovalores; autovetores periódicos de uma cadeia e redução a uma matriz 2×2; três massas: modos normais = autovetores, e toda configuração é combinação linear dos modos | 1.13, 1.14* |
| 9 | O limite contínuo do modelo discreto (2) | diferença entre vizinhos interpretada como derivada; autovetores que tendem a senoides; equação de onda | |

Ao lado dos quadros do bloco 8 há três quadros "Vetores e matrizes". Segundo Bruno Mota, são referência para alunos com pouca familiaridade com o material, e um protótipo deste curso. O que o texto deles traz: v = 2x + 3y, e duas bases do plano; |v⟩ = 2|1⟩ + 3|2⟩, com os componentes escritos como ⟨1|v⟩ = 2 e ⟨2|v⟩ = 3; os projetores P1 = |1⟩⟨1| e P2 = |2⟩⟨2|, com P1 + P2 = I; uma matriz como soma dos termos aij|i⟩⟨j|, e a ação dela sobre |v⟩. O bra entra, portanto, junto com a primeira matriz.

### Unidade 2: a equação de Schrödinger

| # | Quadros | Matemática que o texto usa | Exercícios |
|---|---|---|---|
| 10 | O mundo é quântico (4); Partículas e ondas; DOF | pouca matemática nova: quantizações, graus de liberdade e calor específico | |
| 11 | Ondas planas II e III; A onda plana em 2D e 3D; Os operadores diferenciais para frequência angular e vetor de onda | onda plana complexa, número de onda, frequência angular, vetor de onda; relação de dispersão; obter ω e k (E e p) aplicando derivadas à onda plana | |
| 12 | Schrödinger para a partícula livre; A equação de Schrödinger dependente do tempo (3) | operadores diferenciais de energia e momento; EDP linear; separação de variáveis; EDO temporal; "K é um autovalor do operador H" | 2.1 |
| 13 | A interpretação probabilística (2) | função de onda de valor complexo; norma ao quadrado como densidade de probabilidade; condição de normalização; valor esperado de x, de p, de E e de um observável geral; decomposição em ondas planas; momento angular clássico no eixo z | 2.2*, 2.3*, 2.2 |
| 14 | Interlúdio: o poço quadrado infinito; O mesmo problema, outro contexto | solução geral com coeficientes arbitrários; condições de contorno; normalização; soma de duas ondas planas que se anula | |
| 15 | O poço quadrado finito (2) | exponenciais reais e imaginárias; continuidade da função e da primeira derivada; "4 equações e 4 incógnitas"; funções pares e ímpares; operador de paridade que comuta com o hamiltoniano, base comum de autovetores, autovalores 1 e −1; comportamento no infinito | |
| 16 | Potencial degrau; Transmissão através da barreira (4); Efeito túnel (3) | ondas incidente, refletida e transmitida; coeficientes T e R; condições de contorno; gráficos de T e R contra a largura | sem número |

Opcional no board: A equação dos cabos (separação de variáveis, tempo imaginário, relação de dispersão).

### Unidade 3: vetores, operadores e aplicações

| # | Quadros | Matemática que o texto usa | Exercícios |
|---|---|---|---|
| 17 | Vetores e matrizes I a VI | "vetores e estados; matrizes e operadores"; estado como combinação de \|1⟩ e \|2⟩; componentes e elementos de matriz; produtos ⟨1\|1⟩ = ⟨2\|2⟩ = 1 e ⟨1\|2⟩ = 0; projetores P1 e P2; identidade I = P1 + P2; ação de A sobre um estado; as bases x = (1,0), y = (0,1) e u = (1,1)/√2, v = (1,−1)/√2; o vetor a = 2x + 3y; rotações e reflexões em 2D; matrizes de Pauli | 3.1, 3.2* |
| 18 | \|x⟩, \|p⟩: mudanças de base e transformadas de Fourier (2); Ortonormalidade e a equação de Schrödinger | autoestados de posição e momento; ortonormalização e relação de identidade com integrais; função de onda como projeção de um estado numa base; transformada de Fourier como mudança de base; funções delta e ondas planas | um sem número |
| 19 | Operadores em notação de Dirac | operador expresso numa base ortonormal; elementos de matriz O_nm; núcleos integrais para bases contínuas; operador auto-adjunto diagonal na base dos seus autoestados; o operador p na base \|x⟩, com núcleo que é uma distribuição | |
| 20 | Momento angular; Planetas e átomos; O átomo de hidrogênio (2) | momento angular orbital e de spin; separação em variáveis esféricas; três EDOs reescritas como equações de autovalores; números n, l, m | |
| 21 | O pacote de onda (2) | superposição contínua de ondas planas numa faixa de p; integração explícita; evolução no tempo por integração com aproximação | 3.3 (a-d) |
| 22 | Limite clássico (3) | exponencial de um operador, definida de três maneiras; evolução temporal de valores esperados; o comutador; formalismo de Heisenberg; hamiltoniano e momento como geradores de deslocamentos no tempo e no espaço | um sem número |
| 23 | O potencial delta de Dirac (3) | delta como limite de uma janela; distribuição; estado ligado resolvido na base \|p⟩ e na base \|x⟩ | |
| 24 | Comutadores (2); Rotações e geradores de rotação | a ordem do produto de matrizes importa; matrizes diagonais comutam; álgebra dos comutadores; dois operadores comutam se e somente se têm base comum de autovetores; relações de comutação do momento angular; autovalores de Lz e L² | 3.4, 3.5, 3.6 |
| 25 | O oscilador harmônico quântico (5) | escolha de unidades; par de operadores adjuntos entre si; operadores escada; estado fundamental por uma EDO de primeira ordem; gaussiana; polinômios de Hermite; função de onda no espaço dos momentos; incerteza mínima; estados coerentes | 3.7, 3.8, 3.9*, 3.10*, 3.11* |

Fontes externas que o próprio board usa: simulações PhET (onda numa corda, efeito fotoelétrico, modos normais), o simulador de Falstad para mecânica quântica 1D, uma demonstração Wolfram do oscilador, o vídeo "Me Salva! TRF01 - Introdução à Transformada de Fourier", um vídeo sobre a integral de sen(x)/x pela técnica de Feynman, Eisberg & Resnick (cap. 7 e apêndice N) e notas da Unicamp sobre potencial degrau.

## 3. Pré-requisitos por área

Entre parênteses, o primeiro bloco do MQA em que o item aparece, pela ordem inferida acima.

**Cálculo em uma variável.** Derivada, regra do produto e da cadeia (1). Aproximação de Taylor até segunda ordem (2). Integração elementar e por substituição (2). Integrais de produtos de senos, cossenos e potências, como as dos valores esperados no poço infinito (13). Integrais gaussianas (25).

**Equações diferenciais ordinárias.** Segunda ordem, linear, coeficientes constantes: o oscilador, com soluções trigonométricas e exponenciais (2). Primeira ordem separável (2, 12, 25). Condições iniciais e condições de contorno (2, 5, 14).

**Várias variáveis e EDPs.** Derivadas parciais (2, 3). Regra da cadeia com duas variáveis (5). Equação de onda e separação de variáveis (5, 12). Coordenadas esféricas (20).

**Trigonometria e números complexos.** Identidades de soma e produto (5). Exponencial complexa, fórmula de Euler, módulo, fase e conjugado (2, 6). Funções hiperbólicas (6, 15).

**Álgebra linear em dimensão finita.** Vetores, combinações lineares, componentes (1, 5, 8). Matrizes como transformações do plano e produto de matrizes (6, 8). Autovalores, autovetores, mudança para a base de autovetores, matriz simétrica (8). Sistemas lineares para os coeficientes de casamento (15, 16). Produto interno, ortonormalidade, projetores, decomposição da identidade, mudança de base, rotações, matrizes de Pauli (17). Operadores auto-adjuntos e sua forma diagonal (19). Exponencial de operador (22). Comutadores e base comum de autovetores (15, 24).

**Álgebra linear em dimensão infinita.** Operadores diferenciais agindo em funções e suas autofunções (11, 12). Coeficientes de Fourier como componentes (5, 14). Produto interno de funções, normalização (13). Bases contínuas, delta de Dirac, transformada de Fourier como mudança de base (18, 21, 23).

**Probabilidade.** Densidade, normalização, valor esperado (13). Incerteza de posição e de momento (25).

**Física de apoio.** Mecânica newtoniana, energia, oscilador, espaço de fase, Hamiltoniana (1, 2). Ondas propagantes e estacionárias (3 a 5, 7).

## 4. Duas consequências para o plano

1. Pela ordem inferida, o MQA cobra cálculo, EDOs e a exponencial complexa desde a unidade 1, antes de qualquer álgebra linear com esse nome.
2. Autovetores e mudança de base aparecem já no bloco 8 (molécula diatômica e modos normais), muito antes dos quadros "Vetores e matrizes" da unidade 3. A álgebra linear deste curso serve ao MQA em dois momentos distintos: 2×2 e 3×3 reais com autovetores (unidade 1) e espaços com produto interno, complexos, com notação de Dirac (unidade 3).
