# ui/data_manager_window.py
"""
Ventana para gestionar datos de la base de datos con operaciones CRUD.
"""

import tkinter as tk
from tkinter import ttk, messagebox
import sys
from pathlib import Path

# Asegurar que el directorio raíz del proyecto esté en PYTHONPATH
PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from tools.database_crud import (
    get_all_tables,
    get_table_structure,
    get_table_data,
    insert_record,
    update_record,
    delete_record,
    get_primary_key_column
)


class DataManagerWindow(tk.Toplevel):
    """Ventana para gestionar datos de la base de datos."""
    
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Gestor de Datos de Base de Datos")
        self.geometry("1200x700")
        self.configure(bg='#1e1e2e')
        
        # Variables
        self.current_table = None
        self.table_data = []
        self.table_columns = []
        self.table_structure = []
        self.primary_key = None
        
        # Configurar estilo
        self.style = ttk.Style()
        self.style.theme_use('clam')
        self._setup_style()
        
        self._build_ui()
        self._load_tables()
    
    def _setup_style(self):
        """Configurar estilo moderno"""
        self.style.configure('Modern.TFrame', background='#1e1e2e')
        self.style.configure('Modern.TLabel', background='#1e1e2e', foreground='#cdd6f4')
        self.style.configure('Modern.TButton', background='#89b4fa', foreground='#1e1e2e')
        
    def _build_ui(self):
        """Construir la interfaz de usuario"""
        # Frame principal
        main_frame = ttk.Frame(self, style='Modern.TFrame', padding=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Header
        header_frame = tk.Frame(main_frame, bg='#1e1e2e')
        header_frame.pack(fill=tk.X, pady=(0, 15))
        
        title_label = tk.Label(
            header_frame,
            text="Gestor de Datos",
            font=('Segoe UI', 18, 'bold'),
            bg='#1e1e2e',
            fg='#89b4fa'
        )
        title_label.pack(side=tk.LEFT)
        
        # Selección de tabla
        table_frame = tk.Frame(main_frame, bg='#1e1e2e')
        table_frame.pack(fill=tk.X, pady=(0, 15))
        
        tk.Label(
            table_frame,
            text="Seleccionar Tabla:",
            font=('Segoe UI', 11, 'bold'),
            bg='#1e1e2e',
            fg='#cdd6f4'
        ).pack(side=tk.LEFT, padx=(0, 10))
        
        self.table_var = tk.StringVar()
        self.table_combo = ttk.Combobox(
            table_frame,
            textvariable=self.table_var,
            font=('Segoe UI', 10),
            state='readonly',
            width=30
        )
        self.table_combo.pack(side=tk.LEFT, padx=(0, 10))
        self.table_combo.bind('<<ComboboxSelected>>', self._on_table_selected)
        
        refresh_btn = tk.Button(
            table_frame,
            text="🔄 Actualizar",
            command=self._load_tables,
            font=('Segoe UI', 9),
            bg='#45475a',
            fg='#cdd6f4',
            relief=tk.FLAT,
            cursor='hand2',
            padx=10,
            pady=5
        )
        refresh_btn.pack(side=tk.LEFT)
        
        # Botones de acción
        actions_frame = tk.Frame(main_frame, bg='#1e1e2e')
        actions_frame.pack(fill=tk.X, pady=(0, 10))
        
        add_btn = tk.Button(
            actions_frame,
            text="➕ Añadir",
            command=self._add_record,
            font=('Segoe UI', 10, 'bold'),
            bg='#a6e3a1',
            fg='#1e1e2e',
            activebackground='#94e2d5',
            relief=tk.FLAT,
            cursor='hand2',
            padx=15,
            pady=8
        )
        add_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        edit_btn = tk.Button(
            actions_frame,
            text="✏️ Editar",
            command=self._edit_record,
            font=('Segoe UI', 10, 'bold'),
            bg='#89b4fa',
            fg='#1e1e2e',
            activebackground='#74c7ec',
            relief=tk.FLAT,
            cursor='hand2',
            padx=15,
            pady=8
        )
        edit_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        delete_btn = tk.Button(
            actions_frame,
            text="🗑️ Eliminar",
            command=self._delete_record,
            font=('Segoe UI', 10, 'bold'),
            bg='#e64553',
            fg='#cdd6f4',
            activebackground='#f38ba8',
            relief=tk.FLAT,
            cursor='hand2',
            padx=15,
            pady=8
        )
        delete_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        reload_btn = tk.Button(
            actions_frame,
            text="🔄 Recargar Datos",
            command=self._reload_table_data,
            font=('Segoe UI', 10),
            bg='#45475a',
            fg='#cdd6f4',
            relief=tk.FLAT,
            cursor='hand2',
            padx=15,
            pady=8
        )
        reload_btn.pack(side=tk.LEFT)
        
        # Área de datos (Treeview con scrollbars)
        data_frame = ttk.Frame(main_frame, style='Modern.TFrame')
        data_frame.pack(fill=tk.BOTH, expand=True)
        
        # Scrollbars
        v_scrollbar = ttk.Scrollbar(data_frame, orient=tk.VERTICAL)
        v_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        h_scrollbar = ttk.Scrollbar(data_frame, orient=tk.HORIZONTAL)
        h_scrollbar.pack(side=tk.BOTTOM, fill=tk.X)
        
        # Treeview
        self.tree = ttk.Treeview(
            data_frame,
            yscrollcommand=v_scrollbar.set,
            xscrollcommand=h_scrollbar.set,
            style='Treeview'
        )
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        v_scrollbar.config(command=self.tree.yview)
        h_scrollbar.config(command=self.tree.xview)
        
        # Configurar colores del Treeview
        style = ttk.Style()
        style.configure("Treeview", background="#313244", foreground="#cdd6f4", fieldbackground="#313244")
        style.map("Treeview", background=[("selected", "#45475a")])
    
    def _load_tables(self):
        """Cargar lista de tablas disponibles"""
        try:
            tables = get_all_tables()
            self.table_combo['values'] = tables
            if tables:
                self.table_var.set(tables[0])
                self._on_table_selected()
        except Exception as e:
            messagebox.showerror("Error", f"No se pudieron cargar las tablas: {e}")
    
    def _on_table_selected(self, event=None):
        """Cuando se selecciona una tabla"""
        table_name = self.table_var.get()
        if not table_name:
            return
        
        self.current_table = table_name
        self._load_table_structure()
        self._reload_table_data()
    
    def _load_table_structure(self):
        """Cargar estructura de la tabla"""
        try:
            self.table_structure = get_table_structure(self.current_table)
            self.primary_key = get_primary_key_column(self.current_table)
        except Exception as e:
            messagebox.showerror("Error", f"Error al cargar estructura: {e}")
    
    def _reload_table_data(self):
        """Recargar datos de la tabla actual"""
        if not self.current_table:
            return
        
        try:
            self.table_data, self.table_columns = get_table_data(self.current_table)
            self._populate_treeview()
        except Exception as e:
            messagebox.showerror("Error", f"Error al cargar datos: {e}")
    
    def _populate_treeview(self):
        """Poblar el Treeview con los datos"""
        # Limpiar treeview y datos almacenados
        for item in self.tree.get_children():
            self.tree.delete(item)
        if hasattr(self.tree, '_row_data'):
            self.tree._row_data.clear()
        
        if not self.table_columns:
            return
        
        # Configurar columnas
        self.tree['columns'] = self.table_columns
        self.tree['show'] = 'headings'
        
        # Configurar ancho de columnas
        for col in self.table_columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=150, minwidth=100)
        
        # Insertar datos
        if not hasattr(self.tree, '_row_data'):
            self.tree._row_data = {}
        
        for idx, row in enumerate(self.table_data):
            # Convertir valores a string para mostrar en el treeview
            values = []
            for col in self.table_columns:
                val = row.get(col)
                if val is None:
                    values.append('NULL')
                else:
                    values.append(str(val))
            
            # Insertar en treeview
            item_id = self.tree.insert('', tk.END, values=values, tags=(str(idx),))
            
            # Almacenar los datos del registro original (con tipos correctos) usando el item_id
            # Importante: mantener los tipos originales de los datos, especialmente para el ID
            self.tree._row_data[item_id] = row.copy() if isinstance(row, dict) else dict(row)
    
    def _add_record(self):
        """Abrir ventana para añadir un nuevo registro"""
        if not self.current_table:
            messagebox.showwarning("Advertencia", "Selecciona una tabla primero")
            return
        
        RecordFormWindow(self, self.current_table, self.table_structure, None, self._reload_table_data)
    
    def _edit_record(self):
        """Editar el registro seleccionado"""
        if not self.current_table:
            messagebox.showwarning("Advertencia", "Selecciona una tabla primero")
            return
        
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Advertencia", "Selecciona un registro para editar")
            return
        
        item_id = selected[0]
        # Recuperar datos del registro desde el atributo personalizado
        if hasattr(self.tree, '_row_data') and item_id in self.tree._row_data:
            record_data = self.tree._row_data[item_id].copy()  # Hacer copia para no modificar el original
        else:
            # Fallback: intentar obtener desde los valores del treeview
            item_values = self.tree.item(item_id)['values']
            record_data = {}
            for col, val in zip(self.table_columns, item_values):
                # Asegurar que los valores se mantengan con su tipo original si es posible
                record_data[col] = val
        
        # Validar que tenemos datos
        if not record_data:
            messagebox.showerror("Error", "No se pudieron recuperar los datos del registro")
            return
        
        # Verificar que tenemos la clave primaria
        if self.primary_key and self.primary_key not in record_data:
            messagebox.showerror("Error", f"No se encontró la clave primaria '{self.primary_key}' en los datos del registro")
            return
        
        RecordFormWindow(self, self.current_table, self.table_structure, record_data, self._reload_table_data)
    
    def _delete_record(self):
        """Eliminar el registro seleccionado"""
        if not self.current_table:
            messagebox.showwarning("Advertencia", "Selecciona una tabla primero")
            return
        
        if not self.primary_key:
            messagebox.showerror("Error", "No se pudo identificar la clave primaria de la tabla")
            return
        
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Advertencia", "Selecciona un registro para eliminar")
            return
        
        item_id = selected[0]
        # Recuperar datos del registro desde el atributo personalizado
        if hasattr(self.tree, '_row_data') and item_id in self.tree._row_data:
            record_data = self.tree._row_data[item_id]
        else:
            # Fallback: intentar obtener desde los valores del treeview
            item_values = self.tree.item(item_id)['values']
            record_data = {col: val for col, val in zip(self.table_columns, item_values)}
        
        record_id = record_data.get(self.primary_key)
        if not record_id:
            messagebox.showerror("Error", "No se pudo obtener el ID del registro")
            return
        
        # Confirmar eliminación
        result = messagebox.askyesno(
            "Confirmar eliminación",
            f"¿Estás seguro de que deseas eliminar este registro?\nID: {record_id}"
        )
        
        if result:
            try:
                if delete_record(self.current_table, record_id, self.primary_key):
                    messagebox.showinfo("Éxito", "Registro eliminado correctamente")
                    self._reload_table_data()
                else:
                    messagebox.showerror("Error", "No se pudo eliminar el registro")
            except Exception as e:
                messagebox.showerror("Error", f"Error al eliminar: {e}")


