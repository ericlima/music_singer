import tkinter as tk
from tkinter import font
import sys
from tkinter import filedialog

class LyricsPrompter:
    def __init__(self, root):
        self.root = root
        self.root.title("Lyrics Prompter")
        self.root.attributes('-fullscreen', True)
        self.root.configure(bg='black')
        
        self.canvas = tk.Canvas(root, bg='black', highlightthickness=0)
        self.canvas.pack(fill='both', expand=True)
        
        # Ensure geometry is updated
        self.root.update_idletasks()
        self.width = self.root.winfo_width()
        self.height = self.root.winfo_height()
        
        self.lyrics = []
        
        # Load lyrics from file
        file_path = None
        if len(sys.argv) > 1:
            file_path = sys.argv[1]
        else:
            file_path = filedialog.askopenfilename(
                parent=self.root,
                title="Selecione o arquivo da letra (.txt)",
                filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
            )
            
        if file_path:
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    for line in f.readlines():
                        line = line.strip()
                        if line:
                            parts = line.split('|')
                            text = parts[0].strip()
                            speed = float(parts[1]) if len(parts) > 1 else 0.1
                            duration_ms = int(parts[2]) if len(parts) > 2 else 3000
                            self.lyrics.append({
                                "text": text,
                                "speed": speed,
                                "duration_ms": duration_ms
                            })
            except Exception as e:
                print(f"Erro ao ler o arquivo: {e}")
                
        # Fallback se vazio
        if not self.lyrics:
            self.lyrics = [
                {"text": "Nenhuma letra carregada.", "speed": 0.1, "duration_ms": 3000},
                {"text": "Aperte ESC para sair.", "speed": 0.1, "duration_ms": 3000}
            ]
        
        self.current_line = 0
        self.scroll_offset = 0.0
        self.autoplay_job = None
        self.is_autoplay = False
        
        # Define fonts. The large font aims to fill ~20% vertically.
        # size calculation: 20% of screen height is self.height * 0.2
        large_size = int(self.height * 0.08) # Using 15% to be safe and leave room for margins
        small_size = int(self.height * 0.05)
        
        self.font_large = font.Font(family="Arial", size=large_size, weight="bold")
        self.font_small = font.Font(family="Arial", size=small_size)
        
        # Keep distance between lines matching the large size proportion
        self.line_spacing = int(self.height * 0.3)
        
        self.items = []
        for i, line_data in enumerate(self.lyrics):
            item = self.canvas.create_text(
                self.width // 2,
                self.height // 2 + i * self.line_spacing,
                text=line_data["text"],
                fill="white",
                font=self.font_small,
                justify="center",
                anchor="center",
                width=int(self.width * 0.9)
            )
            self.items.append(item)
            
        self.root.bind("<Escape>", lambda e: self.root.quit())
        self.root.bind("<space>", lambda e: self.next_line_manual())
        self.root.bind("<Return>", lambda e: self.next_line_manual())
        self.root.bind("<Right>", lambda e: self.next_line_manual())
        self.root.bind("<Down>", lambda e: self.next_line_manual())
        self.root.bind("<Left>", lambda e: self.prev_line_manual())
        self.root.bind("<Up>", lambda e: self.prev_line_manual())
        self.root.bind("p", lambda e: self.toggle_autoplay()) # P para Autoplay
        
        self.update_styles()
        self.animate()

    def toggle_autoplay(self):
        self.is_autoplay = not self.is_autoplay
        if self.is_autoplay:
            self.schedule_next_autoplay()
        else:
            if self.autoplay_job:
                self.root.after_cancel(self.autoplay_job)
                self.autoplay_job = None

    def schedule_next_autoplay(self):
        if self.autoplay_job:
            self.root.after_cancel(self.autoplay_job)
        
        if self.current_line < len(self.lyrics):
            duration = self.lyrics[self.current_line].get("duration_ms", 3000)
            self.autoplay_job = self.root.after(duration, self.auto_next_line)

    def auto_next_line(self):
        if self.current_line < len(self.lyrics) - 1:
            self.current_line += 1
            self.update_styles()
            if self.is_autoplay:
                self.schedule_next_autoplay()

    def next_line_manual(self):
        # Prevent double-skipping if user takes over manual control safely
        if self.is_autoplay:
            self.is_autoplay = False
            if self.autoplay_job:
                self.root.after_cancel(self.autoplay_job)
                
        if self.current_line < len(self.lyrics) - 1:
            self.current_line += 1
            self.update_styles()

    def prev_line_manual(self):
        if self.is_autoplay:
            self.is_autoplay = False
            if self.autoplay_job:
                self.root.after_cancel(self.autoplay_job)
                
        if self.current_line > 0:
            self.current_line -= 1
            self.update_styles()
            
    def update_styles(self):
        # A cor que já foi cantada fica "dois tons abaixo, quase transparente" (cinza bem escuro).
        # A que vai ser cantada a seguir pode ser cinza médio para ajudar a leitura,
        # ou branco a central para destacar.
        for i, item in enumerate(self.items):
            if i < self.current_line:
                self.canvas.itemconfig(item, fill="#222222", font=self.font_small)
            elif i == self.current_line:
                self.canvas.itemconfig(item, fill="#FFFFFF", font=self.font_large)
            else:
                self.canvas.itemconfig(item, fill="#AAAAAA", font=self.font_small)
                
    def animate(self):
        # Animating the scroll smooth based on current line speed
        target_offset = self.current_line * self.line_spacing
        
        current_speed = self.lyrics[self.current_line].get("speed", 0.1)
        self.scroll_offset += (target_offset - self.scroll_offset) * current_speed
        
        # Stop precise updating if close enough
        if abs(target_offset - self.scroll_offset) < 0.5:
            self.scroll_offset = target_offset
            
        center_y = self.height // 2
        
        for i, item in enumerate(self.items):
            y = center_y + i * self.line_spacing - self.scroll_offset
            self.canvas.coords(item, self.width // 2, y)
            
        self.root.after(16, self.animate) # ~60fps target

if __name__ == "__main__":
    root = tk.Tk()
    app = LyricsPrompter(root)
    root.mainloop()
