import os
import re
import tkinter as tk
from tkinter import filedialog, messagebox
import docx

def procesar_parrafo(parrafo):
    fragmentos = parrafo.runs
    if not fragmentos:
        return 0
    
    textos_fragmentos = [fragmento.text for fragmento in fragmentos]
    texto_completo = "".join(textos_fragmentos)
    
    coincidencias = list(re.finditer(r'(?<= )[qQ](?= )', texto_completo))
    if not coincidencias:
        return 0
    
    cantidad_reemplazos = len(coincidencias)
    
    for coincidencia in reversed(coincidencias):
        indice_caracter = coincidencia.start()
        valor_caracter = coincidencia.group(0)
        reemplazo = 'que' if valor_caracter == 'q' else 'Que'
        
        longitud_actual = 0
        for indice_fragmento, texto_fragmento in enumerate(textos_fragmentos):
            siguiente_longitud = longitud_actual + len(texto_fragmento)
            if longitud_actual <= indice_caracter < siguiente_longitud:
                indice_relativo = indice_caracter - longitud_actual
                nuevo_texto_fragmento = texto_fragmento[:indice_relativo] + reemplazo + texto_fragmento[indice_relativo + 1:]
                fragmentos[indice_fragmento].text = nuevo_texto_fragmento
                textos_fragmentos[indice_fragmento] = nuevo_texto_fragmento
                break
            longitud_actual = siguiente_longitud
            
    return cantidad_reemplazos

def obtener_parrafos_de_tabla(tabla):
    parrafos = []
    for fila in tabla.rows:
        for celda in fila.cells:
            parrafos.extend(celda.paragraphs)
            for tabla_anidada in celda.tables:
                parrafos.extend(obtener_parrafos_de_tabla(tabla_anidada))
    return parrafos

def obtener_todos_los_parrafos(doc):
    parrafos = list(doc.paragraphs)
    for tabla in doc.tables:
        parrafos.extend(obtener_parrafos_de_tabla(tabla))
    for seccion in doc.sections:
        if seccion.header:
            parrafos.extend(seccion.header.paragraphs)
            for tabla in seccion.header.tables:
                parrafos.extend(obtener_parrafos_de_tabla(tabla))
        if seccion.footer:
            parrafos.extend(seccion.footer.paragraphs)
            for tabla in seccion.footer.tables:
                parrafos.extend(obtener_parrafos_de_tabla(tabla))
    return parrafos

class AplicacionCorrectora:
    def __init__(self, raiz):
        self.raiz = raiz
        self.raiz.title("Quiuta Qs")
        self.raiz.geometry("400x180")
        
        self.archivo_entrada = ""
        
        self.etiqueta_info = tk.Label(raiz, text="Quitar qs", font=("Arial", 11, "bold"))
        self.etiqueta_info.pack(pady=10)
        
        self.btn_cargar = tk.Button(raiz, text="Cargar Word", command=self.cargar_archivo)
        self.btn_cargar.pack(pady=5)
        
        self.lbl_archivo = tk.Label(raiz, text="SELECCIONA UN ARCHIVO PETARDA", fg="gray")
        self.lbl_archivo.pack(pady=5)
        
        self.btn_procesar = tk.Button(raiz, text="Corregir y Guardar", command=self.procesar, state="disabled")
        self.btn_procesar.pack(pady=10)

    def cargar_archivo(self):
        ruta_archivo = filedialog.askopenfilename(filetypes=[("Documentos de Word", "*.docx")])
        if ruta_archivo:
            self.archivo_entrada = ruta_archivo
            self.lbl_archivo.config(text=os.path.basename(ruta_archivo), fg="black")
            self.btn_procesar.config(state="normal")

    def procesar(self):
        if not self.archivo_entrada:
            return
            
        nombre_dir, nombre_archivo = os.path.split(self.archivo_entrada)
        nombre, extension = os.path.splitext(nombre_archivo)
        nombre_guardado = filedialog.asksaveasfilename(
            initialdir=nombre_dir,
            initialfile=f"{nombre}_corregido{extension}",
            filetypes=[("Documentos de Word", "*.docx")],
            defaultextension=".docx"
        )
        
        if not nombre_guardado:
            return
            
        try:
            doc = docx.Document(self.archivo_entrada)
            parrafos = obtener_todos_los_parrafos(doc)
            
            total = 0
            for parrafo in parrafos:
                total += procesar_parrafo(parrafo)
                
            doc.save(nombre_guardado)
            messagebox.showinfo("Listo broski", "Listo broski")
            self.lbl_archivo.config(text="SELECCIONA UN ARCHIVO PETARDA", fg="gray")
            self.btn_procesar.config(state="disabled")
            self.archivo_entrada = ""
        except Exception as e:
            messagebox.showerror("Error", f"Ocurrió un error: {e}")

if __name__ == "__main__":
    raiz = tk.Tk()
    app = AplicacionCorrectora(raiz)
    raiz.mainloop()
