# Notas da playlist "Essence of linear algebra" (3Blue1Brown)

Registro de fonte do curso. Escrito em 2026-12-01 pelo Claude, a pedido de Bruno Mota. Serve para montar as listas e para saber o que cada vídeo cobre sem depender de lembrança. Não substitui os vídeos: são anotações de conteúdo, na ordem em que os assuntos aparecem.

## 1. Proveniência e limites

Playlist: https://www.youtube.com/playlist?list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab, canal 3Blue1Brown (Grant Sanderson). Em 2026-12-01 a página listava 16 vídeos, com última atualização em 18/02/2025, somando 3 h 00 min 53 s pelas durações exibidas.

Como foi lida: a transcrição integral de cada um dos 16 vídeos, pelo painel de transcrição do YouTube, em 2026-12-01. Quatorze em inglês (a do V8 é a transcrição automática do YouTube, sem pontuação). No V9 e no V10 o painel só ofereceu a faixa de legenda em árabe (tradução manual), e foi essa que li.

O que não foi visto: as animações. Li as transcrições e não tive acesso à imagem dos vídeos. Tudo o que aparece na tela sem ser dito ficou fora da verificação: matrizes mostradas e não lidas em voz alta, o enunciado do desafio final do V14, os oito axiomas do V16. Onde uma matriz ou um enunciado vem da minha lembrança da série, e não da transcrição, está marcado [não verificado].

A aritmética de todos os exemplos numéricos citados abaixo foi refeita em sympy; o script está em `fontes/check_3b1b.py`.

## 2. Os vídeos

| V | Título | Duração | ID no YouTube | Legenda pt | Áudio pt |
|---|---|---|---|---|---|
| 1 | Vectors | 9:52 | fNk_zzaMoSs | sim | sim |
| 2 | Linear combinations, span, and basis vectors | 9:59 | k7RM-ot2NWY | sim | sim |
| 3 | Linear transformations and matrices | 10:59 | kYB8IZa5AuE | sim | sim |
| 4 | Matrix multiplication as composition | 10:04 | XkY2DOUCWMU | sim | sim |
| 5 | Three-dimensional linear transformations | 4:46 | rHLEWRxRGiM | sim | sim |
| 6 | The determinant | 10:03 | Ip3X9LOh2dk | sim | sim |
| 7 | Inverse matrices, column space and null space | 12:09 | uQhTuRlWMxw | sim | sim |
| 8 | Nonsquare matrices as transformations between dimensions | 4:27 | v8VSDg_WQlA | sim | sim |
| 9 | Dot products and duality | 14:12 | LyGKycYT2v0 | sim | não |
| 10 | Cross products | 8:54 | eu6i7WJeinw | sim | sim |
| 11 | Cross products in the light of linear transformations | 13:10 | BaM7OCEm3G0 | sim | sim |
| 12 | Cramer's rule, explained geometrically | 12:12 | jBsC34PxzoM | sim | não |
| 13 | Change of basis | 12:51 | P2LTAUO1TdA | sim | não |
| 14 | Eigenvectors and eigenvalues | 17:16 | PFDu9oVAE-g | sim | não |
| 15 | A quick trick for computing eigenvalues | 13:13 | e50Bj7jn9IQ | sim | não |
| 16 | Abstract vector spaces | 16:46 | TgKwz5Ikpc8 | sim | não |

Endereço de cada vídeo: `https://www.youtube.com/watch?v=<ID>`.

"Legenda pt" e "Áudio pt" registram apenas que a faixa existia na lista do player em 2026-12-01. Não li as legendas em português nem ouvi a dublagem, portanto não sei que termos elas usam nem a qualidade. No V9 a legenda é "pt" (sem variante brasileira).

**Numeração falada diferente da numeração dos títulos.** Os títulos atuais vão de "Chapter 1" a "Chapter 16". Em três vídeos a fala usa a numeração antiga da série: o V10 e o V11 chamam o vídeo do determinante de capítulo 5 (hoje é o 6), o V11 chama o de dualidade de capítulo 7 (hoje é o 9), e o V14 remete a "capítulos 5 e 6" para determinante e sistemas lineares (hoje 6 e 7). As remissões aos capítulos 2, 3 e 4 coincidem nas duas numerações.

### V1. Vectors

Três leituras de "vetor": seta no espaço (física), lista ordenada de números (computação), qualquer coisa que se possa somar e multiplicar por número (matemática). Convenção da série: seta com a cauda na origem de um sistema de coordenadas, traduzida o tempo todo para lista de números e de volta. Coordenadas como instruções de deslocamento; notação em coluna com colchetes; extensão a 3D. Soma de vetores (ponta com cauda, justificada como composição de deslocamentos; componente a componente). Multiplicação por número (esticar, encolher, inverter; componente a componente); a palavra "escalar".

