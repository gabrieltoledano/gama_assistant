import os
import sys
import json
from typing import List, Optional, Dict, Any

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.append(CURRENT_DIR)

from auth_google import get_gspread_client, get_drive_service, get_slides_service, get_docs_service
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("google-workspace")

def _clean_sheet_id(spreadsheet_id_or_url: str) -> str:
    if "spreadsheets/d/" in spreadsheet_id_or_url:
        return spreadsheet_id_or_url.split("spreadsheets/d/")[1].split("/")[0]
    return spreadsheet_id_or_url

def _clean_presentation_id(presentation_id_or_url: str) -> str:
    if "presentation/d/" in presentation_id_or_url:
        return presentation_id_or_url.split("presentation/d/")[1].split("/")[0]
    return presentation_id_or_url

def _clean_doc_id(doc_id_or_url: str) -> str:
    if "document/d/" in doc_id_or_url:
        return doc_id_or_url.split("document/d/")[1].split("/")[0]
    return doc_id_or_url

# ==========================================
# GOOGLE SHEETS TOOLS
# ==========================================

@mcp.tool()
def gsheets_read_cell(spreadsheet_id: str, sheet_name: str, cell: str) -> str:
    """Lee el valor de una celda específica en Google Sheets (ej: 'A1', 'P5')."""
    gc = get_gspread_client()
    sh = gc.open_by_key(_clean_sheet_id(spreadsheet_id))
    ws = sh.worksheet(sheet_name)
    val = ws.acell(cell).value
    return str(val) if val is not None else ""

@mcp.tool()
def gsheets_update_cell(spreadsheet_id: str, sheet_name: str, cell: str, value: str) -> str:
    """Actualiza de forma quirúrgica una celda en Google Sheets."""
    gc = get_gspread_client()
    sh = gc.open_by_key(_clean_sheet_id(spreadsheet_id))
    ws = sh.worksheet(sheet_name)
    ws.update_acell(cell, value)
    return f"Celda {cell} actualizada con éxito en '{sheet_name}'."

@mcp.tool()
def gsheets_read_sheet(spreadsheet_id: str, sheet_name: str) -> str:
    """Obtiene todos los valores de una pestaña en formato JSON (matriz de filas)."""
    gc = get_gspread_client()
    sh = gc.open_by_key(_clean_sheet_id(spreadsheet_id))
    ws = sh.worksheet(sheet_name)
    data = ws.get_all_values()
    return json.dumps(data, ensure_ascii=False)

@mcp.tool()
def gsheets_list_tabs(spreadsheet_id: str) -> List[str]:
    """Lista los nombres de todas las pestañas de un libro de Google Sheets."""
    gc = get_gspread_client()
    sh = gc.open_by_key(_clean_sheet_id(spreadsheet_id))
    return [ws.title for ws in sh.worksheets()]

# ==========================================
# GOOGLE DRIVE TOOLS
# ==========================================

@mcp.tool()
def gdrive_list_files(query: Optional[str] = None, page_size: int = 25) -> str:
    """Lista archivos en Google Drive con una consulta opcional (ej: \"name contains 'Calendario' and trashed = false\")."""
    drive = get_drive_service()
    q = query if query else "trashed = false"
    results = drive.files().list(
        q=q,
        pageSize=page_size,
        fields="files(id, name, mimeType, webViewLink, parents)"
    ).execute()
    files = results.get("files", [])
    return json.dumps(files, ensure_ascii=False, indent=2)

@mcp.tool()
def gdrive_get_file_info(file_id: str) -> str:
    """Obtiene los metadatos y enlaces de un archivo en Google Drive a partir de su ID."""
    drive = get_drive_service()
    meta = drive.files().get(
        fileId=file_id,
        fields="id, name, mimeType, webViewLink, parents, createdTime, modifiedTime"
    ).execute()
    return json.dumps(meta, ensure_ascii=False, indent=2)

