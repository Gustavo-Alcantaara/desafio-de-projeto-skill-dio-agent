import ast
import hashlib
import hmac
import math
import operator
import os


_PBKDF2_ITERATIONS = 600_000
_MAX_EXPRESSION_LENGTH = 256
_MAX_AST_NODES = 64
_MAX_INTEGER_BITS = 4096


def obter_api_key():
    """Lê a chave da configuração do ambiente, sem mantê-la no código-fonte."""
    api_key = os.environ.get("API_KEY")
    if not api_key:
        raise RuntimeError("Configure a variável de ambiente API_KEY.")
    return api_key


def calcular(expressao):
    """Avalia operações aritméticas básicas sem executar código Python arbitrário."""
    if not isinstance(expressao, str) or len(expressao) > _MAX_EXPRESSION_LENGTH:
        raise ValueError("Expressão inválida ou muito longa.")

    try:
        arvore = ast.parse(expressao, mode="eval")
    except SyntaxError as erro:
        raise ValueError("Expressão aritmética inválida.") from erro

    if sum(1 for _ in ast.walk(arvore)) > _MAX_AST_NODES:
        raise ValueError("Expressão muito complexa.")

    operadores_binarios = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.FloorDiv: operator.floordiv,
        ast.Mod: operator.mod,
        ast.Pow: operator.pow,
    }
    operadores_unarios = {ast.UAdd: operator.pos, ast.USub: operator.neg}

    def avaliar(no):
        if isinstance(no, ast.Expression):
            resultado = avaliar(no.body)
        elif isinstance(no, ast.Constant) and type(no.value) in (int, float):
            resultado = no.value
        elif isinstance(no, ast.BinOp) and type(no.op) in operadores_binarios:
            esquerda = avaliar(no.left)
            direita = avaliar(no.right)
            if isinstance(no.op, ast.Pow) and abs(direita) > 100:
                raise ValueError("Expoente fora do limite permitido.")
            resultado = operadores_binarios[type(no.op)](esquerda, direita)
        elif isinstance(no, ast.UnaryOp) and type(no.op) in operadores_unarios:
            resultado = operadores_unarios[type(no.op)](avaliar(no.operand))
        else:
            raise ValueError("A expressão contém uma operação não permitida.")

        if type(resultado) is int and resultado.bit_length() > _MAX_INTEGER_BITS:
            raise ValueError("Resultado inteiro excede o limite permitido.")
        if type(resultado) is float and not math.isfinite(resultado):
            raise ValueError("Resultado numérico não finito.")
        if type(resultado) not in (int, float):
            raise ValueError("A expressão não produziu um número válido.")
        return resultado

    return avaliar(arvore)


def gerar_hash_senha(senha):
    """Gera um hash de senha com salt aleatório e PBKDF2-HMAC-SHA256."""
    if not isinstance(senha, str):
        raise TypeError("A senha deve ser uma string.")

    salt = os.urandom(16)
    digest = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), salt, _PBKDF2_ITERATIONS
    )
    return f"pbkdf2_sha256${_PBKDF2_ITERATIONS}${salt.hex()}${digest.hex()}"


def verificar_senha(senha, senha_hash):
    """Compara a senha com o hash armazenado sem comparação de tempo variável."""
    if not isinstance(senha, str) or not isinstance(senha_hash, str):
        return False

    try:
        algoritmo, iteracoes_texto, salt_hex, digest_hex = senha_hash.split("$")
        iteracoes = int(iteracoes_texto)
        salt = bytes.fromhex(salt_hex)
        digest_armazenado = bytes.fromhex(digest_hex)
        if (
            algoritmo != "pbkdf2_sha256"
            or not 100_000 <= iteracoes <= 1_000_000
            or len(salt) != 16
            or len(digest_armazenado) != 32
        ):
            return False
    except (ValueError, TypeError):
        return False

    digest_calculado = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), salt, iteracoes
    )
    return hmac.compare_digest(digest_calculado, digest_armazenado)


def buscar_usuario(nome):
    """Retorna SQL parametrizado no formato esperado por sqlite3.execute()."""
    query = "SELECT * FROM usuarios WHERE nome = ?"
    parametros = (nome,)
    return query, parametros