Exemplos numéricos: (1, 2) + (3, −1) = (4, 1); fatores 2, 1/3 e −1,8.

Adia: a visão abstrata, retomada no V16.

### V2. Linear combinations, span, and basis vectors

Coordenadas como escalares que multiplicam î e ĵ. "Base" como o par de vetores que as coordenadas escalam; outra escolha de vetores de base dá outro sistema de coordenadas igualmente válido. Combinação linear. Span: o conjunto de todas as combinações lineares. Para dois vetores do plano, o span é o plano todo, uma reta (se alinhados) ou só a origem (se ambos nulos). Vetor isolado pensado como seta; coleção de vetores pensada como pontos. Em 3D, o span de dois vetores não alinhados é um plano pela origem; um terceiro vetor ou está nesse plano (nada muda) ou dá acesso ao espaço todo. Dependência linear: algum vetor é redundante, isto é, pode ser retirado sem reduzir o span, isto é, é combinação linear dos outros. Independência linear.

Exemplo numérico: (3, −2) = 3î + (−2)ĵ.

Deixa para o espectador: por que a definição técnica (base = conjunto linearmente independente que gera o espaço) concorda com a ideia de base dada no começo do vídeo.

Não dá: o critério algébrico de independência (a combinação nula só com todos os coeficientes nulos) nem a definição de dimensão.

### V3. Linear transformations and matrices

Transformação = função que leva vetores em vetores, vista como movimento de todos os pontos do plano. Linear, na versão visual: retas continuam retas e a origem fica no lugar; equivalentemente, as linhas da grade continuam paralelas e igualmente espaçadas. Consequência: basta saber onde î e ĵ vão parar, porque todo vetor termina na mesma combinação linear dos destinos. Matriz 2×2 = os destinos de î e ĵ escritos nas colunas. Produto matriz-vetor = combinação linear das colunas, com a fórmula geral para entradas a, b, c, d. Colunas linearmente dependentes: o plano inteiro é esmagado numa reta.

Exemplos numéricos: î → (1, −2) e ĵ → (3, 0), logo (−1, 2) → (5, 2) e (x, y) → (x + 3y, −2x); rotação de 90° anti-horária, colunas (0, 1) e (−1, 0); cisalhamento, colunas (1, 0) e (1, 1); matriz de colunas (1, 2) e (3, 1), para imaginar o efeito.

Não dá: a definição formal de linearidade (aditividade e escala), que só aparece no V16.

### V4. Matrix multiplication as composition

Aplicar uma transformação e depois outra é uma transformação linear, com matriz própria. O produto de matrizes é definido como a matriz da composição. Lê-se da direita para a esquerda. Regra de cálculo: cada coluna do produto é a matriz da esquerda aplicada à coluna correspondente da matriz da direita. A ordem importa, e isso se vê geometricamente. A associatividade é imediata quando se pensa em composição.

Exemplos numéricos: rotação de 90° e depois cisalhamento, colunas (1, 1) e (−1, 0); cisalhamento e depois rotação, colunas (0, 1) e (−1, 1); M1 de colunas (1, 1) e (−2, 0), M2 de colunas (0, 1) e (2, 0), produto M2·M1 de colunas (2, 1) e (0, −2).

Deixa para o espectador: escolher pares de transformações, prever a composição pela geometria e conferir pelo produto numérico.

### V5. Three-dimensional linear transformations

Nota de rodapé da série. Tudo se repete em 3D com î, ĵ, k̂ e matrizes 3×3 (nove números); a composição continua sendo lida da direita para a esquerda.

Exemplo numérico: rotação de 90° em torno do eixo y, com î → (0, 0, −1), ĵ → (0, 1, 0), k̂ → (1, 0, 0).

Deixa para o espectador: deduzir como é o produto de duas matrizes 3×3 a partir da ideia de composição.

### V6. The determinant

Determinante = fator pelo qual a transformação multiplica áreas (2D) ou volumes (3D), o mesmo para qualquer região. Determinante zero: o espaço é esmagado para uma dimensão menor, o que equivale a colunas linearmente dependentes. Sinal negativo = orientação invertida (em 3D, pela regra da mão direita). Fórmula ad − bc, com justificativa parcial. A fórmula 3×3 é mencionada e não desenvolvida; o vídeo diz que a conta não faz parte da essência do assunto.