@mcp.tool()
def gdrive_create_folder(folder_name: str, parent_id: Optional[str] = None) -> str:
    """Crea una carpeta nueva en Google Drive."""
    drive = get_drive_service()
    metadata: Dict[str, Any] = {
        'name': folder_name,
        'mimeType': 'application/vnd.google-apps.folder'
    }
    if parent_id:
        metadata['parents'] = [parent_id]
    created = drive.files().create(body=metadata, fields='id, name, webViewLink').execute()
    return json.dumps(created, ensure_ascii=False, indent=2)

@mcp.tool()
def gdrive_set_permissions(file_id: str, role: str = "reader", perm_type: str = "anyone") -> str:
    """Configura los permisos de acceso de un archivo en Google Drive (por defecto público de lectura)."""
    drive = get_drive_service()
    perm = drive.permissions().create(fileId=file_id, body={'role': role, 'type': perm_type}).execute()
    return json.dumps(perm, ensure_ascii=False, indent=2)

# ==========================================
# GOOGLE SLIDES TOOLS
# ==========================================

@mcp.tool()
def gslides_get_presentation(presentation_id: str) -> str:
    """Obtiene la estructura detallada de una presentación de Google Slides (títulos, diapositivas y elementos visuales)."""
    slides = get_slides_service()
    pid = _clean_presentation_id(presentation_id)
    pres = slides.presentations().get(presentationId=pid).execute()
    return json.dumps(pres, ensure_ascii=False, indent=2)

@mcp.tool()
def gslides_batch_update(presentation_id: str, requests_json: str) -> str:
    """Ejecuta una lista de operaciones batchUpdate en una presentación de Google Slides en formato JSON."""
    slides = get_slides_service()
    pid = _clean_presentation_id(presentation_id)
    reqs = json.loads(requests_json) if isinstance(requests_json, str) else requests_json
    res = slides.presentations().batchUpdate(presentationId=pid, body={'requests': reqs}).execute()
    return json.dumps(res, ensure_ascii=False, indent=2)

@mcp.tool()
def gslides_replace_image(presentation_id: str, image_object_id: str, new_image_url: str) -> str:
    """Reemplaza quirúrgicamente una imagen en Google Slides manteniendo posición, escala y dimensiones originales."""
    slides = get_slides_service()
    pid = _clean_presentation_id(presentation_id)
    req = [{
        'replaceImage': {
            'imageObjectId': image_object_id,
            'imageReplaceMethod': 'CENTER_INSIDE',
            'url': new_image_url
        }
    }]
    res = slides.presentations().batchUpdate(presentationId=pid, body={'requests': req}).execute()
    return json.dumps(res, ensure_ascii=False, indent=2)

@mcp.tool()
def gslides_replace_all_text(presentation_id: str, find_text: str, replace_text: str, match_case: bool = True) -> str:
    """Busca y reemplaza una ocurrencia de texto en toda la presentación de Google Slides."""
    slides = get_slides_service()
    pid = _clean_presentation_id(presentation_id)
    req = [{
        'replaceAllText': {
            'containsText': {
                'text': find_text,
                'matchCase': match_case
            },
            'replaceText': replace_text
        }
    }]
    res = slides.presentations().batchUpdate(presentationId=pid, body={'requests': req}).execute()
    return json.dumps(res, ensure_ascii=False, indent=2)

# ==========================================
# GOOGLE DOCS TOOLS
# ==========================================

@mcp.tool()
def gdocs_get_document(document_id: str) -> str:
    """Obtiene el contenido completo y estructura de un Google Doc."""
    docs = get_docs_service()
    did = _clean_doc_id(document_id)
    doc = docs.documents().get(documentId=did).execute()
    return json.dumps(doc, ensure_ascii=False, indent=2)

@mcp.tool()
def gdocs_batch_update(document_id: str, requests_json: str) -> str:
    """Ejecuta una lista de operaciones batchUpdate en Google Docs en formato JSON."""
    docs = get_docs_service()
    did = _clean_doc_id(document_id)
    reqs = json.loads(requests_json) if isinstance(requests_json, str) else requests_json
    res = docs.documents().batchUpdate(documentId=did, body={'requests': reqs}).execute()
    return json.dumps(res, ensure_ascii=False, indent=2)

if __name__ == "__main__":
    mcp.run()