class RecordFormWindow(tk.Toplevel):
    """Ventana para añadir/editar un registro"""
    
    def __init__(self, parent, table_name, structure, record_data, on_save_callback):
        super().__init__(parent)
        self.table_name = table_name
        self.structure = structure
        self.record_data = record_data
        self.on_save_callback = on_save_callback
        self.is_edit = record_data is not None
        
        title = f"Editar Registro - {table_name}" if self.is_edit else f"Añadir Registro - {table_name}"
        self.title(title)
        self.geometry("600x500")
        self.configure(bg='#1e1e2e')
        self.transient(parent)
        self.grab_set()
        
        self.entries = {}
        self._build_form()
    
    def _build_form(self):
        """Construir formulario de campos"""
        main_frame = tk.Frame(self, bg='#1e1e2e', padx=20, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Scrollable frame
        canvas = tk.Canvas(main_frame, bg='#1e1e2e', highlightthickness=0)
        scrollbar = ttk.Scrollbar(main_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg='#1e1e2e')
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Crear campos del formulario
        primary_key = get_primary_key_column(self.table_name)
        
        for col in self.structure:
            field_name = col['Field']
            
            # Saltar campos AUTO_INCREMENT en modo edición
            extra = col.get('Extra', '') or ''
            if self.is_edit and field_name == primary_key and 'auto_increment' in extra.lower():
                continue
            
            # Frame para cada campo
            field_frame = tk.Frame(scrollable_frame, bg='#1e1e2e', pady=10)
            field_frame.pack(fill=tk.X)
            
            # Label
            label_text = field_name
            if col['Null'] == 'NO' and not field_name == primary_key:
                label_text += " *"
            
            tk.Label(
                field_frame,
                text=label_text,
                font=('Segoe UI', 10, 'bold'),
                bg='#1e1e2e',
                fg='#cdd6f4',
                width=20,
                anchor='w'
            ).pack(side=tk.LEFT, padx=(0, 10))
            
            # Entry o Text según el tipo
            col_type = col['Type'].lower()
            is_long_text = False
            if 'text' in col_type:
                is_long_text = True
            elif 'varchar' in col_type:
                try:
                    # Extraer tamaño de VARCHAR
                    size_part = col_type.split('(')[1].split(')')[0]
                    if int(size_part) > 100:
                        is_long_text = True
                except (ValueError, IndexError):
                    pass
            
            if is_long_text:
                # Text para campos largos
                entry = tk.Text(
                    field_frame,
                    font=('Segoe UI', 10),
                    bg='#313244',
                    fg='#cdd6f4',
                    height=3,
                    relief=tk.FLAT,
                    wrap=tk.WORD
                )
                entry.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
                
                # Valor inicial
                if self.is_edit and field_name in self.record_data:
                    original_val = self.record_data.get(field_name, '')
                    # Manejar None y tipos especiales
                    if original_val is None:
                        entry.insert('1.0', '')
                    else:
                        entry.insert('1.0', str(original_val))
            else:
                # Entry normal
                entry = tk.Entry(
                    field_frame,
                    font=('Segoe UI', 10),
                    bg='#313244',
                    fg='#cdd6f4',
                    insertbackground='#89b4fa',
                    relief=tk.FLAT
                )
                entry.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
                
                # Valor inicial
                if self.is_edit and field_name in self.record_data:
                    original_val = self.record_data.get(field_name, '')
                    # Manejar None y tipos especiales
                    if original_val is None:
                        entry.insert(0, '')
                    else:
                        entry.insert(0, str(original_val))
            
            self.entries[field_name] = (entry, col)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Botones
        button_frame = tk.Frame(main_frame, bg='#1e1e2e', pady=10)
        button_frame.pack(fill=tk.X)
        
        save_btn = tk.Button(
            button_frame,
            text="💾 Guardar",
            command=self._save,
            font=('Segoe UI', 11, 'bold'),
            bg='#89b4fa',
            fg='#1e1e2e',
            relief=tk.FLAT,
            padx=20,
            pady=10,
            cursor='hand2'
        )
        save_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        cancel_btn = tk.Button(
            button_frame,
            text="Cancelar",
            command=self.destroy,
            font=('Segoe UI', 10),
            bg='#45475a',
            fg='#cdd6f4',
            relief=tk.FLAT,
            padx=20,
            pady=10,
            cursor='hand2'
        )
        cancel_btn.pack(side=tk.LEFT)
    
    def _save(self):
        """Guardar el registro"""
        try:
            data = {}
            primary_key = get_primary_key_column(self.table_name)
            
            for field_name, (entry, col_info) in self.entries.items():
                # Obtener valor según tipo de widget
                if isinstance(entry, tk.Text):
                    value = entry.get('1.0', tk.END).strip()
                else:
                    value = entry.get().strip()
                
                # Validar campos requeridos
                if col_info['Null'] == 'NO' and not value:
                    if field_name != primary_key:  # La PK puede estar vacía en modo añadir
                        messagebox.showwarning(
                            "Campo requerido",
                            f"El campo '{field_name}' es obligatorio"
                        )
                        return
                
                # Obtener valor original para comparar (solo en modo edición)
                original_value = None
                if self.is_edit and field_name in self.record_data:
                    original_value = self.record_data[field_name]
                
                # Convertir tipos según corresponda ANTES de comparar
                converted_value = value
                if value:
                    col_type = col_info['Type'].lower()
                    if 'int' in col_type:
                        try:
                            converted_value = int(value)
                        except ValueError:
                            messagebox.showerror("Error", f"'{field_name}' debe ser un número entero")
                            return
                    elif any(t in col_type for t in ['decimal', 'float', 'double', 'numeric']):
                        try:
                            converted_value = float(value)
                        except ValueError:
                            messagebox.showerror("Error", f"'{field_name}' debe ser un número decimal")
                            return
                    # Para campos de fecha/datetime, mantener como string
                    # MySQL manejará la conversión
                
                # Agregar campos a actualizar
                # En modo edición: agregar todos los campos (excepto la clave primaria)
                if self.is_edit:
                    # NO comparar - siempre actualizar todos los campos modificados por el usuario
                    # Esto asegura que los cambios se guarden siempre
                    if field_name != primary_key:  # No actualizar la clave primaria
                        if converted_value:
                            data[field_name] = converted_value
                        elif col_info['Null'] == 'YES':
                            # Si está vacío y permite NULL, establecer explícitamente a None
                            data[field_name] = None
                        elif col_info['Null'] == 'NO':
                            # Campo requerido con valor vacío - ya se validó antes, usar valor por defecto o mantener original
                            if original_value is not None:
                                data[field_name] = original_value  # Mantener original si está vacío
                else:
                    # Modo añadir: agregar todos los campos con valor
                    if converted_value:
                        data[field_name] = converted_value
                    elif col_info['Null'] == 'YES':
                        # Si el campo permite NULL y está vacío, no incluirlo
                        pass
            
            # Guardar en base de datos
            if self.is_edit:
                record_id = self.record_data.get(primary_key)
                if not record_id:
                    messagebox.showerror("Error", f"No se pudo obtener el ID del registro (clave primaria: {primary_key})")
                    return
                
                # Asegurar que record_id sea del tipo correcto (int)
                try:
                    if isinstance(record_id, str):
                        record_id = int(record_id)
                    elif not isinstance(record_id, int):
                        record_id = int(record_id)
                except (ValueError, TypeError) as e:
                    messagebox.showerror("Error", f"ID de registro inválido: {record_id}. Error: {e}")
                    return
                
                # Validar que hay datos para actualizar
                if not data:
                    messagebox.showwarning("Advertencia", "No hay campos modificados para actualizar")
                    return
                
                try:
                    success = update_record(self.table_name, record_id, primary_key, data)
                    
                    if success:
                        messagebox.showinfo("Éxito", "Registro actualizado correctamente en la base de datos")
                        self.on_save_callback()
                        self.destroy()
                    else:
                        messagebox.showerror("Error", "No se pudo actualizar el registro.\n\nPosibles causas:\n- El registro no existe\n- Los valores no son válidos\n- Error de permisos")
                except Exception as update_error:
                    messagebox.showerror("Error", f"Error al actualizar: {update_error}")
            else:
                record_id = insert_record(self.table_name, data)
                if record_id:
                    messagebox.showinfo("Éxito", f"Registro añadido correctamente (ID: {record_id})")
                    self.on_save_callback()
                    self.destroy()
                else:
                    messagebox.showerror("Error", "No se pudo añadir el registro")
        
        except Exception as e:
            messagebox.showerror("Error", f"Error al guardar: {e}")

