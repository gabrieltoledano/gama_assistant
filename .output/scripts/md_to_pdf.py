import os, sys, subprocess, re, argparse

def find_browser():
    paths = [
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        os.path.expandvars(r"%LOCALAPPDATA%\Google\Chrome\Application\chrome.exe"),
        os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\Edge\Application\msedge.exe")
    ]
    for p in paths:
        if os.path.exists(p):
            return p
    return None

CSS_STYLES = """
@page {
  size: A4;
  margin: 18mm 15mm 18mm 15mm;
  @bottom-right {
    content: counter(page);
  }
}
body {
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
  color: #1e293b;
  line-height: 1.6;
  font-size: 13.5px;
  background: #ffffff;
  margin: 0;
  padding: 0;
}
h1 {
  font-size: 20px;
  color: #0f172a;
  border-bottom: 2px solid #0f172a;
  padding-bottom: 8px;
  margin-top: 0;
  margin-bottom: 16px;
}
h2 {
  font-size: 16px;
  color: #0f172a;
  border-bottom: 1px solid #e2e8f0;
  padding-bottom: 6px;
  margin-top: 22px;
  margin-bottom: 12px;
  page-break-after: avoid;
  break-after: avoid;
}
h3 {
  font-size: 14px;
  color: #334155;
  margin-top: 16px;

  margin-bottom: 8px;
  page-break-after: avoid;
  break-after: avoid;
}
p {
  margin: 0 0 12px 0;
}
blockquote {
  margin: 0 0 16px 0;
  padding: 10px 14px;
  background-color: #f8fafc;
  border-left: 4px solid #0284c7;
  color: #475569;
  font-size: 13px;
  border-radius: 0 6px 6px 0;
}
ul, ol {
  margin: 0 0 16px 0;
  padding-left: 22px;
}
li {
  margin-bottom: 6px;
}
table {
  width: 100%;
  border-collapse: collapse;
  margin: 16px 0;
  font-size: 12.5px;
  page-break-inside: avoid;
  break-inside: avoid;
}

th, td {
  padding: 8px 10px;
  border: 1px solid #cbd5e1;
  text-align: left;
}
th {
  background-color: #f1f5f9;
  color: #1e293b;
  font-weight: 600;
}
tr:nth-child(even) {
  background-color: #f8fafc;
}
code {
  background-color: #f1f5f9;
  color: #0f172a;
  padding: 2px 5px;
  border-radius: 4px;
  font-family: Consolas, Monaco, "Courier New", monospace;
  font-size: 12px;
}
pre {
  background-color: #0f172a;
  color: #f8fafc;
  padding: 12px;
  border-radius: 6px;
  overflow-x: auto;
  font-size: 12px;
  line-height: 1.4;
}
pre code {
  background: transparent;
  color: inherit;
  padding: 0;
}
hr {
  border: 0;
  border-top: 1px solid #e2e8f0;
  margin: 20px 0;
}
.footer {
  margin-top: 30px;
  border-top: 1px solid #e2e8f0;
  padding-top: 8px;
  font-size: 11px;
  color: #94a3b8;
  text-align: right;
}
"""

