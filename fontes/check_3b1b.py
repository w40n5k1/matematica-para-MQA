"""Conferencia dos exemplos numericos citados em fontes/3b1b_algebra_linear.md.

Escrito pelo Claude em 2026-12-01. Requer sympy. Rodar: python check_3b1b.py
Cada linha impressa deve terminar em True. O script confere a aritmetica dos
exemplos como aparecem nas transcricoes; nao confere o que so aparece na tela.
"""
import sympy as sp

M = sp.Matrix


def col(*cols):
    """Matriz cujas colunas sao os vetores dados (convencao dos videos)."""
    return M.hstack(*[M(list(c)) for c in cols])


def check(rotulo, condicao):
    print(f"{rotulo}: {bool(condicao)}")


# Duracoes exibidas na pagina da playlist (2026-12-01)
duracoes = ["9:52", "9:59", "10:59", "10:04", "4:46", "10:03", "12:09", "4:27",
            "14:12", "8:54", "13:10", "12:12", "12:51", "17:16", "13:13", "16:46"]
segundos = [int(d.split(":")[0]) * 60 + int(d.split(":")[1]) for d in duracoes]
check("total 3h00min53s", sum(segundos) == 3 * 3600 + 53)

rot = col((0, 1), (-1, 0))   # rotacao de 90 graus anti-horaria
cis = col((1, 0), (1, 1))    # cisalhamento

# V1
check("V1 soma", M([1, 2]) + M([3, -1]) == M([4, 1]))
# V3
A = col((1, -2), (3, 0))
check("V3 (-1,2) -> (5,2)", A * M([-1, 2]) == M([5, 2]))
# V4
check("V4 rotacao depois cisalhamento", cis * rot == col((1, 1), (-1, 0)))
check("V4 cisalhamento depois rotacao", rot * cis == col((0, 1), (-1, 1)))
M1, M2 = col((1, 1), (-2, 0)), col((0, 1), (2, 0))
check("V4 M2*M1", M2 * M1 == col((2, 1), (0, -2)))
# V6
check("V6 det 6", col((3, 0), (0, 2)).det() == 6)
check("V6 det cisalhamento 1", cis.det() == 1)
check("V6 det -3", col((1, 1), (2, -1)).det() == -3)
# V9
check("V9 (1,2).(3,4) = 11", M([1, 2]).dot(M([3, 4])) == 11)
check("V9 produto em 4D = 71", M([6, 2, 8, 3]).dot(M([1, 8, 5, 3])) == 71)
check("V9 matriz 1x2", (M([[1, -2]]) * M([4, 3]))[0] == -2)
# V10
check("V10 det -5", col((-3, 1), (2, 1)).det() == -5)
check("V10 produto vetorial -4 i", M([0, 0, 2]).cross(M([0, 2, 0])) == M([-4, 0, 0]))
# V12 (matriz reconstruida de memoria, nao verificada na tela)
A = col((2, 0), (-1, 1))
v = A * M([3, 2])
check("V12 numeros da conferencia", (A.det(), col(tuple(v), (-1, 1)).det(), col((2, 0), tuple(v)).det()) == (2, 6, 4))
# V13
J = col((2, 1), (-1, 1))
check("V13 inversa", J.inv() == col((sp.Rational(1, 3), -sp.Rational(1, 3)), (sp.Rational(1, 3), sp.Rational(2, 3))))
check("V13 (3,2) -> (5/3,1/3)", J.inv() * M([3, 2]) == M([sp.Rational(5, 3), sp.Rational(1, 3)]))
check("V13 (-1,2) dela -> (-4,1)", J * M([-1, 2]) == M([-4, 1]))
check("V13 rotacao na base dela", J.inv() * rot * J == col((sp.Rational(1, 3), sp.Rational(5, 3)), (-sp.Rational(2, 3), -sp.Rational(1, 3))))
# V14
A = col((3, 0), (1, 2))
check("V14 autovalores 2 e 3", A.eigenvals() == {2: 1, 3: 1})
check("V14 autovetor (-1,1) com autovalor 2", A * M([-1, 1]) == 2 * M([-1, 1]))
check("V14 lambda=1 anula det", (col((2, 1), (2, 3)) - sp.eye(2)).det() == 0)
lam = sp.symbols("lambda")
check("V14 rotacao: lambda^2+1", sp.expand((rot - lam * sp.eye(2)).det()) == lam**2 + 1)
check("V14 cisalhamento: (1-lambda)^2", sp.expand((cis - lam * sp.eye(2)).det() - (1 - lam)**2) == 0)
F = M([[0, 1], [1, 1]])
check("V14 desafio (de memoria): autovetores (2, 1+-sqrt5)",
      all(sp.simplify((F * w)[0] * w[1] - (F * w)[1] * w[0]) == 0 for w in (M([2, 1 + sp.sqrt(5)]), M([2, 1 - sp.sqrt(5)]))))
# V15
check("V15 media 7, produto 40 -> 4 e 10", sp.solve(lam**2 - 14 * lam + 40) == [4, 10])
check("V15 2 +- sqrt5", M([[3, 1], [4, 1]]).eigenvals() == {2 - sp.sqrt(5): 1, 2 + sp.sqrt(5): 1})
check("V15 9 e 1", M([[2, 7], [1, 8]]).eigenvals() == {9: 1, 1: 1})
a, b, c = sp.symbols("a b c", real=True)
sx, sy, sz = M([[0, 1], [1, 0]]), M([[0, -sp.I], [sp.I, 0]]), M([[1, 0], [0, -1]])
S = a * sx + b * sy + c * sz
check("V15 Pauli: traco 0 e det -(a^2+b^2+c^2)", S.trace() == 0 and sp.simplify(S.det() + a**2 + b**2 + c**2) == 0)
# V16
x = sp.symbols("x")
check("V16 derivada", sp.diff(x**3 + 5 * x**2 + 4 * x + 5, x) == 3 * x**2 + 10 * x + 4)
