# -*- coding: utf-8 -*-
"""Genera un folleto PDF con mockups y leyenda por imagen (orden = nombre)."""
from pathlib import Path
from fpdf import FPDF

CARPETA_IMAGENES = Path(__file__).parent / "mockups_extracted"
PDF_SALIDA = Path(__file__).parent / "Folleto_Mockups_Sitio_Cafe.pdf"

ANCHO_IMAGEN_MM = 180  # A4 210 - margenes

def listar_imagenes_ordenadas():
    ext = (".png", ".jpg", ".jpeg", ".gif", ".webp")
    archivos = [f for f in CARPETA_IMAGENES.iterdir() if f.is_file() and f.suffix.lower() in ext]
    return sorted(archivos, key=lambda x: x.name)

def main():
    imagenes = listar_imagenes_ordenadas()
    if not imagenes:
        print("No se encontraron imagenes en", CARPETA_IMAGENES)
        return

    pdf = FPDF(orientation="P", unit="mm", format="A4")
    pdf.set_margins(15, 15, 15)
    pdf.set_auto_page_break(True, margin=15)

    for i, ruta in enumerate(imagenes, start=1):
        pdf.add_page()
        nombre = ruta.name
        # Titulo del folleto solo en primera pagina
        if i == 1:
            pdf.set_font("Helvetica", "B", 16)
            pdf.cell(0, 12, "Folleto de mockups - Sitio web cafe B2C", ln=True, align="C")
            pdf.set_font("Helvetica", "", 10)
            pdf.cell(0, 8, "Argentina y Colombia | WordPress + WooCommerce | Paleta: negro, dorado, verde", ln=True, align="C")
            pdf.ln(6)
        # Leyenda (orden = numero)
        pdf.set_font("Helvetica", "B", 12)
        pdf.cell(0, 8, f"Mockup {i}. {nombre}", ln=True)
        pdf.set_font("Helvetica", "", 9)
        pdf.cell(0, 6, "Sitio de cafe de especialidad - Diseno funcional y tecnico para tienda online.", ln=True)
        pdf.ln(4)
        # Imagen escalada al ancho, manteniendo proporcion
        if ruta.exists():
            try:
                pdf.image(str(ruta), x=15, y=pdf.get_y(), w=ANCHO_IMAGEN_MM, keep_aspect_ratio=True)
            except Exception as e:
                pdf.cell(0, 15, f"[ Error al insertar imagen: {e} ]", ln=True)
        else:
            pdf.cell(0, 15, f"[ No encontrada: {nombre} ]", ln=True)
        pdf.ln(5)
    pdf.output(str(PDF_SALIDA))
    print("PDF generado:", PDF_SALIDA)

if __name__ == "__main__":
    main()