def parse_markdown_to_html(md_text):
    lines = md_text.splitlines()
    html_lines = []
    in_table = False
    in_list = False
    in_blockquote = False
    in_code_block = False
    code_block_content = []

    def format_inline(text):
        # 1. Escapar primero los caracteres HTML en el texto de entrada
        text = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        # 2. Reemplazar formato Markdown por etiquetas HTML
        text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
        text = re.sub(r"\*(.+?)\*", r"<em>\1</em>", text)
        text = re.sub(r"`(.+?)`", r"<code>\1</code>", text)
        text = re.sub(r"\[(.+?)\]\((.+?)\)", r'<a href="\2" style="color: #0284c7; text-decoration: none;">\1</a>', text)
        return text


    for line in lines:
        stripped = line.strip()

        # Code block
        if stripped.startswith("```"):
            if in_code_block:
                in_code_block = False
                html_lines.append(f"<pre><code>{'<br>'.join(code_block_content)}</code></pre>")
                code_block_content = []
            else:
                in_code_block = True
                code_block_content = []
            continue

        if in_code_block:
            code_block_content.append(line.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))
            continue

        # Close list if not in list item
        if in_list and not stripped.startswith(("- ", "* ", "+ ")) and not re.match(r"^\d+\.\s", stripped):
            html_lines.append("</ul>")
            in_list = False

        # Close blockquote if not blockquote
        if in_blockquote and not stripped.startswith(">"):
            html_lines.append("</blockquote>")
            in_blockquote = False

        # Close table if not table line
        if in_table and not stripped.startswith("|"):
            html_lines.append("</tbody></table>")
            in_table = False

        if not stripped:
            continue

        # Headers
        if stripped.startswith("### "):
            html_lines.append(f"<h3>{format_inline(stripped[4:])}</h3>")
        elif stripped.startswith("## "):
            html_lines.append(f"<h2>{format_inline(stripped[3:])}</h2>")
        elif stripped.startswith("# "):
            html_lines.append(f"<h1>{format_inline(stripped[2:])}</h1>")


        elif stripped.startswith(">"):
            if not in_blockquote:
                html_lines.append("<blockquote>")
                in_blockquote = True
            html_lines.append(f"<p>{format_inline(stripped[1:].strip())}</p>")
        elif stripped == "---":
            html_lines.append("<hr>")
        elif stripped.startswith(("- ", "* ", "+ ")):
            if not in_list:
                html_lines.append("<ul>")
                in_list = True
            html_lines.append(f"<li>{format_inline(stripped[2:])}</li>")
        elif stripped.startswith("|"):
            # Dividir columnas respetando \| escapados
            raw_cells = re.split(r"(?<!\\)\|", stripped)
            # Quitar el primer y último elemento vacío si la línea empieza y termina con |
            if raw_cells and raw_cells[0].strip() == "":
                raw_cells = raw_cells[1:]
            if raw_cells and raw_cells[-1].strip() == "":
                raw_cells = raw_cells[:-1]
            cells = [c.replace(r"\|", "|").strip() for c in raw_cells]

            if not in_table:
                in_table = True
                html_lines.append("<table><thead><tr>")
                for c in cells:
                    html_lines.append(f"<th>{format_inline(c)}</th>")
                html_lines.append("</tr></thead><tbody>")
            else:
                if all(re.match(r"^:?-+:?$", c) for c in cells if c):
                    continue
                html_lines.append("<tr>")
                for c in cells:
                    html_lines.append(f"<td>{format_inline(c)}</td>")
                html_lines.append("</tr>")
        else:
            html_lines.append(f"<p>{format_inline(stripped)}</p>")


    if in_list:
        html_lines.append("</ul>")
    if in_blockquote:
        html_lines.append("</blockquote>")
    if in_table:
        html_lines.append("</tbody></table>")

    return "\n".join(html_lines)

def convert_md_to_pdf(input_md_path, output_pdf_path=None):
    input_md_path = os.path.abspath(input_md_path)
    if not os.path.exists(input_md_path):
        print(f"[ERROR] No se encontro el archivo Markdown: {input_md_path}")
        return False

    if not output_pdf_path:
        output_pdf_path = os.path.splitext(input_md_path)[0] + ".pdf"
    else:
        output_pdf_path = os.path.abspath(output_pdf_path)

    browser_bin = find_browser()
    if not browser_bin:
        print("[ERROR] No se encontro Chrome o Edge instalado para compilar el PDF.")
        return False

    with open(input_md_path, "r", encoding="utf-8") as f:
        md_text = f.read()

    body_html = parse_markdown_to_html(md_text)

    full_html = f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<style>{CSS_STYLES}</style>
</head>
<body>
{body_html}
<div class="footer">Documento generado con Gama Assistant</div>
</body>
</html>
"""

    temp_html = os.path.splitext(input_md_path)[0] + "_temp_render.html"
    try:
        with open(temp_html, "w", encoding="utf-8") as f:
            f.write(full_html)

        cmd = [
            browser_bin,
            "--headless=new",
            "--disable-gpu",
            "--no-pdf-header-footer",
            f"--print-to-pdf={output_pdf_path}",
            temp_html
        ]
        subprocess.run(cmd, check=True)
        print(f"[OK] PDF generado con exito: {output_pdf_path}")
        return True
    except Exception as e:
        print(f"[ERROR] Fallo la conversion a PDF: {e}")
        return False
    finally:
        if os.path.exists(temp_html):
            try:
                os.remove(temp_html)
            except Exception:
                pass


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Convierte un archivo Markdown (.md) a PDF")
    parser.add_argument("input_md", help="Ruta al archivo Markdown")
    parser.add_argument("-o", "--output", help="Ruta de salida del PDF (opcional)", default=None)
    args = parser.parse_args()

    convert_md_to_pdf(args.input_md, args.output)
