"""Gera as páginas de subcategoria do portfólio e as pastas de vídeo.

Uso:  python tools/gerar_paginas.py

Para adicionar uma subcategoria, inclua uma entrada em SUBCATEGORIAS e rode o script.
Gera:
  pages/<categoria>/<slug>.html
  assets/videos/<categoria>/<slug>/   (coloque os .webm aqui)
Páginas já existentes são sobrescritas; vídeos nunca são tocados.

Vídeos: salve em assets/videos/<categoria>/<slug>/ com o nome  video-N-Nome do dashboard.webm
  N = ordem de exibição; "Nome do dashboard" vira o título. Rode o script e pronto.

Descrição / link de um vídeo (opcional): use "detalhes" da subcategoria, chaveado por N:
  "detalhes": {1: {"descricao": "O que o painel mostra.", "link": "https://..."}}
Subcategorias sem nenhum vídeo na pasta usam a lista "videos" como placeholders.
"""
import re
from pathlib import Path
from urllib.parse import quote

RAIZ = Path(__file__).resolve().parent.parent

CATEGORIAS = {
    "power-bi": {"nome": "Power BI", "ancora": "categorias"},
    "azure-webapps": {"nome": "Azure Webapps", "ancora": "azure-webapps"},
    "python": {"nome": "Python", "ancora": "python"},
    "power-platform": {"nome": "Power Platform", "ancora": "power-platform"},
}

# categoria -> lista de subcategorias
SUBCATEGORIAS = {
    "power-bi": [
        {"slug": "governanca", "titulo": "Governança",
         "descricao": "Dashboards de Governança.",
         "detalhes": {}},
        {"slug": "planejamento", "titulo": "Planejamento",
         "descricao": "Dashboards de Planejamento.",
         "detalhes": {}},
        {"slug": "administrativo", "titulo": "Administrativo",
         "descricao": "Dashboards de Administrativo.",
         "detalhes": {}},
        {"slug": "reports", "titulo": "Reports",
         "descricao": "Dashboards de Reports.",
         "detalhes": {}},
        {"slug": "operacional", "titulo": "Operacional",
         "descricao": "Dashboards de Operacional.",
         "detalhes": {}},
    ],
    "azure-webapps": [
        {"slug": "aplicacoes-web", "titulo": "Aplicações web",
         "descricao": "Webapps sob medida hospedados no Azure, integrados aos dados e processos da operação.",
         "videos": ["Demonstração 1", "Demonstração 2"]},
        {"slug": "apis-integracoes", "titulo": "APIs & integrações",
         "descricao": "Serviços e APIs que conectam sistemas, bancos e ferramentas em uma camada única.",
         "videos": ["Demonstração 1", "Demonstração 2"]},
    ],
    "python": [
        {"slug": "automacoes-scripts", "titulo": "Automações & scripts",
         "descricao": "Eliminação de tarefas repetitivas e rotinas operacionais: soluções que devolvem horas à equipe todos os dias.",
         "videos": ["Demonstração 1", "Demonstração 2"]},
        {"slug": "analise-estatistica", "titulo": "Análise & estatística",
         "descricao": "Análises exploratórias aplicadas a dados de negócio: padrões que sustentam decisões com evidência.",
         "videos": ["Demonstração 1", "Demonstração 2"]},
        {"slug": "pipelines-etl", "titulo": "Pipelines & ETL",
         "descricao": "Integrações entre sistemas e ETLs robustos que alimentam dashboards com dados confiáveis e atualizados.",
         "videos": ["Demonstração 1", "Demonstração 2"]},
    ],
    "power-platform": [
        {"slug": "apps-de-campo", "titulo": "Apps de campo",
         "descricao": "Aplicativos Power Apps que digitalizam processos de campo e escritório, conectados direto aos seus dados.",
         "videos": ["Demonstração 1", "Demonstração 2"]},
        {"slug": "fluxos-automatizados", "titulo": "Fluxos automatizados",
         "descricao": "Power Automate orquestrando aprovações, notificações e integrações, sem intervenção manual.",
         "videos": ["Demonstração 1", "Demonstração 2"]},
        {"slug": "ecossistema-integrado", "titulo": "Ecossistema integrado",
         "descricao": "Power Apps, Automate e BI trabalhando juntos: o ecossistema completo em uma só solução.",
         "videos": ["Demonstração 1", "Demonstração 2"]},
    ],
}

