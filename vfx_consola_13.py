# Version 17 - ESCARABAJO
import customtkinter as ctk
from tkinter import font as tkfont
import cv2
import numpy as np
from PIL import Image, ImageTk
import os
import sys
import time
import random
import ctypes # Para registrar la fuente en Windows

# --- CONSTANTES CYBERPUNK ---
COLOR_FONDO = "#050505"
COLOR_ACCENTO = "#1a1a1a"
COLOR_NEON = "#00ff41" # Verde Matrix
COLOR_PELIGRO = "#330000"
NOMBRE_FUENTE = "Neuropolitical Rg" # Nombre interno de la fuente

# --- CARGA DE RECURSOS EXTERNOS ---
base_path = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))
img_path = os.path.join(base_path, "buble.png")
font_path = os.path.join(base_path, "Neuropolitical Rg.otf")

def load_custom_font():
    """Registra la fuente en el sistema de forma temporal para que Tkinter la vea."""
    if os.path.exists(font_path):
        # Carga técnica para Windows (AddFontResourceEx)
        FR_PRIVATE = 0x10
        ctypes.windll.gdi32.AddFontResourceExW(font_path, FR_PRIVATE, 0)
    else:
        print(f"Advertencia: No se encontró {font_path}. Se usará fuente por defecto.")

# ======================================================
# FASE 1: SECUENCIA DE ARRANQUE (BOOT_SPLASH)
# ======================================================
def run_boot_sequence():
    boot = ctk.CTk()
    boot.overrideredirect(True)
    boot.configure(fg_color="black")
    
    w, h = 800, 800
    sw, sh = boot.winfo_screenwidth(), boot.winfo_screenheight()
    boot.geometry(f"{w}x{h}+{(sw//2)-(w//2)}+{(sh//2)-(h//2)}")
    
    canvas = ctk.CTkCanvas(boot, width=w, height=h, bg="black", highlightthickness=0)
    canvas.pack()
    
    CHARS = "0123456789@#$%&M#*-:. "
    STEP = 12
    
    if os.path.exists(img_path):
        img_ref = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
        img_ref = cv2.resize(img_ref, (w, h))
        rev_map = np.random.randint(1, 41, size=(h, w))
        
        for t in range(1, 42):
            canvas.delete("ascii")
            for y in range(0, h, STEP):
                for x in range(0, w, STEP):
                    if rev_map[y, x] <= t and img_ref[y, x] > 100:
                        char = random.choice(CHARS)
                        canvas.create_text(x, y, text=char, fill=COLOR_NEON, 
                                          font=("Lucida Console", 10), tags="ascii")
            
            boot.update_idletasks()
            boot.update()
            time.sleep(0.08)

        canvas.create_text(w//2, h-30, text="[ CONSOLA DE ESCARABAJO v.1]", 
                          fill=COLOR_NEON, font=(NOMBRE_FUENTE, 12))
        boot.update()
        time.sleep(8)
    else:
        print(f"Error: No se encontró {img_path}")
        time.sleep(2)
    
    boot.destroy()

