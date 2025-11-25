"""
Módulo de Rutinas - Vista de Lista con agrupación por días
Muestra rutinas agrupadas por fecha con opciones de crear, editar y eliminar
"""

from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.gridlayout import GridLayout
from kivy.uix.widget import Widget
from kivy.graphics import Color, RoundedRectangle
from kivy.uix.popup import Popup
from kivy.properties import NumericProperty

from screens.base_screen import BaseScreen
from utils.theme import Theme, AppConfig
from utils.widgets import ModernButton, ModernLabel, ModernTextInput
from utils.date_utils import get_today_date, group_by_date


class RutinaListaModule(BoxLayout, BaseScreen):
    """Módulo para gestionar rutinas con vista de lista agrupada por días"""
    
    def __init__(self, data_manager, **kwargs):
        super().__init__(**kwargs)
        self.data_manager = data_manager
        self.theme = Theme()
        self.orientation = 'vertical'
        self.padding = [AppConfig.PADDING_MEDIUM, AppConfig.PADDING_MEDIUM, AppConfig.PADDING_MEDIUM, AppConfig.PADDING_MEDIUM + 65]
        self.spacing = 12
        self.build_ui()
        
        # Vincular cambios de ancho para responsividad
        self.bind(size=self._on_size_change, width=self._on_width_change)
    
    def _on_size_change(self, instance, size):
        """Ajusta el layout cuando cambia el tamaño (por drawer)"""
        if hasattr(self, 'rutinas_scroll'):
            # Ajustar text_size de las labels según el ancho disponible
            self._update_responsive_layout()
    
    def _on_width_change(self, instance, width):
        """Ajusta el layout cuando cambia el ancho (por drawer)"""
        from kivy.clock import Clock
        # Programar actualización después de un pequeño delay para que la animación termine
        Clock.schedule_once(lambda dt: self._update_responsive_layout(), 0.1)
    
    def _update_responsive_layout(self):
        """Actualiza el layout para ser responsivo"""
        if not hasattr(self, 'rutinas_layout') or self.width <= 0:
            return
        
        available_width = self.width - (self.padding[0] + self.padding[2])
        
        # Actualizar títulos
        for child in self.children:
            if isinstance(child, ModernLabel):
                if hasattr(child, 'text') and 'Mis Rutinas' in child.text:
                    # Es el título
                    child.text_size = (available_width, None)
        
        # Actualizar todas las tarjetas de rutinas
        if hasattr(self, 'rutinas_layout'):
            for child in self.rutinas_layout.children:
                if isinstance(child, BoxLayout) and hasattr(child, 'children'):
                    # Buscar el contenedor de información dentro de la tarjeta
                    for widget in child.children:
                        if isinstance(widget, BoxLayout) and hasattr(widget, 'size_hint_x'):  # info_container o btn_container
                            if hasattr(widget, 'size_hint_x') and widget.size_hint_x == 0.72:  # Es el info_container
                                for label in widget.children:
                                    if isinstance(label, ModernLabel):
                                        # Calcular ancho disponible basado en el ancho real del card
                                        if child.width > 0:
                                            label_width = (child.width * 0.72) - 25
                                        else:
                                            label_width = (available_width * 0.72) - 40
                                        label.text_size = (max(label_width, 150), None)
                                        label.texture_update()
                                        # Ajustar altura de la tarjeta si es necesario
                                        if label.texture and label.texture.height > 0:
                                            required_height = max(70, label.texture.height + 20)
                                            child.height = required_height
    
    def build_ui(self) -> None:
        """Construye la interfaz del módulo"""
        # El título ahora está en el header de MainScreen junto con la flecha
        # Espaciador más grande entre header y botón (más abajo)
        self.add_widget(Widget(size_hint_y=None, height=30))
        
        # Botón crear - responsivo al ancho disponible
        create_btn = ModernButton(
            text='+ Nueva Rutina',
            button_type='success',
            size_hint_y=None,
            height=45
        )
        create_btn.bind(on_press=self.show_create_form)
        self.add_widget(create_btn)
        
        # Espaciador pequeño
        self.add_widget(Widget(size_hint_y=None, height=10))
        
        # Lista de rutinas con scroll
        self.rutinas_scroll = ScrollView()
        self.rutinas_layout = BoxLayout(
            orientation='vertical',
            spacing=15,
            size_hint_y=None
        )
        self.rutinas_layout.bind(minimum_height=self.rutinas_layout.setter('height'))
        self.rutinas_scroll.add_widget(self.rutinas_layout)
        self.add_widget(self.rutinas_scroll)
        
        # Cargar rutinas
        self.load_rutinas()
    
    def load_rutinas(self) -> None:
        """Carga y muestra las rutinas del usuario agrupadas por fecha"""
        self.rutinas_layout.clear_widgets()
        user_data = self.data_manager.get_current_user_data()
        
        if user_data and user_data['rutinas']:
            # Agregar fecha por defecto a rutinas que no la tengan
            updated = False
            for rutina in user_data['rutinas']:
                if 'fecha' not in rutina or not rutina['fecha']:
                    rutina['fecha'] = get_today_date()
                    updated = True
            if updated:
                self.data_manager.update_user_data('rutinas', user_data['rutinas'])
            
            # Agrupar rutinas por fecha
            rutinas_grouped = group_by_date(user_data['rutinas'], 'fecha')
            
            if rutinas_grouped:
                for fecha_display, rutinas in rutinas_grouped.items():
                    # Título de la fecha
                    fecha_title = self._create_date_header(fecha_display)
                    self.rutinas_layout.add_widget(fecha_title)
                    
                    # Rutinas de ese día
                    for i, rutina in enumerate(rutinas):
                        # Encontrar índice global en la lista original
                        global_index = user_data['rutinas'].index(rutina)
                        rutina_widget = self._create_rutina_card(rutina, global_index)
                        self.rutinas_layout.add_widget(rutina_widget)
            else:
                self._show_empty_message()
        else:
            self._show_empty_message()
        
        # Actualizar layout responsivo después de un pequeño delay para asegurar que los widgets estén renderizados
        from kivy.clock import Clock
        Clock.schedule_once(lambda dt: self._update_responsive_layout(), 0.1)
    
    def _show_empty_message(self):
        """Muestra mensaje cuando no hay rutinas"""
        empty_msg = ModernLabel(
            text='No tienes rutinas.\nPresiona "Nueva Rutina" para crear una.',
            label_type='small',
            size_hint_y=None,
            height=60,
            halign='center'
        )
        available_width = self.width - (self.padding[0] + self.padding[2]) if self.width > 0 else 280
        empty_msg.text_size = (available_width, None)
        self.rutinas_layout.add_widget(empty_msg)
    
    def _create_date_header(self, fecha_text: str) -> ModernLabel:
        """Crea un encabezado de fecha"""
        label = ModernLabel(
            text=fecha_text,
            label_type='subtitle',
            size_hint_y=None,
            height=35
        )
        label.color = self.theme.PINK_DARK
        label.bold = True
        available_width = self.width - (self.padding[0] + self.padding[2]) if self.width > 0 else 300
        label.text_size = (available_width, None)
        return label
    
    def _create_rutina_card(self, rutina: dict, index: int) -> BoxLayout:
        """Crea una tarjeta para mostrar una rutina"""
        card = BoxLayout(
            orientation='horizontal',  # Horizontal para mejor uso del espacio
            size_hint_y=None,
            height=70,
            padding=[10, 8, 10, 8],
            spacing=8
        )
        
        # Fondo
        with card.canvas.before:
            Color(*self.theme.BG_CARD)
            card_bg = RoundedRectangle(
                size=card.size,
                pos=card.pos,
                radius=[AppConfig.BORDER_RADIUS_MEDIUM]
            )
        
        card.bind(
            pos=lambda i, v: setattr(card_bg, 'pos', i.pos),
            size=lambda i, v: setattr(card_bg, 'size', i.size)
        )
        
        # Contenedor de información (izquierda) - más espacio para el texto
        info_container = BoxLayout(
            orientation='vertical',
            size_hint_x=0.72,  # Aumentado de 0.7 a 0.72 para más espacio
            spacing=2
        )
        
        # Info del ejercicio - formato más limpio
        ejercicio_text = rutina.get('ejercicio', 'Sin nombre')
        series = rutina.get('series', 0)
        repeticiones = rutina.get('repeticiones', 0)
        peso = rutina.get('peso', 0)
        
        # Formato en múltiples líneas para mejor legibilidad
        info_text = f"{ejercicio_text}"
        info_text += f"\n{series} series x {repeticiones} reps"
        if peso > 0:
            info_text += f"\n{peso:.0f}kg"
        
        info_label = ModernLabel(
            text=info_text,
            label_type='small',
            halign='left',
            valign='top'  # Cambiar a top para mejor alineación con múltiples líneas
        )
        
        # Calcular ancho disponible dinámicamente usando el ancho real del card
        def update_label_width(*args):
            # Usar el ancho real del card si está disponible, sino calcularlo
            if card.width > 0:
                # El card tiene ancho real, calcular el 72% menos padding interno
                label_width = (card.width * 0.72) - 25  # 72% del card menos padding
            elif self.width > 0:
                # Calcular basándose en el ancho del módulo
                available_card_width = self.width - (self.padding[0] + self.padding[2]) - 20
                label_width = (available_card_width * 0.72) - 25
            else:
                label_width = 200  # Valor por defecto
            
            info_label.text_size = (max(label_width, 150), None)  # Mínimo 150px
            info_label.texture_update()
            
            # Ajustar altura de la tarjeta si el texto requiere más espacio
            if info_label.texture and info_label.texture.height > 0:
                required_height = max(70, info_label.texture.height + 20)  # Altura mínima 70px
                card.height = required_height
        
        # Vincular cambios de tamaño para responsividad (del módulo y del card)
        self.bind(width=lambda *args: update_label_width())
        card.bind(width=lambda *args: update_label_width())
        
        # Actualizar después de que el widget esté renderizado
        from kivy.clock import Clock
        Clock.schedule_once(lambda dt: update_label_width(), 0.1)
        
        info_container.add_widget(info_label)
        
        # Contenedor de botones (derecha) - más pequeños
        btn_container = BoxLayout(
            orientation='horizontal',
            size_hint_x=0.28,  # Reducido de 0.3 a 0.28 para dar más espacio al texto
            spacing=5,
            padding=[0, 5, 0, 5]
        )
        
        # Botones más pequeños
        edit_btn = ModernButton(
            text='Editar',
            button_type='primary',
            size_hint_x=0.5,
            size_hint_y=None,
            height=30,
            font_size='9sp'
        )
        edit_btn.bind(on_press=lambda x: self.show_edit_form(rutina, index))
        
        delete_btn = ModernButton(
            text='Eliminar',
            button_type='danger',
            size_hint_x=0.5,
            size_hint_y=None,
            height=30,
            font_size='9sp'
        )
        delete_btn.bind(on_press=lambda x: self.delete_rutina(index))
        
        btn_container.add_widget(edit_btn)
        btn_container.add_widget(delete_btn)
        
        card.add_widget(info_container)
        card.add_widget(btn_container)
        
        return card
    
    def show_create_form(self, instance) -> None:
        """Muestra el formulario de creación"""
        self._show_rutina_form(None, None, "Crear Rutina")
    
    def show_edit_form(self, rutina: dict, index: int) -> None:
        """Muestra el formulario de edición"""
        self._show_rutina_form(rutina, index, "Editar Rutina")
    
    def _show_rutina_form(self, rutina: dict = None, index: int = None, title: str = "Rutina") -> None:
        """Muestra formulario de rutina"""
        content = BoxLayout(orientation='vertical', spacing=12, padding=10)
        
        # Formulario
        form = GridLayout(cols=2, spacing=10, size_hint_y=None, height=200)
        
        form.add_widget(ModernLabel(text='Ejercicio:', label_type='small', size_hint_x=0.35))
        ejercicio_input = ModernTextInput(hint_text='')
        form.add_widget(ejercicio_input)
        
        form.add_widget(ModernLabel(text='Series:', label_type='small', size_hint_x=0.35))
        series_input = ModernTextInput(hint_text='', input_filter='int')
        form.add_widget(series_input)
        
        form.add_widget(ModernLabel(text='Repeticiones:', label_type='small', size_hint_x=0.35))
        reps_input = ModernTextInput(hint_text='', input_filter='int')
        form.add_widget(reps_input)
        
        form.add_widget(ModernLabel(text='Peso (kg):', label_type='small', size_hint_x=0.35))
        peso_input = ModernTextInput(hint_text='', input_filter='float')
        form.add_widget(peso_input)
        
        # Si es edición, llenar datos
        if rutina:
            ejercicio_input.text = rutina.get('ejercicio', '')
            series_input.text = str(rutina.get('series', 0))
            reps_input.text = str(rutina.get('repeticiones', 0))
            peso_input.text = str(rutina.get('peso', 0)) if rutina.get('peso', 0) > 0 else ''
        
        # Botones
        btn_layout = BoxLayout(size_hint_y=None, height=50, spacing=10)
        save_btn = ModernButton(text='Guardar', button_type='success')
        cancel_btn = ModernButton(text='Cancelar', button_type='danger')
        
        btn_layout.add_widget(save_btn)
        btn_layout.add_widget(cancel_btn)
        
        content.add_widget(form)
        content.add_widget(btn_layout)
        
        popup = Popup(title=title, content=content, size_hint=(0.9, 0.7))
        
        def save(btn):
            ejercicio = ejercicio_input.text.strip()
            series = series_input.text.strip()
            reps = reps_input.text.strip()
            peso = peso_input.text.strip()
            
            if not ejercicio or not series or not reps:
                self.show_popup("Error", "Completa ejercicio, series y reps")
                return
            
            try:
                rutina_data = {
                    'ejercicio': ejercicio,
                    'series': int(series),
                    'repeticiones': int(reps),
                    'peso': float(peso) if peso else 0.0,
                    'fecha': rutina.get('fecha', get_today_date()) if rutina else get_today_date()
                }
                
                user_data = self.data_manager.get_current_user_data()
                if user_data:
                    if index is not None:
                        # Editar - mantener la fecha original
                        rutina_data['fecha'] = rutina.get('fecha', get_today_date())
                        user_data['rutinas'][index] = rutina_data
                    else:
                        # Crear - usar fecha de hoy
                        rutina_data['fecha'] = get_today_date()
                        user_data['rutinas'].append(rutina_data)
                    
                    self.data_manager.update_user_data('rutinas', user_data['rutinas'])
                    self.load_rutinas()
                    popup.dismiss()
                    self.show_popup("Éxito", "Rutina guardada correctamente")
            except ValueError:
                self.show_popup("Error", "Valores numericos invalidos")
        
        save_btn.bind(on_press=save)
        cancel_btn.bind(on_press=popup.dismiss)
        
        popup.open()
    
    def delete_rutina(self, index: int) -> None:
        """Elimina una rutina"""
        user_data = self.data_manager.get_current_user_data()
        if user_data and 0 <= index < len(user_data['rutinas']):
            user_data['rutinas'].pop(index)
            self.data_manager.update_user_data('rutinas', user_data['rutinas'])
            self.load_rutinas()
            self.show_popup("Éxito", "Rutina eliminada")