Exemplos numéricos: colunas (3, 0) e (0, 2), determinante 6; cisalhamento de colunas (1, 0) e (1, 1), determinante 1; colunas (1, 1) e (2, −1), determinante −3.

Deixa para o espectador: explicar em uma frase por que det(M1·M2) = det(M1)·det(M2).

### V7. Inverse matrices, column space and null space

Sistema linear escrito como A x = v: procurar o vetor x que a transformação A leva em v. Determinante diferente de zero: solução única, x = A⁻¹ v, com A⁻¹ A igual à identidade. Determinante zero: não existe inversa, e só há solução se v estiver no conjunto (menor) das saídas. Posto = dimensão do conjunto das saídas. Espaço-coluna = span das colunas = conjunto das saídas. Posto máximo. Núcleo (null space, kernel) = conjunto dos vetores levados na origem; dá todas as soluções de A x = 0.

Exemplos: a inversa da rotação de 90° anti-horária é a rotação horária; a inversa do cisalhamento para a direita é o cisalhamento para a esquerda.

Diz explicitamente que não cobre: os métodos de cálculo (eliminação de Gauss, forma escalonada) e os sistemas em que o número de equações difere do número de incógnitas.

### V8. Nonsquare matrices as transformations between dimensions

Nota de rodapé. Matriz com m linhas e n colunas = transformação de um espaço de dimensão n (uma coluna por vetor de base da entrada) para um de dimensão m (uma linha por coordenada do destino). 3×2 leva o plano num plano dentro do espaço 3D, e continua tendo posto máximo; 2×3 leva o espaço 3D no plano; 1×2 leva vetores do plano em números, com a linearidade vista como "pontos igualmente espaçados numa reta continuam igualmente espaçados".

Exemplo numérico: uma 3×2 que leva ĵ em (0, 1, 1). O destino de î sai na transcrição automática como "2 1 −2"; a minha lembrança é (2, −1, −2) [não verificado].

### V9. Dot products and duality

Produto escalar pela conta (multiplicar coordenada a coordenada e somar) e pela geometria (projetar um vetor sobre o outro e multiplicar comprimentos; sinal pelo sentido relativo; zero para perpendiculares). Por que a ordem não importa: simetria quando os comprimentos são iguais, e o efeito de escalar um dos vetores é o mesmo nas duas leituras. Transformações lineares do plano na reta numérica: matrizes 1×2. Uma matriz 1×2 é um vetor "deitado", e aplicá-la é o mesmo que fazer o produto escalar com esse vetor. Argumento central: a projeção sobre uma reta numérica inclinada, definida por um vetor unitário û, é linear, e sua matriz 1×2 tem como entradas as coordenadas de û (por simetria entre projetar î sobre û e projetar û sobre o eixo x); para um vetor não unitário, projeta-se e multiplica-se pelo comprimento. Dualidade: toda transformação linear de um espaço na reta numérica corresponde a um único vetor desse espaço, e vice-versa.

Exemplos numéricos: (1, 2)·(3, 4) = 11; (6, 2, 8, 3)·(1, 8, 5, 3) = 71; transformação com î → 1 e ĵ → −2 leva (4, 3) em −2; û escalado por 3.

Não dá: norma e ângulo por fórmula, bases ortonormais, nada com números complexos.

### V10. Cross products

Em 2D, "produto vetorial" como área com sinal do paralelogramo formado por v e w (positiva quando v está à direita de w, convenção fixada por î × ĵ positivo), calculada pelo determinante da matriz de colunas v e w. Propriedades vistas na figura: maior quando os vetores estão perto de perpendiculares; escalar um vetor escala o produto. O produto vetorial de verdade: em 3D, um vetor de comprimento igual à área do paralelogramo, perpendicular a ele, com sentido pela regra da mão direita. Cálculo pelo determinante 3×3 com î, ĵ, k̂ na primeira coluna, apresentado como truque de notação cuja razão fica para o V11.

Exemplos numéricos: v = (−3, 1) e w = (2, 1), determinante −5; v de comprimento 2 na direção z e w de comprimento 2 na direção y, produto vetorial −4 î. Também aparecem áreas dadas sem conta (7, logo −7 pelo sinal; 2,5).

### V11. Cross products in the light of linear transformations

Explica por que a conta do V10 dá o vetor com as propriedades geométricas anunciadas. Com v e w fixos, define a função que leva (x, y, z) no determinante da matriz de colunas (x, y, z), v, w: é o volume com sinal do paralelepípedo. A função é linear, logo, pela dualidade do V9, é o produto escalar com um certo vetor p. Pela conta, as coordenadas de p são os coeficientes de x, y, z no determinante, que é o que o truque dos î, ĵ, k̂ produz. Pela geometria, volume = área da base × componente perpendicular à base, logo p é perpendicular a v e w e tem comprimento igual à área. As duas descrições são do mesmo vetor.

