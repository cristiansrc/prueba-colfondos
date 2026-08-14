#!/usr/bin/env python3
"""
Mini-RAG Utility for Technical Lead Assessment
Permite indexar, consultar y extraer información estratégica de los 15 documentos corporativos en docs/mini_rag/
"""

import os
import sys
import argparse
import re
from pathlib import Path
import math
from collections import Counter

DOCS_DIR = Path(__file__).parent.parent / "docs" / "mini_rag"

def check_status():
    """Muestra el estado de la carpeta docs/mini_rag/."""
    print("=" * 60)
    print(" STATUS DEL MINI-RAG DOCS")
    print("=" * 60)
    if not DOCS_DIR.exists():
        print(f"[!] La carpeta {DOCS_DIR} no existe. Creándola...")
        DOCS_DIR.mkdir(parents=True, exist_ok=True)
    
    files = list(DOCS_DIR.glob("*.md"))
    print(f"Directorio: {DOCS_DIR}")
    print(f"Total de archivos .md encontrados: {len(files)}/15\n")
    
    if not files:
        print("[⏳] Aún no se han cargado los 15 documentos corporativos.")
        print("    Por favor coloca los archivos markdown en la carpeta `docs/mini_rag/`.\n")
    else:
        for file in sorted(files):
            size_kb = file.stat().st_size / 1024
            print(f"  ✓ {file.name:<40} ({size_kb:.1f} KB)")
        print()

def tokenize(text):
    return re.findall(r'\w+', text.lower())

def search_documents(query, top_n=5):
    """Realiza una búsqueda ponderada TF-IDF ligera sobre los documentos Markdown."""
    if not DOCS_DIR.exists():
        print(f"Error: {DOCS_DIR} no existe.")
        return

    files = list(DOCS_DIR.glob("*.md"))
    if not files:
        print("[!] No hay archivos .md para consultar en docs/mini_rag/.")
        return

    query_tokens = tokenize(query)
    if not query_tokens:
        print("[!] Consulta vacía.")
        return

    doc_texts = {}
    doc_tokens = {}
    
    for f in files:
        content = f.read_text(encoding='utf-8', errors='ignore')
        doc_texts[f.name] = content
        doc_tokens[f.name] = tokenize(content)

    N = len(files)
    
    # Pre-calcular Document Frequency (DF) fuera del bucle para optimización O(N*Q)
    df_map = {}
    for q in set(query_tokens):
        df_map[q] = sum(1 for d_toks in doc_tokens.values() if q in d_toks)

    scores = {}
    for doc_name, tokens in doc_tokens.items():
        if not tokens:
            continue
        score = 0
        token_counts = Counter(tokens)
        doc_len = len(tokens)
        
        for q in set(query_tokens):
            tf = token_counts[q] / doc_len if doc_len > 0 else 0
            df = df_map[q]
            idf = math.log((N + 1) / (df + 1)) + 1
            score += tf * idf

        if score > 0:
            scores[doc_name] = score

    sorted_scores = sorted(scores.items(), key=lambda x: x[1], reverse=True)[:top_n]

    print("=" * 60)
    print(f" RESULTADOS DE BÚSQUEDA MINI-RAG PARA: '{query}'")
    print("=" * 60)
    
    if not sorted_scores:
        print("No se encontraron coincidencias relevantes.")
        return

    for rank, (doc_name, score) in enumerate(sorted_scores, 1):
        print(f"\n[{rank}] 📄 Documento: {doc_name} (Relevancia: {score:.4f})")
        print("-" * 50)
        content = doc_texts[doc_name]
        lines = content.splitlines()
        matching_snippets = []
        for i, line in enumerate(lines):
            if any(q in line.lower() for q in query_tokens):
                start = max(0, i - 1)
                end = min(len(lines), i + 2)
                snippet = "\n".join(lines[start:end])
                matching_snippets.append(snippet)
                if len(matching_snippets) >= 3:
                    break
        
        for snippet in matching_snippets:
            print(f"... {snippet.strip()} ...\n")

def list_all():
    """Imprime el contenido de todos los documentos indexados."""
    if not DOCS_DIR.exists():
        return
    files = sorted(list(DOCS_DIR.glob("*.md")))
    for f in files:
        print(f"=== {f.name} ===")
        print(f.read_text(encoding='utf-8', errors='ignore'))
        print("\n" + "="*40 + "\n")

def main():
    parser = argparse.ArgumentParser(description="Mini-RAG CLI para la prueba técnica de Líder Técnico.")
    parser.add_argument("--status", action="store_true", help="Verifica el estado de los documentos cargados.")
    parser.add_argument("--query", "-q", type=str, help="Realiza una consulta sobre los documentos corporativos.")
    parser.add_argument("--list", action="store_true", help="Muestra todo el contenido de los documentos cargados.")

    args = parser.parse_args()

    if len(sys.argv) == 1:
        check_status()
    elif args.query:
        search_documents(args.query)
    elif args.status:
        check_status()
    elif args.list:
        list_all()

if __name__ == "__main__":
    main()