# ======================================================
# FASE 2: CONSOLA DE TRABAJO (FEANOR_VFX_STATION)
# ======================================================
class FeanorVFXStation(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("ESCARABAJO_CONSOLA")
        self.geometry("1300x900")
        self.configure(fg_color=COLOR_FONDO)
        
        # --- ESTADO Y VARIABLES ---
        self.fx_windows = {"SUPERFICIE": None, "ABERRACION": None, "PIXELEADO": None}
        self.active_liquido = ctk.BooleanVar(value=False)
        self.active_mosaico = ctk.BooleanVar(value=False)
        self.active_pixeleado = ctk.BooleanVar(value=False)
        self.do_invert = ctk.BooleanVar(value=False)
        self.fx_capacity = ctk.DoubleVar(value=1.0)
        self.sub_modo = ctk.StringVar(value="MERCURIO")
        self.color_levels = ctk.IntVar(value=32)
        self.pixel_size_mosaic = ctk.IntVar(value=8)
        self.fps_limit = ctk.IntVar(value=30)
        self.pixel_size_pure = ctk.IntVar(value=10)
        self.intensity_levels = ctk.IntVar(value=8)
        self.brightness_val = ctk.DoubleVar(value=0.5)
        self.active_aberracion = ctk.BooleanVar(value=False)
        self.aberration_shift = ctk.IntVar(value=5)
        self.active_glow = ctk.BooleanVar(value=False)
        self.glow_intensity = ctk.DoubleVar(value=0.5)
        self.pixel_stretch = ctk.IntVar(value=1) # 1 es normal, >1 estira
        # Variables exclusivas para el área de PIXELEADO
        self.active_pixeleado = ctk.BooleanVar(value=False)
        self.pixel_size_pure = ctk.IntVar(value=20)
        self.intensity_levels = ctk.IntVar(value=8)
        self.active_grid_pure = ctk.BooleanVar(value=False) # Rejilla para Pixeleado
        self.active_noise_pure = ctk.BooleanVar(value=False) # Ruido para Pixeleado
    
        self.cap = None
        self.proyectando = False
        self.last_frame_time = time.time()
        self.stored_frame = None

        self.setup_ui()
        self.protocol("WM_DELETE_WINDOW", self.on_closing)
        self.update_loop()

    def setup_ui(self):
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Panel Lateral
        self.ctrl_panel = ctk.CTkFrame(self, width=250, border_width=1, border_color=COLOR_NEON, fg_color=COLOR_ACCENTO)
        self.ctrl_panel.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)

        ctk.CTkLabel(self.ctrl_panel, text="[ ESCARABAJO.EXE ]", font=(NOMBRE_FUENTE, 20, "bold"), text_color=COLOR_NEON).pack(pady=20)

        ctk.CTkButton(self.ctrl_panel, text="CARGAR VIDEO", font=(NOMBRE_FUENTE, 12), command=self.load_video, fg_color=COLOR_ACCENTO, border_width=1, border_color=COLOR_NEON).pack(pady=10, padx=20, fill="x")
        ctk.CTkButton(self.ctrl_panel, text="CAMARA", font=(NOMBRE_FUENTE, 12), command=self.open_camera, fg_color=COLOR_ACCENTO, border_width=1, border_color=COLOR_NEON).pack(pady=5, padx=20, fill="x")

        ctk.CTkLabel(self.ctrl_panel, text="> FUNCIONES", font=(NOMBRE_FUENTE, 14), text_color=COLOR_NEON).pack(pady=15)
        
        self.create_fx_switch("MODULO_SUPERFICIE", self.active_liquido, "SUPERFICIE")
        self.create_fx_switch("MODULO_ABERRACION", self.active_mosaico, "ABERRACION")
        self.create_fx_switch("MODULO_PIXELEADO", self.active_pixeleado, "PIXELEADO")

        ctk.CTkSwitch(self.ctrl_panel, text="INVERT_COLORS", variable=self.do_invert, text_color=COLOR_NEON, progress_color=COLOR_NEON, font=(NOMBRE_FUENTE, 12)).pack(pady=25)

        self.btn_proj = ctk.CTkButton(self.ctrl_panel, text="OPEN_PROJECTION", font=(NOMBRE_FUENTE, 12, "bold"), fg_color=COLOR_PELIGRO, border_width=1, border_color="red", command=self.toggle_projection)
        self.btn_proj.pack(side="bottom", pady=20, padx=20, fill="x")

        # Display Principal
        self.display_frame = ctk.CTkFrame(self, fg_color="#000")
        self.display_frame.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)
        self.video_lbl = ctk.CTkLabel(self.display_frame, text="[ NO_SIGNAL ]", font=(NOMBRE_FUENTE, 24), text_color=COLOR_NEON)
        self.video_lbl.pack(expand=True, fill="both")
        self.hist_lbl = ctk.CTkLabel(self.display_frame, text="", height=120)
        self.hist_lbl.pack(side="bottom", fill="x")

    def create_fx_switch(self, nombre, var, key):
        ctk.CTkCheckBox(self.ctrl_panel, text=nombre, variable=var, 
                        command=lambda: self.toggle_fx_window(key),
                        text_color=COLOR_NEON, fg_color=COLOR_NEON, font=(NOMBRE_FUENTE, 12)).pack(pady=8, padx=20, anchor="w")

    def open_fx_ui(self, key):
        win = ctk.CTkToplevel(self)
        win.attributes("-topmost", True)
        win.configure(fg_color=COLOR_FONDO)
        win.protocol("WM_DELETE_WINDOW", lambda: self.close_fx_x(key))
        self.fx_windows[key] = win

        if key == "SUPERFICIE":
            win.title("SUB FUNCIONES")
            botones = [("MERCURIO", "MERCURIO"), ("CALOR", "CALOR"), ("FUCSIA", "FUCSIA"),
                       ("GRISES", "GRISES"), ("MORADILLOS", "MORADILLOS"), ("VERDE", "VERDE"),
                       ("POP ART", "POP ART"), ("PUNTOS", "PUNTOS"), ("PUNTOS INVERTIDOS", "PUNTOS INVERTIDOS")]
            for txt, val in botones:
                ctk.CTkButton(win, text=txt, font=(NOMBRE_FUENTE, 11), fg_color=COLOR_ACCENTO, border_width=1, border_color=COLOR_NEON, 
                               command=lambda s=val: self.sub_modo.set(s)).pack(pady=2, padx=10, fill="x")
            ctk.CTkLabel(win, text="FUERZA", font=(NOMBRE_FUENTE, 11), text_color=COLOR_NEON).pack(pady=(10,0))
            ctk.CTkSlider(win, from_=0.5, to=2.0, variable=self.fx_capacity, button_color=COLOR_NEON).pack(pady=5, padx=10)
        
        elif key == "ABERRACION": 
            win.title("ABERRACION")
            win.geometry("300x600") # Un poco más alto para el nuevo slider

            # --- ABERRACIÓN CROMÁTICA ---
            ctk.CTkLabel(win, text="[ ABERRACION_CROMATICA ]", font=(NOMBRE_FUENTE, 12), text_color=COLOR_NEON).pack(pady=(10,5))
            ctk.CTkSwitch(win, text="ACTIVAR_SPLIT", variable=self.active_aberracion, text_color=COLOR_NEON, font=(NOMBRE_FUENTE, 10)).pack(pady=5)
            # Añadimos slider para la fuerza del split
            ctk.CTkSlider(win, from_=1, to=30, variable=self.aberration_shift, button_color=COLOR_NEON).pack(pady=5, padx=20)
            # --- GLOW (RESPLANDOR) ---
            ctk.CTkSwitch(win, text="ACTIVAR_GLOW", variable=self.active_glow, text_color=COLOR_NEON).pack(pady=5)
            ctk.CTkSlider(win, from_=0.1, to=1.5, variable=self.glow_intensity, button_color=COLOR_NEON).pack(pady=5, padx=20)
            # --- CUANTIZACIÓN (LISTBOX DE COLORES) ---
            ctk.CTkLabel(win, text="[ PALETA_COLOR ]", font=(NOMBRE_FUENTE, 12), text_color=COLOR_NEON).pack(pady=(15,5))
            ctk.CTkLabel(win, text="PIXEL_STRETCH", font=(NOMBRE_FUENTE, 10), text_color=COLOR_NEON).pack()
            ctk.CTkSlider(win, from_=1, to=10, variable=self.pixel_stretch, button_color=COLOR_NEON).pack(pady=5, padx=20)
            color_options = ["0", "2", "4", "8", "16", "32", "64", "128", "240", "256"]
            self.color_listbox = ctk.CTkComboBox(win, values=color_options, font=(NOMBRE_FUENTE, 11), 
                                                command=lambda v: self.color_levels.set(int(v)))
            self.color_listbox.set(str(self.color_levels.get()))
            self.color_listbox.pack(pady=10, padx=20, fill="x")

            # --- FPS CONTROL (LISTBOX) ---
            ctk.CTkLabel(win, text="[ FPS ]", font=(NOMBRE_FUENTE, 12), text_color=COLOR_NEON).pack(pady=(15,5))
            fps_options = ["2", "4", "8", "16", "24", "28", "30"]
            self.fps_listbox = ctk.CTkComboBox(win, values=fps_options, font=(NOMBRE_FUENTE, 11),
                                              command=lambda v: self.fps_limit.set(int(v)))
            self.fps_listbox.set(str(self.fps_limit.get()))
            self.fps_listbox.pack(pady=5, padx=20, fill="x")

            # --- PIXELACIÓN (SLIDER) ---
            ctk.CTkLabel(win, text="[ TAMAÑO_PIXEL ]", font=(NOMBRE_FUENTE, 12), text_color=COLOR_NEON).pack(pady=(15,5))
            ctk.CTkSlider(win, from_=1, to=50, variable=self.pixel_size_mosaic, button_color=COLOR_NEON).pack(pady=10, padx=20, fill="x")

        elif key == "PIXELEADO":
            win.title("RETRO_PIXEL")
            win.geometry("300x500")
            ctk.CTkLabel(win, text="[ MOTOR_RETRO_PURO ]", font=(NOMBRE_FUENTE, 12), text_color=COLOR_NEON).pack(pady=10)
            ctk.CTkSwitch(win, text="ACTIVAR_PIXELEADO", variable=self.active_pixeleado, text_color=COLOR_NEON).pack(pady=5)
        
            # Sliders principales
            ctk.CTkLabel(win, text="TAMAÑO_PIXEL", font=(NOMBRE_FUENTE, 10)).pack()
            ctk.CTkSlider(win, from_=1, to=100, variable=self.pixel_size_pure, button_color=COLOR_NEON).pack(pady=5, padx=20)    
            ctk.CTkLabel(win, text="NIVELES_COLOR", font=(NOMBRE_FUENTE, 10)).pack()
            ctk.CTkSlider(win, from_=2, to=32, variable=self.intensity_levels, button_color=COLOR_NEON).pack(pady=5, padx=20)

            # Nuevos añadidos del Ultimate Retro Engine
            ctk.CTkSwitch(win, text="AÑADIR_REJILLA", variable=self.active_grid_pure, text_color=COLOR_NEON).pack(pady=10)
            ctk.CTkSwitch(win, text="AÑADIR_ESTATICA", variable=self.active_noise_pure, text_color=COLOR_NEON).pack(pady=5)

    # --- (LÓGICA DE EFECTOS Y LOOP SE MANTIENEN IGUAL QUE V16) ---
    def apply_halftone(self, img, step=5):
        h, w = img.shape[:2]
        res = np.full((h, w), 255, dtype=np.uint8)
        for y in range(0, h, step):
            for x in range(0, w, step):
                roi = img[y:y+step, x:x+step]
                avg = np.mean(roi)
                radius = int((1 - avg/255) * (step / 2) * 1.6)
                if radius > 1: cv2.circle(res, (x + step//2, y + step//2), radius, 0, -1)
        return res

    def apply_liquid_metal_logic(self, frame):
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        blurred = cv2.GaussianBlur(gray, (15, 15), 0)
        lut = np.array([int(255*(np.abs(np.sin(i/255*np.pi*1.5)))) for i in range(256)]).astype("uint8")
        metal = cv2.LUT(blurred, lut)
        return cv2.convertScaleAbs(metal, alpha=1.8, beta=-40)

    def apply_pop_art_logic(self, frame, style="frijolero"):
        color_src = cv2.bilateralFilter(frame, 9, 75, 75)
        gray = cv2.cvtColor(color_src, cv2.COLOR_BGR2GRAY)
        edges = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 9, 9)
        inds = np.clip(np.digitize(gray, np.linspace(0, 256, 5)) - 1, 0, 3)
        if style == "frijolero": palette = np.array([[30,30,30], [80,80,80], [160,160,160], [240,240,240]], dtype=np.uint8)
        elif style == "pop": palette = np.array([[60, 0, 0], [0, 0, 180], [0, 160, 0], [220, 220, 220]], dtype=np.uint8)
        else: palette = np.array([[80, 0, 80], [255, 0, 128], [0, 255, 255], [255, 255, 255]], dtype=np.uint8)
        return cv2.bitwise_and(palette[inds], cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR))

    def proc_matrix_engine(self, frame):
        h, w = frame.shape[:2]
        p = max(1, self.pixel_size_pure.get())
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        mini = cv2.resize(gray, (max(1, w // p), max(1, h // p)))
        pixelated = cv2.resize(mini, (w, h), interpolation=cv2.INTER_NEAREST)
        factor = 256 // max(2, 34 - self.intensity_levels.get())
        pixelated = (pixelated // factor) * factor
        return cv2.merge([np.zeros_like(pixelated), pixelated, np.zeros_like(pixelated)])
    
    def apply_pixel_stretch(self, img, factor):
        if factor <= 1: return img
        h, w = img.shape[:2]
        # Reducimos el ancho y volvemos a estirar para crear el efecto de líneas
        small = cv2.resize(img, (max(1, w // factor), h), interpolation=cv2.INTER_NEAREST)
        return cv2.resize(small, (w, h), interpolation=cv2.INTER_NEAREST)

    def apply_glow(self, img, intensity):
        # Efecto de resplandor mediante desenfoque gaussiano y suma ponderada
        blur = cv2.GaussianBlur(img, (25, 25), 0)
        return cv2.addWeighted(img, 1.0, blur, intensity, 0)
    
    def apply_chromatic_aberration(self, img, shift):
        if shift <= 0: return img
        b, g, r = cv2.split(img)
        r = np.roll(r, shift, axis=1)  # Desplazamiento horizontal (visto en mensajes previos)
        b = np.roll(b, -shift, axis=1)
        return cv2.merge([b, g, r])

    def apply_effects_chain(self, frame):
        res = frame.copy()
        orig = frame.copy()
        h, w = res.shape[:2]
        if self.active_liquido.get():
            sm = self.sub_modo.get()
            if sm == "MERCURIO": fx = cv2.merge([self.apply_liquid_metal_logic(res)]*3)
            elif sm == "CALOR": fx = cv2.applyColorMap(res, cv2.COLORMAP_JET)
            elif sm == "FUCSIA": fx = cv2.applyColorMap(res, cv2.COLORMAP_HSV)
            elif sm == "GRISES": fx = self.apply_pop_art_logic(res, "frijolero")
            elif sm == "MORADILLOS": fx = self.apply_pop_art_logic(res, "fucsia")
            elif sm == "VERDE": fx = self.proc_matrix_engine(res)
            elif sm == "POP ART": fx = self.apply_pop_art_logic(res, "pop")
            elif "PUNTOS" in sm:
                g = self.apply_liquid_metal_logic(res) if "INVERT" in sm else cv2.cvtColor(res, cv2.COLOR_BGR2GRAY)
                fx = cv2.cvtColor(self.apply_halftone(g), cv2.COLOR_GRAY2BGR)
            res = cv2.addWeighted(orig, 1.0-(self.fx_capacity.get()/2), fx, self.fx_capacity.get(), 0)
        # EFECTO ABERRACION
        if self.active_aberracion.get():
            res = self.apply_chromatic_aberration(res, self.aberration_shift.get())

        # EFECTO PIXELEADO / CUANTIZACIÓN (Ahora integrado con los controles del panel ABERRACION)
        # Nota: Usamos las variables que vinculaste en el ComboBox y Slider del nuevo panel
        if self.active_mosaico.get(): 
            ps = max(1, self.pixel_size_mosaic.get())
            st = self.pixel_stretch.get()
            #Aplicamos estiramiento primero (strecht)
            if st > 1:
                res = self.apply_pixel_stretch(res, st)
            # Pixeleado
            small = cv2.resize(res, (max(1, w // ps), max(1, h // ps)), interpolation=cv2.INTER_NEAREST)
            res = cv2.resize(small, (w, h), interpolation=cv2.INTER_NEAREST)
            
            # Cuantización de Colores (Paleta)
            levels = self.color_levels.get()
            # --- COMPORTAMIENTO IDENTICO A CHAFA --color 0 ---
            if levels == 0:
                # Convertimos a gris y luego de vuelta a BGR para mantener los 3 canales
                gray = cv2.cvtColor(res, cv2.COLOR_BGR2GRAY)
                res = cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)
            # --- CUANTIZACIÓN NORMAL ---
            #if levels < 256 and levels > 0:
            elif levels > 0 and levels < 256:
                res = cv2.convertScaleAbs(res, alpha=1.1, beta=0)
                factor = 256 // levels
                res = (res // factor) * factor

            # aplicamos resplandor (glow) al final del bloque
            if self.active_glow.get():
                res = self.apply_glow(res, self.glow_intensity.get())
                
        # --- BLOQUE 4: PIXELEADO (ULTIMATE RETRO ENGINE INTEGRATION) ---
        if self.active_pixeleado.get():
            ps = max(1, self.pixel_size_pure.get())
            il = max(2, self.intensity_levels.get())
            
            # 1. Posterización (Cuantización de colores)
            # Usamos la lógica de tu script: factor = 256 // niveles
            factor = 256 // il
            res = (res // factor) * factor

            # 2. Pixelado (Downscale + Upscale)
            # Usamos INTER_LINEAR para el mini y NEAREST para el final como en tu script
            mini = cv2.resize(res, (max(1, w // ps), max(1, h // ps)), interpolation=cv2.INTER_LINEAR)
            res = cv2.resize(mini, (w, h), interpolation=cv2.INTER_NEAREST)

            # 3. Efecto de Rejilla (Grid)
            # Solo se aplica si el pixel es mayor a 3 para que sea visible
            if self.active_grid_pure.get() and ps > 3:
                # Multiplicamos por 0.7 para oscurecer las líneas de separación
                res[0::ps, :] = (res[0::ps, :].astype(np.float16) * 0.7).astype(np.uint8)
                res[:, 0::ps] = (res[:, 0::ps].astype(np.float16) * 0.7).astype(np.uint8)

            # 4. Efecto de Ruido (Estática)
            if self.active_noise_pure.get():
                # Generamos el ruido de 0 a 12 como en tu original
                noise = np.random.randint(0, 12, (h, w, 3), dtype='uint8')
                # Mezclamos al 96% la imagen y 4% el ruido
                res = cv2.addWeighted(res, 0.96, noise, 0.04, 0)
            
        # INVERSIÓN FINAL (Siempre al último para que afecte a todos los FX)
        if self.do_invert.get(): res = cv2.bitwise_not(res)
        return res

    def toggle_projection(self):
        self.proyectando = not self.proyectando
        self.btn_proj.configure(text=f"PROJECTION: {'ON' if self.proyectando else 'OFF'}", 
                               fg_color="#003300" if self.proyectando else COLOR_PELIGRO)
        if not self.proyectando: cv2.destroyAllWindows()

    def update_loop(self):
        if self.cap and self.cap.isOpened():
            now = time.time()
            if now - self.last_frame_time >= (1.0 / self.fps_limit.get()):
                ret, frame = self.cap.read()
                if not ret: self.cap.set(cv2.CAP_PROP_POS_FRAMES, 0); ret, frame = self.cap.read()
                if ret:
                    self.stored_frame = self.apply_effects_chain(frame)
                    self.last_frame_time = now
            if self.stored_frame is not None:
                img_pil = Image.fromarray(cv2.cvtColor(self.stored_frame, cv2.COLOR_BGR2RGB))
                self.video_lbl.configure(image=ctk.CTkImage(img_pil, size=(800, 450)), text="")
                if self.proyectando: cv2.imshow("SCRBJ_LIVE_OUTPUT", self.stored_frame)
        self.after(15, self.update_loop)

    def toggle_fx_window(self, key):
        active = {"SUPERFICIE": self.active_liquido, "ABERRACION": self.active_mosaico, "PIXELEADO": self.active_pixeleado}[key]
        if active.get():
            if not self.fx_windows[key]: self.open_fx_ui(key)
        else:
            if self.fx_windows[key]: self.fx_windows[key].destroy(); self.fx_windows[key] = None

    def close_fx_x(self, key):
        v = {"SUPERFICIE": self.active_liquido, "ABERRACION": self.active_mosaico, "PIXELEADO": self.active_pixeleado}[key]
        v.set(False); self.fx_windows[key].destroy(); self.fx_windows[key] = None

    def load_video(self):
        p = ctk.filedialog.askopenfilename()
        if p: self.cap = cv2.VideoCapture(p)

    def open_camera(self): self.cap = cv2.VideoCapture(0)

    def on_closing(self):
        if self.cap: self.cap.release()
        cv2.destroyAllWindows(); self.destroy(); sys.exit()

# ======================================================
# PUNTO DE ENTRADA
# ======================================================
if __name__ == "__main__":
    # 0. CARGAR FUENTE ANTES QUE NADA
    load_custom_font()
    # 1. EJECUTAR RITUAL
    run_boot_sequence()
    # 2. INICIAR ESTACIÓN
    FeanorVFXStation().mainloop()