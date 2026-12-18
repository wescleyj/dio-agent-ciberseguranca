#!/usr/bin/env python3
"""
EXEMPLO INSEGURO DE LABORATÓRIO — NÃO USAR EM PRODUÇÃO.

Demonstração educacional mínima de SQL Injection causada por concatenação
direta de entrada do usuário em uma consulta SQL (sqlite3 em memória).
Objetivo: apoiar a análise defensiva e comparação com `app_corrigido.py`.
"""

import sqlite3


def criar_banco_memoria() -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:")
    cur = conn.cursor()
    cur.execute(
        """
        CREATE TABLE usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            perfil TEXT NOT NULL
        )
        """
    )
    # Apenas dados fictícios em memória para fins didáticos.
    cur.execute(
        "INSERT INTO usuarios (username, password, perfil) VALUES (?, ?, ?)",
        ("admin", "senha_forte_lab_123", "administrador"),
    )
    cur.execute(
        "INSERT INTO usuarios (username, password, perfil) VALUES (?, ?, ?)",
        ("estudante", "estudo_lab_456", "usuario"),
    )
    conn.commit()
    return conn


def autenticar_inseguro(conn: sqlite3.Connection, username: str, password: str):
    """VULNERÁVEL: mistura estrutura SQL com entrada do usuário via f-string."""
    query = (
        f"SELECT id, username, perfil FROM usuarios "
        f"WHERE username = '{username}' AND password = '{password}'"
    )
    print(f"[DEBUG QUERY] {query}")
    cur = conn.cursor()
    cur.execute(query)
    return cur.fetchone()


def main() -> None:
    conn = criar_banco_memoria()
    print("=== Laboratório SQL Injection (VERSÃO INSEGURA) ===")

    print("\n1) Login legítimo:")
    print("Resultado:", autenticar_inseguro(conn, "estudante", "estudo_lab_456"))

    print("\n2) Entrada maliciosa simulada em laboratório:")
    entrada_teste = "admin' --"
    print("Resultado:", autenticar_inseguro(conn, entrada_teste, "qualquer_coisa"))

    conn.close()


if __name__ == "__main__":
    main()
