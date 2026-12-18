#!/usr/bin/env python3
"""
VERSÃO CORRIGIDA DE LABORATÓRIO — PRÁTICAS DEFENSIVAS DE APPSEC.

Corrige a falha de SQL Injection de `app_vulneravel.py` usando:
1. Consultas parametrizadas (`?`) para separar código SQL de dados do usuário;
2. Armazenamento de senha com hash (`hashlib.pbkdf2_hmac`) e salt exclusivo;
3. Comparação em tempo constante (`hmac.compare_digest`);
4. Ausência de exposição da consulta SQL em mensagens de saída.
"""

import hashlib
import hmac
import secrets
import sqlite3

ITERACOES_PBKDF2 = 120_000


def gerar_hash_senha(senha: str, salt: bytes | None = None) -> tuple[bytes, bytes]:
    if salt is None:
        salt = secrets.token_bytes(16)
    digest = hashlib.pbkdf2_hmac("sha256", senha.encode("utf-8"), salt, ITERACOES_PBKDF2)
    return salt, digest


def criar_banco_memoria() -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:")
    cur = conn.cursor()
    cur.execute(
        """
        CREATE TABLE usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            salt BLOB NOT NULL,
            password_hash BLOB NOT NULL,
            perfil TEXT NOT NULL
        )
        """
    )
    for usuario, senha, perfil in [
        ("admin", "senha_forte_lab_123", "administrador"),
        ("estudante", "estudo_lab_456", "usuario"),
    ]:
        salt, digest = gerar_hash_senha(senha)
        cur.execute(
            "INSERT INTO usuarios (username, salt, password_hash, perfil) VALUES (?, ?, ?, ?)",
            (usuario, salt, digest, perfil),
        )
    conn.commit()
    return conn


def autenticar_seguro(conn: sqlite3.Connection, username: str, password: str):
    """SEGURO: utiliza consulta parametrizada e comparação segura de hash."""
    if not username or not password:
        return None

    cur = conn.cursor()
    cur.execute(
        "SELECT id, username, salt, password_hash, perfil FROM usuarios WHERE username = ?",
        (username,),
    )
    row = cur.fetchone()
    if row is None:
        return None

    user_id, found_user, salt, expected_hash, perfil = row
    _, candidate_hash = gerar_hash_senha(password, salt=salt)
    if hmac.compare_digest(candidate_hash, expected_hash):
        return (user_id, found_user, perfil)
    return None


def main() -> None:
    conn = criar_banco_memoria()
    print("=== Laboratório SQL Injection (VERSÃO CORRIGIDA) ===")

    print("\n1) Login legítimo:")
    print("Resultado:", autenticar_seguro(conn, "estudante", "estudo_lab_456"))

    print("\n2) Entrada maliciosa simulada em laboratório:")
    entrada_teste = "admin' --"
    print("Resultado:", autenticar_seguro(conn, entrada_teste, "qualquer_coisa"))

    conn.close()


if __name__ == "__main__":
    main()
