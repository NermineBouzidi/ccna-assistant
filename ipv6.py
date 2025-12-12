import tkinter as tk
from tkinter import messagebox, scrolledtext
import ipaddress
import json
import os
from datetime import datetime

class IPv6ToolApp:
    def __init__(self, root):
        self.root = root
        self.root.title("IPv6 Compression Tool")
        self.root.geometry("900x650")
        self.root.resizable(True, True)
        
        # Palette de couleurs moderne
        self.colors = {
            'primary': '#D0BB95',
            'primary_dark': '#B8A177',
            'secondary': '#5D6D7E',
            'accent': '#3498DB',
            'accent_light': '#5DADE2',
            'background': '#F4F6F7',
            'surface': '#FFFFFF',
            'text': '#2C3E50',
            'text_light': '#7F8C8D',
            'success': '#27AE60',
            'danger': '#E74C3C',
            'warning': '#F39C12',
        }
        
        # Store image references
        self.logo1_img = None
        self.logo2_img = None
        
        # Historique des opérations
        self.history = []
        self.history_file = "ipv6_history.json"
        
        # Configurer le style
        self.root.configure(bg=self.colors['background'])
        
        # Charger l'historique existant
        self.load_history()
        
        # UI Layout
        self._setup_ui()

    def _setup_ui(self):
        # Main container
        main_container = tk.Frame(self.root, bg=self.colors['background'])
        main_container.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        # ========== TOP HEADER WITH GROUP NAMES AND LOGOS ==========
        top_header = tk.Frame(main_container, bg=self.colors['background'])
        top_header.pack(fill=tk.X, pady=(0, 10))
        
        # Left side - Group Names
        group_frame = tk.Frame(top_header, bg=self.colors['background'])
        group_frame.pack(side=tk.LEFT, anchor=tk.NW)
        
        tk.Label(group_frame, text="Project Team:", 
                font=("Segoe UI", 9, "bold"), 
                bg=self.colors['background'], 
                fg=self.colors['secondary']).pack(anchor=tk.W)
        
        tk.Label(group_frame, text="Nourhen Khelifi, Youssef Ben Rhaiem, Nermine Bouzidi", 
                font=("Segoe UI", 8), 
                bg=self.colors['background'], 
                fg=self.colors['text']).pack(anchor=tk.W)
        
        # Right side - Logos
        logo_frame = tk.Frame(top_header, bg=self.colors['background'])
        logo_frame.pack(side=tk.RIGHT, anchor=tk.NE)
        
        # First logo - Try PIL first, fallback to tkinter
        try:
            # Try to import and use PIL (works with Python 3)
            from PIL import Image, ImageTk
            logo1_pil = Image.open("logo1.png")
            logo1_pil = logo1_pil.resize((80, 40), Image.Resampling.LANCZOS if hasattr(Image, 'Resampling') else Image.LANCZOS)
            self.logo1_img = ImageTk.PhotoImage(logo1_pil)
            
            logo1_label = tk.Label(logo_frame, image=self.logo1_img, 
                                  bg=self.colors['background'], 
                                  relief=tk.RAISED, bd=1)
            logo1_label.pack(side=tk.LEFT, padx=(0, 5))
        except:
            # Fallback to tkinter's PhotoImage (works with Python 2 & 3)
            try:
                self.logo1_img = tk.PhotoImage(file="logo1.png")
                logo1_label = tk.Label(logo_frame, image=self.logo1_img, 
                                      bg=self.colors['background'], 
                                      relief=tk.RAISED, bd=1)
                logo1_label.pack(side=tk.LEFT, padx=(0, 5))
            except:
                # Final fallback to placeholder
                logo1_frame = tk.Frame(logo_frame, bg=self.colors['primary'], 
                                      width=80, height=40, relief=tk.RAISED, bd=1)
                logo1_frame.pack(side=tk.LEFT, padx=(0, 5))
                logo1_frame.pack_propagate(False)
                tk.Label(logo1_frame, text="LOGO 1", 
                        font=("Arial", 7, "bold"), 
                        bg=self.colors['primary'], 
                        fg=self.colors['text'],
                        justify=tk.CENTER).pack(expand=True)
        
        # Second logo
        try:
            from PIL import Image, ImageTk
            logo2_pil = Image.open("logo2.png")
            logo2_pil = logo2_pil.resize((80, 40), Image.Resampling.LANCZOS if hasattr(Image, 'Resampling') else Image.LANCZOS)
            self.logo2_img = ImageTk.PhotoImage(logo2_pil)
            
            logo2_label = tk.Label(logo_frame, image=self.logo2_img, 
                                  bg=self.colors['background'], 
                                  relief=tk.RAISED, bd=1)
            logo2_label.pack(side=tk.LEFT)
        except:
            try:
                self.logo2_img = tk.PhotoImage(file="logo2.png")
                logo2_label = tk.Label(logo_frame, image=self.logo2_img, 
                                      bg=self.colors['background'], 
                                      relief=tk.RAISED, bd=1)
                logo2_label.pack(side=tk.LEFT)
            except:
                logo2_frame = tk.Frame(logo_frame, bg=self.colors['accent_light'], 
                                      width=80, height=40, relief=tk.RAISED, bd=1)
                logo2_frame.pack(side=tk.LEFT)
                logo2_frame.pack_propagate(False)
                tk.Label(logo2_frame, text="LOGO 2", 
                        font=("Arial", 7, "bold"), 
                        bg=self.colors['accent_light'], 
                        fg="white",
                        justify=tk.CENTER).pack(expand=True)
        
        # ... (REST OF THE CODE REMAINS EXACTLY THE SAME - everything after the logos section stays unchanged)
        # ========== MAIN HEADER WITH TITLE ==========
        header_frame = tk.Frame(main_container, bg=self.colors['background'])
        header_frame.pack(fill=tk.X, pady=(5, 15))
        
        # Logo/Icon
        logo_frame = tk.Frame(header_frame, bg=self.colors['primary'], width=40, height=40)
        logo_frame.pack(side=tk.LEFT, padx=(0, 15))
        logo_frame.pack_propagate(False)
        tk.Label(logo_frame, text="IPv6", font=("Arial", 10, "bold"), 
                bg=self.colors['primary'], fg=self.colors['text']).pack(expand=True)
        
        # Titre et sous-titre
        title_frame = tk.Frame(header_frame, bg=self.colors['background'])
        title_frame.pack(side=tk.LEFT, fill=tk.Y)
        
        tk.Label(title_frame, text="IPv6 Compression Tool", 
                font=("Segoe UI", 18, "bold"), 
                bg=self.colors['background'], fg=self.colors['text']).pack(anchor="w")
        
        tk.Label(title_frame, text="Compress and decompress IPv6 addresses with ease", 
                font=("Segoe UI", 10), 
                bg=self.colors['background'], fg=self.colors['text_light']).pack(anchor="w")
        
        # ========== MAIN CONTENT ==========
        content_frame = tk.Frame(main_container, bg=self.colors['background'])
        content_frame.pack(fill=tk.BOTH, expand=True)
        
        # Panneau gauche - Outil principal
        left_panel = tk.Frame(content_frame, bg=self.colors['background'])
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 15))
        
        # Panneau droit - Historique
        right_panel = tk.Frame(content_frame, bg=self.colors['background'], width=320)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH)
        right_panel.pack_propagate(False)
        
        # ========== OUTIL PRINCIPAL ==========
        tool_card = tk.Frame(left_panel, bg=self.colors['surface'], 
                            relief=tk.RAISED, bd=2)
        tool_card.pack(fill=tk.BOTH, expand=True)
        
        # Section d'entrée
        input_section = tk.Frame(tool_card, bg=self.colors['surface'], padx=20, pady=15)
        input_section.pack(fill=tk.X)
        
        tk.Label(input_section, text="Enter IPv6 Address", 
                font=("Segoe UI", 12, "bold"), 
                bg=self.colors['surface'], fg=self.colors['text']).pack(anchor="w", pady=(0, 10))
        
        # Champ de saisie avec style moderne
        input_container = tk.Frame(input_section, bg=self.colors['surface'])
        input_container.pack(fill=tk.X)
        
        self.ip_entry = tk.Entry(input_container, 
                                font=("Consolas", 11),
                                bd=2, relief=tk.SOLID,
                                bg=self.colors['background'],
                                fg=self.colors['text'])
        self.ip_entry.pack(fill=tk.X, pady=5)
        self.ip_entry.bind("<Return>", lambda e: self.compress_ipv6())
        
        # Placeholder text
        tk.Label(input_container, text="e.g., 2001:0db8:85a3:0000:0000:8a2e:0370:7334",
                font=("Segoe UI", 8), 
                bg=self.colors['surface'], fg=self.colors['text_light']).pack(anchor="w")
        
        # Boutons d'action avec Load Examples button integrated
        button_frame = tk.Frame(input_section, bg=self.colors['surface'])
        button_frame.pack(fill=tk.X, pady=15)
        
        # Main action buttons
        btn_compress = tk.Button(button_frame, text="COMPRESS", 
                                font=("Segoe UI", 10, "bold"),
                                bg=self.colors['primary'],
                                fg=self.colors['text'],
                                relief=tk.RAISED,
                                bd=2,
                                padx=20,
                                pady=8,
                                command=self.compress_ipv6)
        btn_compress.pack(side=tk.LEFT, padx=(0, 10))
        
        btn_decompress = tk.Button(button_frame, text="DECOMPRESS", 
                                  font=("Segoe UI", 10, "bold"),
                                  bg=self.colors['accent_light'],
                                  fg="white",
                                  relief=tk.RAISED,
                                  bd=2,
                                  padx=20,
                                  pady=8,
                                  command=self.decompress_ipv6)
        btn_decompress.pack(side=tk.LEFT)
        
        # Load Examples button moved to the right side of action buttons
        btn_examples = tk.Button(button_frame, text="Load Examples",
                                font=("Segoe UI", 9),
                                bg=self.colors['warning'],
                                fg="white",
                                relief=tk.RAISED,
                                padx=15,
                                pady=8,
                                command=self.load_examples)
        btn_examples.pack(side=tk.RIGHT)
        
        # Séparateur
        separator = tk.Frame(tool_card, height=1, bg=self.colors['background'])
        separator.pack(fill=tk.X, pady=10)
        
        # Section de résultat
        result_section = tk.Frame(tool_card, bg=self.colors['surface'], padx=20, pady=15)
        result_section.pack(fill=tk.BOTH, expand=True)
        
        tk.Label(result_section, text="Result", 
                font=("Segoe UI", 12, "bold"), 
                bg=self.colors['surface'], fg=self.colors['text']).pack(anchor="w", pady=(0, 10))
        
        # Zone de résultat avec style amélioré
        result_container = tk.Frame(result_section, 
                                   bg=self.colors['background'],
                                   relief=tk.SUNKEN,
                                   bd=2)
        result_container.pack(fill=tk.X, pady=5)
        
        self.result_text = tk.Entry(result_container,
                                   font=("Consolas", 11, "bold"),
                                   bg=self.colors['background'],
                                   fg=self.colors['success'],
                                   bd=0,
                                   justify='center',
                                   state='readonly',
                                   readonlybackground=self.colors['background'])
        self.result_text.pack(fill=tk.X, padx=10, pady=8)
        
        # Info type d'adresse
        type_frame = tk.Frame(result_section, bg=self.colors['surface'])
        type_frame.pack(fill=tk.X, pady=(10, 0))
        
        tk.Label(type_frame, text="Address Type:", 
                font=("Segoe UI", 10, "bold"), 
                bg=self.colors['surface'], fg=self.colors['text_light']).pack(side=tk.LEFT)
        
        self.type_label = tk.Label(type_frame, text="N/A",
                                  font=("Segoe UI", 10, "bold"), 
                                  bg=self.colors['surface'], fg=self.colors['accent'])
        self.type_label.pack(side=tk.LEFT, padx=(5, 0))
        
        # ========== HISTORIQUE ==========
        history_card = tk.Frame(right_panel, bg=self.colors['surface'], 
                               relief=tk.RAISED, bd=2)
        history_card.pack(fill=tk.BOTH, expand=True)
        
        # En-tête historique
        history_header = tk.Frame(history_card, bg=self.colors['secondary'], height=45)
        history_header.pack(fill=tk.X)
        history_header.pack_propagate(False)
        
        tk.Label(history_header, text="OPERATION HISTORY", 
                font=("Segoe UI", 12, "bold"), 
                bg=self.colors['secondary'], fg="white").pack(expand=True)
        
        # Barre d'outils historique
        history_toolbar = tk.Frame(history_card, bg=self.colors['surface'])
        history_toolbar.pack(fill=tk.X, padx=15, pady=10)
        
        self.history_count = tk.Label(history_toolbar, text="0 operations",
                                     font=("Segoe UI", 9), 
                                     bg=self.colors['surface'], fg=self.colors['text_light'])
        self.history_count.pack(side=tk.LEFT)
        
        btn_clear = tk.Button(history_toolbar, text="Clear All",
                             font=("Segoe UI", 8),
                             bg=self.colors['danger'],
                             fg="white",
                             relief=tk.FLAT,
                             padx=10,
                             pady=3,
                             command=self.clear_history)
        btn_clear.pack(side=tk.RIGHT)
        
        # Zone d'affichage de l'historique
        history_container = tk.Frame(history_card, bg=self.colors['surface'])
        history_container.pack(fill=tk.BOTH, expand=True, padx=15, pady=(0, 15))
        
        self.history_display = scrolledtext.ScrolledText(
            history_container, 
            height=15,
            font=("Consolas", 9),
            wrap=tk.WORD,
            state='disabled',
            bg=self.colors['background'],
            fg=self.colors['text'],
            bd=1,
            relief=tk.SOLID
        )
        self.history_display.pack(fill=tk.BOTH, expand=True)

    def get_address_type(self, ip_obj):
        """Détermine le type d'adresse IPv6."""
        if ip_obj.is_loopback:
            return "Loopback"
        elif ip_obj.is_multicast:
            return "Multicast"
        elif ip_obj.is_link_local:
            return "Link-Local"
        elif ip_obj.is_global:
            return "Global Unicast"
        elif ip_obj.is_unspecified:
            return "Unspecified"
        elif ip_obj.is_site_local:
            return "Site-Local"
        else:
            return "Reserved/Other"

    def add_to_history(self, original, result, operation, ip_type):
        """Ajoute une opération à l'historique."""
        timestamp = datetime.now().strftime("%H:%M:%S")
        
        history_entry = {
            'timestamp': timestamp,
            'original': original,
            'result': result,
            'operation': operation,
            'type': ip_type
        }
        
        self.history.append(history_entry)
        
        # Limiter l'historique aux 30 dernières entrées
        if len(self.history) > 30:
            self.history = self.history[-30:]
        
        # Sauvegarder et mettre à jour l'affichage
        self.save_history()
        self.update_history_display()

    def update_history_display(self):
        """Met à jour l'affichage de l'historique avec un meilleur formatage."""
        self.history_display.config(state='normal')
        self.history_display.delete(1.0, tk.END)
        
        if not self.history:
            self.history_display.insert(tk.END, "No operations yet.\n\n")
            self.history_display.insert(tk.END, "Compress or decompress an IPv6 address\n")
            self.history_display.insert(tk.END, "to see the history here.")
        else:
            for i, entry in enumerate(reversed(self.history), 1):
                # Choisir la couleur selon l'opération
                if entry['operation'] == 'compress':
                    op_color = self.colors['primary']
                    op_symbol = "▶ "
                else:
                    op_color = self.colors['accent_light']
                    op_symbol = "◀ "
                
                # Formater l'entrée avec plus de style
                display_text = f"{op_symbol}[{entry['timestamp']}] "
                display_text += f"{entry['operation'].upper()}\n"
                
                # Appliquer les couleurs
                self.history_display.insert(tk.END, display_text)
                self.history_display.tag_add(f"op_{i}", f"end-{len(display_text)+1}c", "end-1c")
                self.history_display.tag_config(f"op_{i}", foreground=op_color, font=("Consolas", 9, "bold"))
                
                # Adresse originale
                self.history_display.insert(tk.END, f"  From: {entry['original'][:35]}")
                if len(entry['original']) > 35:
                    self.history_display.insert(tk.END, "...")
                self.history_display.insert(tk.END, "\n")
                
                # Résultat
                self.history_display.insert(tk.END, f"  To:   {entry['result'][:35]}")
                if len(entry['result']) > 35:
                    self.history_display.insert(tk.END, "...")
                self.history_display.insert(tk.END, "\n")
                
                # Type
                self.history_display.insert(tk.END, f"  Type: {entry['type']}\n")
                
                # Séparateur
                if i < len(self.history):
                    self.history_display.insert(tk.END, "-" * 40 + "\n\n")
                else:
                    self.history_display.insert(tk.END, "\n")
        
        self.history_display.config(state='disabled')
        self.history_count.config(text=f"{len(self.history)} operations")
        
        # Faire défiler vers le bas
        self.history_display.see(tk.END)

    def load_history(self):
        """Charge l'historique depuis le fichier."""
        if os.path.exists(self.history_file):
            try:
                with open(self.history_file, 'r') as f:
                    self.history = json.load(f)
            except:
                self.history = []
        else:
            self.history = []

    def save_history(self):
        """Sauvegarde l'historique dans un fichier."""
        try:
            with open(self.history_file, 'w') as f:
                json.dump(self.history, f, indent=2)
        except:
            pass

    def clear_history(self):
        """Efface l'historique."""
        if self.history:
            if messagebox.askyesno("Clear History", 
                                  "Are you sure you want to clear all history?"):
                self.history = []
                self.save_history()
                self.update_history_display()

    def load_examples(self):
        """Charge des exemples d'adresses IPv6."""
        examples = [
            "2001:0db8:85a3:0000:0000:8a2e:0370:7334",
            "fe80:0000:0000:0000:0202:b3ff:fe1e:8329",
            "2001:0db8:0000:0000:0000:8a2e:0370:7334",
            "::1",
            "ff02::1",
            "2001:db8::1",
            "1080::8:800:200C:417A"
        ]
        
        # Créer une fenêtre popup pour choisir un exemple
        popup = tk.Toplevel(self.root)
        popup.title("IPv6 Examples")
        popup.geometry("500x350")
        popup.configure(bg=self.colors['background'])
        popup.transient(self.root)
        popup.grab_set()
        
        # Centrer la popup
        popup.update_idletasks()
        x = self.root.winfo_x() + (self.root.winfo_width() // 2) - (500 // 2)
        y = self.root.winfo_y() + (self.root.winfo_height() // 2) - (350 // 2)
        popup.geometry(f"+{x}+{y}")
        
        tk.Label(popup, text="Select an IPv6 example:", 
                font=("Segoe UI", 12, "bold"), 
                bg=self.colors['background'], 
                fg=self.colors['text']).pack(pady=15)
        
        list_frame = tk.Frame(popup, bg=self.colors['background'])
        list_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        listbox = tk.Listbox(list_frame, 
                            font=("Consolas", 10),
                            bg=self.colors['surface'],
                            fg=self.colors['text'],
                            selectbackground=self.colors['primary'],
                            selectforeground=self.colors['text'],
                            bd=2,
                            relief=tk.SOLID)
        
        scrollbar = tk.Scrollbar(list_frame, orient="vertical")
        listbox.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=listbox.yview)
        
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        for example in examples:
            listbox.insert(tk.END, example)
        
        def select_example():
            selection = listbox.curselection()
            if selection:
                self.ip_entry.delete(0, tk.END)
                self.ip_entry.insert(0, listbox.get(selection[0]))
                popup.destroy()
        
        btn_frame = tk.Frame(popup, bg=self.colors['background'])
        btn_frame.pack(pady=15)
        
        tk.Button(btn_frame, text="Select", 
                 command=select_example,
                 bg=self.colors['primary'],
                 fg=self.colors['text'],
                 font=("Segoe UI", 9, "bold"),
                 padx=20,
                 pady=5).pack(side=tk.LEFT, padx=5)
        
        tk.Button(btn_frame, text="Cancel", 
                 command=popup.destroy,
                 bg=self.colors['text_light'],
                 fg="white",
                 font=("Segoe UI", 9),
                 padx=20,
                 pady=5).pack(side=tk.LEFT, padx=5)

    def process_ip(self, mode):
        """
        Gestionnaire principal.
        mode: 'compress' ou 'decompress'
        """
        address_str = self.ip_entry.get().strip()
        
        if not address_str:
            messagebox.showwarning("Input Required", 
                                 "Please enter an IPv6 address.")
            return

        try:
            # Parser l'adresse
            ip_obj = ipaddress.IPv6Address(address_str)
            
            # Déterminer le résultat selon le mode
            if mode == 'compress':
                result = ip_obj.compressed
                operation = "compress"
                result_color = self.colors['success']
            else:
                result = ip_obj.exploded
                operation = "decompress"
                result_color = self.colors['accent']

            # Mettre à jour l'UI
            self.result_text.config(state='normal')
            self.result_text.delete(0, tk.END)
            self.result_text.insert(0, result)
            self.result_text.config(fg=result_color)
            self.result_text.config(state='readonly')
            
            # Obtenir et afficher le type
            ip_type = self.get_address_type(ip_obj)
            self.type_label.config(text=ip_type, fg=self.colors['accent'])
            
            # Ajouter à l'historique
            self.add_to_history(address_str, result, operation, ip_type)

        except ValueError:
            messagebox.showerror("Invalid IPv6 Address", 
                               "The entered text is not a valid IPv6 address.\n\n"
                               "Valid IPv6 addresses must:\n"
                               "• Contain 8 groups of hexadecimal numbers\n"
                               "• Use only 0-9 and a-f/A-F\n"
                               "• Have at most one '::' for zero compression\n"
                               "• Each group can have 1-4 characters\n\n"
                               "Examples:\n"
                               "• 2001:0db8:0000:0000:0000:0000:0000:0001\n"
                               "• fe80::1\n"
                               "• ::1 (loopback)")
        except Exception as e:
            messagebox.showerror("Error", 
                               f"An unexpected error occurred:\n{str(e)}")

    def compress_ipv6(self):
        self.process_ip('compress')

    def decompress_ipv6(self):
        self.process_ip('decompress')

def main():
    root = tk.Tk()
    app = IPv6ToolApp(root)
    
    # Centrer la fenêtre
    root.update_idletasks()
    width = 900
    height = 650
    x = (root.winfo_screenwidth() // 2) - (width // 2)
    y = (root.winfo_screenheight() // 2) - (height // 2)
    root.geometry(f'{width}x{height}+{x}+{y}')
    
    root.mainloop()

if __name__ == "__main__":
    main()