Deixa para o espectador: mostrar que essa função é linear, a partir das propriedades do determinante.

O próprio autor, no fim do V10, classifica este vídeo como fora do núcleo essencial.

### V12. Cramer's rule, explained geometrically

Sistema A x = v com determinante não nulo. Ideia que não funciona e aponta o caminho: produtos escalares com os vetores de base dão as coordenadas, mas uma transformação qualquer não preserva produtos escalares. As que preservam são as transformações ortonormais (vetores de base continuam perpendiculares e unitários; rotações), e para elas a solução sai por produtos escalares da saída com as colunas. Para o caso geral: cada coordenada do vetor incógnita é a área com sinal de um paralelogramo formado por ele e pelo outro vetor de base (em 3D, um volume); toda área é multiplicada por det A; logo cada coordenada é o determinante da matriz A com a coluna correspondente trocada pelo vetor v, dividido por det A.

Conferência numérica feita no vídeo: numerador 4 + 2 = 6 e determinante 2, logo x = 3; y = 4/2 = 2. A matriz que produz esses números é, pela minha lembrança, a de colunas (2, 0) e (−1, 1), com saída (4, 2) [não verificado]. O sistema mostrado na abertura tem saída (−4, −2).

Deixa para o espectador: generalizar para 3×3.

Avisa que a regra de Cramer não é o método eficiente (a eliminação de Gauss é mais rápida).

### V13. Change of basis

Coordenadas pressupõem uma base. Outra pessoa ("Jennifer") usa os vetores b1 e b2 como base; o mesmo vetor tem coordenadas diferentes para cada um. A matriz cujas colunas são os vetores de base dela, escritos nas nossas coordenadas, traduz coordenadas dela para as nossas; a inversa traduz as nossas para as dela. Para uma transformação: se M é a matriz na nossa base e A a matriz de mudança de base, a mesma transformação na base dela é A⁻¹ M A.

Exemplos numéricos: b1 = (2, 1) e b2 = (−1, 1) nas nossas coordenadas; o nosso (3, 2) é o (5/3, 1/3) dela; o (−1, 2) dela é o nosso (−4, 1); a inversa da matriz de mudança de base tem colunas (1/3, −1/3) e (1/3, 2/3); a rotação de 90° anti-horária, na base dela, tem colunas (1/3, 5/3) e (−2/3, −1/3).

### V14. Eigenvectors and eigenvalues

Autovetor: vetor que a transformação mantém na própria reta (no próprio span), apenas esticando ou encolhendo; autovalor: o fator. Exemplo motivador em 3D: o autovetor de uma rotação é o eixo, com autovalor 1. Equação A v = λ v, reescrita como (A − λ I) v = 0; existe solução não nula só quando det(A − λ I) = 0. Casos: rotação de 90° (raízes i e −i, nenhum autovetor real); cisalhamento (um único autovalor, autovetores só no eixo x); multiplicação por 2 (todo vetor é autovetor). Matriz diagonal: os vetores de base são autovetores e os autovalores estão na diagonal; potências são imediatas. Autobase: se os autovetores geram o espaço, mudar para a base de autovetores (V13) torna a matriz diagonal; o cisalhamento não tem autovetores suficientes.

Exemplos numéricos: matriz de colunas (3, 0) e (1, 2), autovalores 3 (eixo x) e 2 (reta de (−1, 1)), polinômio (3 − λ)(2 − λ); matriz de colunas (2, 1) e (2, 3), em que λ = 1 anula o determinante; rotação, λ² + 1; cisalhamento, (1 − λ)²; exemplo diagonal com î escalado por −1 e ĵ por 2.

Deixa para o espectador: um desafio mostrado na tela e não lido em voz alta. Pela minha lembrança: tomar a matriz de linhas (0, 1) e (1, 1), calcular as primeiras potências, explicar o padrão, e usar os autovetores (2, 1 + √5) e (2, 1 − √5) para obter uma fórmula para a potência n mudando para a autobase [não verificado].

Não dá: autovalores complexos além da menção, matrizes simétricas ou hermitianas, ortogonalidade de autovetores.

### V15. A quick trick for computing eigenvalues

Para matrizes 2×2. Três fatos: o traço é a soma dos autovalores (a média da diagonal é a média m dos autovalores); o determinante é o produto p dos autovalores; dois números de média m e produto p são m ± √(m² − p). O vídeo aplica às três matrizes de Pauli (média 0, produto −1, autovalores ±1) e à combinação a σx + b σy + c σz com a² + b² + c² = 1 (mesmos autovalores), com um comentário curto sobre o spin na mecânica quântica. Relação com a fórmula de Bhaskara para polinômio mônico.