TEMPLATE = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{titulo} — {cat_nome} — Felipe H. Bortolini</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700;800&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="../../assets/css/style.css" />
</head>
<body>

  <header class="header" role="banner">
    <nav class="nav container" aria-label="Navegação principal">
      <a href="../../index.html" class="nav-logo"><span>Felipe H.</span> Bortolini</a>
      <ul class="nav-links" id="nav-links">
        <li><a href="../../index.html#metodo">Método</a></li>
        <li><a href="../../index.html#categorias">Power BI</a></li>
        <li><a href="../../index.html#azure-webapps">Azure Webapps</a></li>
        <li><a href="../../index.html#python">Python</a></li>
        <li><a href="../../index.html#power-platform">Power Platform</a></li>
        <li><a href="../../index.html#contato" class="nav-cta">Contato</a></li>
      </ul>
      <button class="nav-toggle" aria-label="Abrir menu" aria-expanded="false" aria-controls="nav-links">
        <span></span><span></span><span></span>
      </button>
    </nav>
  </header>

  <main>

    <section class="page-hero" aria-labelledby="page-title">
      <div class="container">
        <nav class="breadcrumb" aria-label="Localização">
          <a href="../../index.html">Portfólio</a>
          <svg width="12" height="12" viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M6 3l5 5-5 5" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>
          <a href="../../index.html#{ancora}">{cat_nome}</a>
          <svg width="12" height="12" viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M6 3l5 5-5 5" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>
          <span>{titulo}</span>
        </nav>
        <h1 id="page-title">{titulo}</h1>
        <p>{descricao}</p>
      </div>
    </section>

    <section class="section dashboards-section" aria-labelledby="videos-title">
      <div class="container">
        <div class="section-header" style="text-align:left; margin-bottom: 2rem;">
          <p class="section-eyebrow">{cat_nome}</p>
          <h2 id="videos-title">Demonstrações</h2>
          <hr class="divider" style="margin: 1rem 0;" aria-hidden="true" />
        </div>

        <div class="dashboards-grid">
{videos}
        </div>

        <div style="text-align:center; margin-top: 3rem;">
          <a href="../../index.html#{ancora}" class="btn btn-outline">
            <svg width="14" height="14" viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M10 3L5 8l5 5" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>
            Ver todas as categorias
          </a>
        </div>
      </div>
    </section>

  </main>

  <footer class="footer" role="contentinfo">
    <div class="container">
      <div class="footer-inner">
        <p class="footer-logo">Felipe H. Bortolini</p>
        <nav class="footer-links" aria-label="Links do rodapé">
          <a href="../../index.html">Início</a>
          <a href="../../index.html#contato">Contato</a>
        </nav>
        <p class="footer-copy">&copy; <span id="year"></span> Felipe H. Bortolini.</p>
      </div>
    </div>
  </footer>

  <script>document.getElementById('year').textContent = new Date().getFullYear();</script>
  <script src="../../assets/js/main.js"></script>
</body>
</html>
"""

VIDEO = """          <div class="video-wrapper">
            <div class="video-header">
              <h4>{titulo}</h4>
            </div>
            <div class="video-stage">
              <div class="video-placeholder" role="region" aria-label="Vídeo ainda não adicionado">
                <svg width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M10 9l5 3-5 3z"/></svg>
                <p>Vídeo ainda não adicionado.<br/>Salve o arquivo em<br/><code>{caminho}</code></p>
              </div>
              <video controls preload="metadata" playsinline>
                <source src="../../{caminho_url}" type="video/webm" />
              </video>
            </div>{info}
          </div>"""

INFO = """
            <div class="video-info">{descricao}{link}
            </div>"""


PADRAO_VIDEO = re.compile(r"^video-(\d+)(?:-(.+))?$", re.IGNORECASE)


def lista_videos(cat, sub, pasta_vid):
    """Vídeos da pasta (video-N-Nome.webm) ordenados por N; sem vídeos, usa os placeholders."""
    achados = []
    for f in pasta_vid.glob("*.webm"):
        m = PADRAO_VIDEO.match(f.stem)
        n = int(m.group(1)) if m else 10**6
        titulo = (m.group(2) if m and m.group(2) else f"Demonstração {n}" if m else f.stem).strip()
        achados.append((n, f.name, titulo))
    if achados:
        itens = []
        for n, nome, titulo in sorted(achados):
            item = {"titulo": titulo, "arquivo": nome}
            item.update(sub.get("detalhes", {}).get(n, {}))
            itens.append(item)
        return itens
    return [{"titulo": t, "arquivo": f"video-{i}.webm"} for i, t in enumerate(sub.get("videos", []), 1)]


def bloco_video(cat, slug, item):
    caminho = f"assets/videos/{cat}/{slug}/{item['arquivo']}"
    descricao = item.get("descricao")
    link = item.get("link")
    info = ""
    if descricao or link:
        d = f"\n              <p>{descricao}</p>" if descricao else ""
        l = (f'\n              <a class="btn btn-outline btn-sm" href="{link}" target="_blank" '
             f'rel="noopener noreferrer">Abrir solução</a>') if link else ""
        info = INFO.format(descricao=d, link=l)
    return VIDEO.format(titulo=item["titulo"], caminho=caminho,
                        caminho_url=quote(caminho), info=info)


def main():
    for cat, subs in SUBCATEGORIAS.items():
        info = CATEGORIAS[cat]
        pasta_pag = RAIZ / "pages" / cat
        pasta_pag.mkdir(parents=True, exist_ok=True)
        for sub in subs:
            pasta_vid = RAIZ / "assets" / "videos" / cat / sub["slug"]
            pasta_vid.mkdir(parents=True, exist_ok=True)
            (pasta_vid / ".gitkeep").touch()
            blocos = [bloco_video(cat, sub["slug"], v) for v in lista_videos(cat, sub, pasta_vid)]
            html = TEMPLATE.format(
                titulo=sub["titulo"].replace("&", "&amp;"), descricao=sub["descricao"],
                cat_nome=info["nome"], ancora=info["ancora"], videos="\n\n".join(blocos))
            (pasta_pag / f"{sub['slug']}.html").write_text(html, encoding="utf-8")
            print("ok", cat, sub["slug"])


if __name__ == "__main__":
    main()
