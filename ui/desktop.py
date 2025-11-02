import sys
import os
from pathlib import Path
import tkinter as tk
from tkinter import ttk, messagebox, font
from threading import Thread

# Asegurar que el directorio raíz del proyecto esté en PYTHONPATH
PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


def create_agent_safely():
    try:
        from agent.groq_sql_agent_working import create_groq_sql_agent
        return create_groq_sql_agent(), None
    except Exception as e:
        err = f"{e}"
        try:
            import traceback
            traceback.print_exc()
        except Exception:
            pass
        messagebox.showerror("Error inicializando agente", err)
        return None, err


class DatabaseAgentApp(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("¿Qué información necesitas?")
        
        # Pantalla completa
        self.state('zoomed') if sys.platform == 'win32' else self.attributes('-zoomed', True)
        
        self.geometry("1400x900")
        self.minsize(800, 600)
        self.configure(bg="#1e1e2e")

        self.agent = None
        self.conversations = []  # Lista para almacenar conversaciones
        self.current_conversation_index = -1
        
        # Configurar estilo moderno
        self.style = ttk.Style()
        self.style.theme_use('clam')
        self._setup_modern_style()
        
        self._build_ui()
        self._init_agent_async()

    def _setup_modern_style(self):
        """Configurar estilo moderno con colores oscuros"""
        colors = {
            'bg': '#1e1e2e',
            'fg': '#cdd6f4',
            'select_bg': '#313244',
            'entry_bg': '#313244',
            'button_bg': '#89b4fa',
            'button_hover': '#74c7ec',
            'accent': '#a6e3a1'
        }
        
        self.style.configure('Modern.TFrame', background=colors['bg'])
        self.style.configure('Modern.TLabel', background=colors['bg'], foreground=colors['fg'])
        self.style.configure('Modern.TButton', background=colors['button_bg'])
        
    def _build_ui(self) -> None:
        """Construir la interfaz de usuario"""
        # Contenedor principal
        main_frame = ttk.Frame(self, style='Modern.TFrame', padding=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Header
        header_frame = ttk.Frame(main_frame, style='Modern.TFrame')
        header_frame.pack(fill=tk.X, pady=(0, 20))
        
        # Logo/ícono llamativo
        logo_frame = tk.Frame(header_frame, bg='#1e1e2e')
        logo_frame.pack(side=tk.LEFT, padx=(0, 15))
        
        logo_label = tk.Label(
            logo_frame,
            text="DB",
            font=('Segoe UI', 36, 'bold'),
            bg='#1e1e2e',
            fg='#89b4fa',
            relief=tk.RAISED,
            bd=2
        )
        logo_label.pack()
        
        title_label = tk.Label(
            header_frame,
            text="¿Qué información necesitas?",
            font=('Segoe UI', 24, 'bold'),
            bg='#1e1e2e',
            fg='#89b4fa'
        )
        title_label.pack(side=tk.LEFT)
        
        # Botones de acción (Limpiar, Copiar, Editar, Eliminar)
        actions_frame = tk.Frame(header_frame, bg='#1e1e2e')
        actions_frame.pack(side=tk.LEFT, padx=(30, 0))
        
        clear_btn = tk.Button(
            actions_frame,
            text="Limpiar",
            command=self.clear_chat,
            font=('Segoe UI', 9),
            bg='#45475a',
            fg='#cdd6f4',
            activebackground='#585b70',
            activeforeground='#cdd6f4',
            relief=tk.FLAT,
            cursor='hand2',
            padx=10,
            pady=5
        )
        clear_btn.pack(side=tk.LEFT, padx=(0, 5))
        
        copy_btn = tk.Button(
            actions_frame,
            text="Copiar",
            command=self.copy_chat,
            font=('Segoe UI', 9),
            bg='#45475a',
            fg='#cdd6f4',
            activebackground='#585b70',
            activeforeground='#cdd6f4',
            relief=tk.FLAT,
            cursor='hand2',
            padx=10,
            pady=5
        )
        copy_btn.pack(side=tk.LEFT, padx=(0, 5))
        
        edit_btn = tk.Button(
            actions_frame,
            text="Editar",
            command=self.edit_selected,
            font=('Segoe UI', 9),
            bg='#45475a',
            fg='#cdd6f4',
            activebackground='#585b70',
            activeforeground='#cdd6f4',
            relief=tk.FLAT,
            cursor='hand2',
            padx=10,
            pady=5
        )
        edit_btn.pack(side=tk.LEFT, padx=(0, 5))
        
        delete_btn = tk.Button(
            actions_frame,
            text="Eliminar",
            command=self.delete_selected,
            font=('Segoe UI', 9),
            bg='#e64553',
            fg='#cdd6f4',
            activebackground='#f38ba8',
            activeforeground='#cdd6f4',
            relief=tk.FLAT,
            cursor='hand2',
            padx=10,
            pady=5
        )
        delete_btn.pack(side=tk.LEFT)
        
        self.status_var = tk.StringVar(value="Inicializando agente...")
        status_label = tk.Label(
            header_frame,
            textvariable=self.status_var,
            font=('Segoe UI', 10),
            bg='#1e1e2e',
            fg='#a6e3a1'
        )
        status_label.pack(side=tk.RIGHT, padx=(20, 0))
        
        # Chat area
        chat_frame = ttk.LabelFrame(
            main_frame,
            text="Conversacion",
            style='Modern.TFrame'
        )
        chat_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 15))
        
        self.output = tk.Text(
            chat_frame,
            wrap=tk.WORD,
            font=('Consolas', 10),
            bg='#313244',
            fg='#cdd6f4',
            insertbackground='#89b4fa',
            selectbackground='#45475a',
            selectforeground='#cdd6f4',
            relief=tk.FLAT,
            padx=15,
            pady=15
        )
        self.output.pack(fill=tk.BOTH, expand=True)
        
        # Input area
        input_frame = ttk.Frame(main_frame, style='Modern.TFrame')
        input_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.input_var = tk.StringVar()
        
        # Entry con estilo moderno
        self.input_entry = tk.Entry(
            input_frame,
            textvariable=self.input_var,
            font=('Segoe UI', 11),
            bg='#313244',
            fg='#cdd6f4',
            insertbackground='#89b4fa',
            relief=tk.FLAT,
            highlightthickness=1,
            highlightbackground='#45475a',
            highlightcolor='#89b4fa'
        )
        self.input_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=8, padx=(0, 10))
        self.input_entry.bind("<Return>", lambda _: self.on_ask())
        self.input_entry.focus()
        
        # Botón moderno
        ask_btn = tk.Button(
            input_frame,
            text="Enviar",
            command=self.on_ask,
            font=('Segoe UI', 11, 'bold'),
            bg='#89b4fa',
            fg='#1e1e2e',
            activebackground='#74c7ec',
            activeforeground='#1e1e2e',
            relief=tk.FLAT,
            cursor='hand2',
            padx=20,
            pady=8
        )
        ask_btn.pack(side=tk.LEFT)
        
        # Ejemplos
        examples_frame = tk.Frame(main_frame, bg='#1e1e2e')
        examples_frame.pack(fill=tk.X)
        
        examples_text = "Ejemplos: '¿Cuantos usuarios hay?' | 'Muestrame los 5 productos mas caros' | 'Lista empleados de ventas'"
        examples_label = tk.Label(
            examples_frame,
            text=examples_text,
            font=('Segoe UI', 9, 'italic'),
            bg='#1e1e2e',
            fg='#6c7086',
            wraplength=950
        )
        examples_label.pack()
        
    def _init_agent_async(self) -> None:
        def worker():
            agent, error = create_agent_safely()
            self.agent = agent
            if self.agent:
                current_model = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")
                self.status_var.set(f"Agente listo - Modelo: {current_model}")
            else:
                msg = "Agente no disponible"
                if error:
                    msg = f"{msg} - {error}"
                self.status_var.set(msg)
        
        Thread(target=worker, daemon=True).start()
    
    def on_ask(self) -> None:
        question = self.input_var.get().strip()
        if not question:
            return
        if not self.agent:
            messagebox.showwarning("Agente no listo", "El agente aún se está inicializando...")
            return
        
        self.status_var.set("Procesando consulta...")
        self._run_query_async(question)
    
    def _run_query_async(self, question: str) -> None:
        def worker():
            try:
                answer = self.agent.run(question)
                sql_query = self.agent.get_last_sql_query() if hasattr(self.agent, 'get_last_sql_query') else None
            except Exception as e:
                error_str = str(e)
                
                # Manejo especial para errores de Groq
                if "Rate limit" in error_str or "rate limit" in error_str:
                    # Intentar fallback automático de modelo y reintentar una vez
                    current_model = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")
                    fallback_models = [
                        "llama-3.1-8b-versatile",
                        "llama-3.1-70b-versatile",
                        "llama-3.3-70b-versatile",
                    ]
                    # Mantener orden pero probar modelos distintos al actual
                    tried_models = [m for m in fallback_models if m != current_model]
                    retried = False
                    for alt in tried_models:
                        try:
                            os.environ["GROQ_MODEL"] = alt
                            new_agent, init_err = create_agent_safely()
                            if new_agent:
                                self.agent = new_agent
                                answer = self.agent.run(question)
                                sql_query = self.agent.get_last_sql_query() if hasattr(self.agent, 'get_last_sql_query') else None
                                answer = f"Modelo cambiado temporalmente a {alt} por límite de tasa.\n\n" + str(answer)
                                retried = True
                                break
                        except Exception:
                            continue
                    if not retried:
                        answer = """Limite de tasa alcanzado

Se ha alcanzado el limite de tokens por dia (TPD) en tu cuenta de Groq.

Soluciones:
   • Espera 24 horas para que se reinicie el contador
   • Verifica tu plan en https://console.groq.com
   • Considera usar un modelo diferente en tu archivo .env
"""
                        sql_query = None
                else:
                    answer = f"Error: {error_str[:300]}"
                    sql_query = None
            
            self.after(0, lambda: self._append_answer(question, answer, sql_query))
        
        Thread(target=worker, daemon=True).start()
    
    def _format_table_output(self, text: str) -> str:
        """Formatear salida en formato de tabla moderna"""
        lines = text.strip().split('\n')
        
        # Detectar si parece una tabla
        is_table = any('|' in line for line in lines[:5]) or any('\t' in line for line in lines[:5])
        
        if not is_table:
            return text
        
        # Extraer filas y colocar en formato limpio
        formatted_lines = []
        for line in lines:
            if line.strip():
                # Limpiar caracteres especiales
                clean_line = line.replace('│', '|').replace('┃', '|').replace('━', '-')
                
                # Si tiene pipes, es una tabla
                if '|' in clean_line:
                    parts = [p.strip() for p in clean_line.split('|') if p.strip()]
                    formatted = ' │ '.join(parts)
                    formatted_lines.append(formatted)
                else:
                    formatted_lines.append(clean_line)
        
        return '\n'.join(formatted_lines)
    
    def _append_answer(self, question: str, answer: str, sql_query: str = None) -> None:
        # Almacenar conversación
        conversation = {
            'question': question,
            'answer': answer,
            'sql_query': sql_query,
            'start_index': self.output.index(tk.END)
        }
        
        # Insertar pregunta del usuario
        self.output.insert(tk.END, "Tu: ", "user_tag")
        self.output.insert(tk.END, f"{question}\n\n", "user_text")
        
        # Mostrar consulta SQL si está disponible
        if sql_query:
            self.output.insert(tk.END, "Consulta SQL ejecutada:\n", "sql_tag")
            self.output.insert(tk.END, f"```sql\n{sql_query}\n```\n\n", "sql_text")
        
        # Formatear respuesta si es tabla
        formatted_answer = self._format_table_output(answer)
        
        # Insertar respuesta del agente con formato mejorado
        self.output.insert(tk.END, "Respuesta:\n", "agent_tag")
        self.output.insert(tk.END, f"{formatted_answer}\n\n", "agent_text")
        self.output.insert(tk.END, "─" * 80 + "\n\n", "separator")
        
        # Guardar índice final de la conversación
        conversation['end_index'] = self.output.index(tk.END)
        self.conversations.append(conversation)
        self.current_conversation_index = len(self.conversations) - 1
        
        # Configurar colores por tags
        self.output.tag_config("user_tag", foreground="#89b4fa", font=('Segoe UI', 10, 'bold'))
        self.output.tag_config("user_text", foreground="#cdd6f4", font=('Segoe UI', 10))
        self.output.tag_config("sql_tag", foreground="#f9e2af", font=('Segoe UI', 10, 'bold'))
        self.output.tag_config("sql_text", foreground="#fab387", font=('Consolas', 10))
        self.output.tag_config("agent_tag", foreground="#a6e3a1", font=('Segoe UI', 10, 'bold'))
        self.output.tag_config("agent_text", foreground="#bac2de", font=('Consolas', 10))
        self.output.tag_config("separator", foreground="#45475a", font=('Consolas', 9))
        
        self.output.see(tk.END)
        self.input_var.set("")
        self.status_var.set("Listo - Escribe otra pregunta")
    
    def clear_chat(self) -> None:
        """Limpiar el área de conversación"""
        self.output.delete('1.0', tk.END)
        self.conversations.clear()
        self.current_conversation_index = -1
        messagebox.showinfo("Limpiado", "La conversación ha sido limpiada")
    
    def copy_chat(self) -> None:
        """Copiar todo el contenido del chat al portapapeles"""
        try:
            content = self.output.get('1.0', tk.END)
            if content.strip():
                self.clipboard_clear()
                self.clipboard_append(content)
                messagebox.showinfo("Copiado", "Conversación copiada al portapapeles")
            else:
                messagebox.showwarning("Vacío", "No hay contenido para copiar")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo copiar: {e}")
    
    def edit_selected(self) -> None:
        """Editar la conversación seleccionada"""
        if not self.conversations:
            messagebox.showwarning("Sin conversaciones", "No hay conversaciones para editar")
            return
        
        # Crear ventana de edición
        edit_window = tk.Toplevel(self)
        edit_window.title("Editar Conversación")
        edit_window.geometry("600x400")
        edit_window.configure(bg='#1e1e2e')
        edit_window.transient(self)
        edit_window.grab_set()
        
        # Centrar la ventana
        edit_window.geometry("+%d+%d" % (self.winfo_rootx() + 50, self.winfo_rooty() + 50))
        
        # Frame principal
        main_frame = tk.Frame(edit_window, bg='#1e1e2e', padx=20, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Seleccionar conversación
        tk.Label(main_frame, text="Seleccionar conversación:", 
                font=('Segoe UI', 12, 'bold'), bg='#1e1e2e', fg='#cdd6f4').pack(anchor=tk.W)
        
        conversation_var = tk.StringVar()
        conversation_listbox = tk.Listbox(main_frame, 
                                        font=('Consolas', 10),
                                        bg='#313244', fg='#cdd6f4',
                                        selectbackground='#45475a',
                                        height=8)
        conversation_listbox.pack(fill=tk.BOTH, expand=True, pady=(5, 10))
        
        # Llenar lista de conversaciones
        for i, conv in enumerate(self.conversations):
            preview = conv['question'][:50] + "..." if len(conv['question']) > 50 else conv['question']
            conversation_listbox.insert(tk.END, f"{i+1}. {preview}")
        
        # Campos de edición
        tk.Label(main_frame, text="Pregunta:", 
                font=('Segoe UI', 10, 'bold'), bg='#1e1e2e', fg='#cdd6f4').pack(anchor=tk.W, pady=(10, 5))
        
        question_entry = tk.Entry(main_frame, 
                                font=('Segoe UI', 10),
                                bg='#313244', fg='#cdd6f4',
                                insertbackground='#89b4fa',
                                relief=tk.FLAT)
        question_entry.pack(fill=tk.X, pady=(0, 10))
        
        tk.Label(main_frame, text="Respuesta:", 
                font=('Segoe UI', 10, 'bold'), bg='#1e1e2e', fg='#cdd6f4').pack(anchor=tk.W)
        
        answer_text = tk.Text(main_frame, 
                            font=('Consolas', 10),
                            bg='#313244', fg='#cdd6f4',
                            insertbackground='#89b4fa',
                            height=6, relief=tk.FLAT)
        answer_text.pack(fill=tk.BOTH, expand=True, pady=(5, 10))
        
        # Función para cargar conversación seleccionada
        def load_conversation(event=None):
            selection = conversation_listbox.curselection()
            if selection:
                index = selection[0]
                conv = self.conversations[index]
                question_entry.delete(0, tk.END)
                question_entry.insert(0, conv['question'])
                answer_text.delete('1.0', tk.END)
                answer_text.insert('1.0', conv['answer'])
        
        conversation_listbox.bind('<<ListboxSelect>>', load_conversation)
        
        # Botones
        button_frame = tk.Frame(main_frame, bg='#1e1e2e')
        button_frame.pack(fill=tk.X, pady=(10, 0))
        
        def save_changes():
            selection = conversation_listbox.curselection()
            if not selection:
                messagebox.showwarning("Sin selección", "Selecciona una conversación para editar")
                return
            
            index = selection[0]
            new_question = question_entry.get().strip()
            new_answer = answer_text.get('1.0', tk.END).strip()
            
            if not new_question or not new_answer:
                messagebox.showwarning("Campos vacíos", "La pregunta y respuesta no pueden estar vacías")
                return
            
            # Actualizar conversación
            self.conversations[index]['question'] = new_question
            self.conversations[index]['answer'] = new_answer
            
            # Reconstruir el chat
            self._rebuild_chat()
            edit_window.destroy()
            messagebox.showinfo("Guardado", "Conversación actualizada correctamente")
        
        save_btn = tk.Button(button_frame, text="Guardar", command=save_changes,
                           font=('Segoe UI', 10, 'bold'),
                           bg='#89b4fa', fg='#1e1e2e',
                           relief=tk.FLAT, padx=20, pady=5)
        save_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        cancel_btn = tk.Button(button_frame, text="Cancelar", command=edit_window.destroy,
                             font=('Segoe UI', 10),
                             bg='#45475a', fg='#cdd6f4',
                             relief=tk.FLAT, padx=20, pady=5)
        cancel_btn.pack(side=tk.LEFT)
    
    def delete_selected(self) -> None:
        """Eliminar conversación seleccionada"""
        if not self.conversations:
            messagebox.showwarning("Sin conversaciones", "No hay conversaciones para eliminar")
            return
        
        # Crear ventana de selección
        delete_window = tk.Toplevel(self)
        delete_window.title("Eliminar Conversación")
        delete_window.geometry("500x300")
        delete_window.configure(bg='#1e1e2e')
        delete_window.transient(self)
        delete_window.grab_set()
        
        # Centrar la ventana
        delete_window.geometry("+%d+%d" % (self.winfo_rootx() + 100, self.winfo_rooty() + 100))
        
        # Frame principal
        main_frame = tk.Frame(delete_window, bg='#1e1e2e', padx=20, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        tk.Label(main_frame, text="Seleccionar conversación a eliminar:", 
                font=('Segoe UI', 12, 'bold'), bg='#1e1e2e', fg='#cdd6f4').pack(anchor=tk.W)
        
        conversation_listbox = tk.Listbox(main_frame, 
                                        font=('Consolas', 10),
                                        bg='#313244', fg='#cdd6f4',
                                        selectbackground='#e64553',
                                        height=8)
        conversation_listbox.pack(fill=tk.BOTH, expand=True, pady=(10, 20))
        
        # Llenar lista de conversaciones
        for i, conv in enumerate(self.conversations):
            preview = conv['question'][:60] + "..." if len(conv['question']) > 60 else conv['question']
            conversation_listbox.insert(tk.END, f"{i+1}. {preview}")
        
        # Botones
        button_frame = tk.Frame(main_frame, bg='#1e1e2e')
        button_frame.pack(fill=tk.X)
        
        def delete_conversation():
            selection = conversation_listbox.curselection()
            if not selection:
                messagebox.showwarning("Sin selección", "Selecciona una conversación para eliminar")
                return
            
            index = selection[0]
            conv = self.conversations[index]
            
            # Confirmar eliminación
            result = messagebox.askyesno("Confirmar eliminación", 
                                       f"¿Estás seguro de que quieres eliminar esta conversación?\n\nPregunta: {conv['question'][:50]}...")
            
            if result:
                # Eliminar conversación
                del self.conversations[index]
                
                # Reconstruir el chat
                self._rebuild_chat()
                delete_window.destroy()
                messagebox.showinfo("Eliminado", "Conversación eliminada correctamente")
        
        delete_btn = tk.Button(button_frame, text="Eliminar", command=delete_conversation,
                             font=('Segoe UI', 10, 'bold'),
                             bg='#e64553', fg='#cdd6f4',
                             relief=tk.FLAT, padx=20, pady=5)
        delete_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        cancel_btn = tk.Button(button_frame, text="Cancelar", command=delete_window.destroy,
                             font=('Segoe UI', 10),
                             bg='#45475a', fg='#cdd6f4',
                             relief=tk.FLAT, padx=20, pady=5)
        cancel_btn.pack(side=tk.LEFT)
    
    def _rebuild_chat(self) -> None:
        """Reconstruir el chat con las conversaciones actuales"""
        self.output.delete('1.0', tk.END)
        
        for conv in self.conversations:
            self._append_answer(conv['question'], conv['answer'], conv['sql_query'])
    


if __name__ == "__main__":
    app = DatabaseAgentApp()
    app.mainloop()