Exemplos numéricos: diagonal 8 e 6 com determinante 48 − 8 = 40, autovalores 4 e 10; matriz de diagonal 3 e 1 com determinante 3·1 − 1·4 = −1, autovalores 2 ± √5; diagonal 2 e 8 com determinante 2·8 − 7·1 = 9, autovalores 9 e 1.

Deixa para o espectador: provar os fatos sobre traço e determinante expandindo o polinômio característico de uma matriz 2×2 geral; conferir que o produto dos autovalores da combinação das matrizes de Pauli é −1.

### V16. Abstract vector spaces

Determinante e autovetores não dependem do sistema de coordenadas; então o que é um vetor? Funções como vetores: soma e multiplicação por número definidas ponto a ponto. Transformações lineares de funções ("operadores"); a derivada como exemplo. Definição formal de linearidade: aditividade e escala; a imagem das linhas de grade dos vídeos anteriores é o caso particular do plano. A derivada escrita como matriz no espaço dos polinômios, na base 1, x, x², x³, ...: matriz infinita com 1, 2, 3, ... na diagonal deslocada. Análogos no mundo das funções: produto interno, autofunção. Espaço vetorial definido pelos axiomas (oito, mostrados na tela), com a explicação de para que servem os axiomas.

Exemplos numéricos: x² + 3x + 5 tem coordenadas (5, 3, 1, 0, ...); 4x⁷ − 5x² tem coordenadas (0, 0, −5, 0, 0, 0, 0, 4, 0, ...); a derivada de x³ + 5x² + 4x + 5 pela matriz dá 3x² + 10x + 4.

Não dá: os axiomas em voz alta, espaços de dimensão infinita com produto interno, convergência.

## 3. Vocabulário

Termos como aparecem nos vídeos (inglês) e a forma usual nos livros brasileiros. A coluna da direita é a que as listas usam; não conferi se as legendas em português usam as mesmas palavras, então o nome que você ouvir pode ser outro.

| No vídeo | Nas listas |
|---|---|
| vector, scalar | vetor, escalar |
| linear combination | combinação linear |
| span | espaço gerado (span) |
| basis | base |
| linearly dependent / independent | linearmente dependente / independente (LD / LI) |
| linear transformation | transformação linear |
| composition | composição |
| shear | cisalhamento |
| determinant | determinante |
| inverse matrix, identity | matriz inversa, identidade |
| column space | espaço-coluna (imagem) |
| rank, full rank | posto, posto máximo |
| null space, kernel | núcleo (espaço nulo) |
| dot product | produto escalar |
| cross product | produto vetorial |
| duality, dual vector | dualidade, vetor dual |
| orthonormal | ortonormal |
| change of basis | mudança de base |
| eigenvector, eigenvalue, eigenbasis | autovetor, autovalor, base de autovetores |
| trace | traço |
| characteristic polynomial | polinômio característico |
| vector space, axioms | espaço vetorial, axiomas |
| operator, eigenfunction, inner product | operador, autofunção, produto interno |

## 4. O que a playlist não entrega e o MQA cobra

Comparação com `fontes/mqa_mapa.md`. A playlist trabalha com vetores reais em 2D e 3D e, por decisão declarada do autor, deixa as contas para outro lugar. Ficam fora:

1. Números complexos e espaços vetoriais complexos. Aparecem só de passagem (raízes ±i no V14, a matriz σy no V15).
2. Produto interno além do produto escalar real: norma, ortogonalidade como ferramenta, bases ortonormais, o conjugado no caso complexo.
3. Transposta e adjunta; matrizes simétricas, hermitianas (auto-adjuntas) e unitárias; o teorema espectral. O V12 só menciona as transformações ortonormais.
4. Projetores e a decomposição da identidade, que o MQA usa desde o primeiro quadro de vetores (P1, P2, I = P1 + P2).
5. Notação de Dirac. O V9 (vetor ↔ transformação linear para os números) é a ponte natural para o bra.
6. Comutadores e diagonalização simultânea.
7. Funções de matrizes, em particular a exponencial.
8. Cálculo à mão: eliminação de Gauss, inversas e determinantes 3×3, autovetores passo a passo.
9. Dimensão infinita: séries e transformadas de Fourier como mudança de base, delta de Dirac, bases contínuas. O V16 abre a porta (funções como vetores, derivada como operador, autofunções) e para aí.
