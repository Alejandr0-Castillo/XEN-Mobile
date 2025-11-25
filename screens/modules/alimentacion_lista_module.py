"""
Módulo de Alimentación - Vista de Lista con agrupación por días
Muestra alimentos agrupados por fecha con opciones de crear, editar y eliminar
"""

from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.gridlayout import GridLayout
from kivy.uix.widget import Widget
from kivy.graphics import Color, RoundedRectangle
from kivy.uix.popup import Popup

from screens.base_screen import BaseScreen
from utils.theme import Theme, AppConfig
from utils.widgets import ModernButton, ModernLabel, ModernTextInput
from utils.date_utils import get_today_date, group_by_date


class AlimentacionListaModule(BoxLayout, BaseScreen):
    """Módulo para gestionar alimentación con vista de lista agrupada por días"""
    
    def __init__(self, data_manager, **kwargs):
        super().__init__(**kwargs)
        self.data_manager = data_manager
        self.theme = Theme()
        self.orientation = 'vertical'
        # Padding responsivo: se ajustará cuando cambie el ancho
        self.padding = [AppConfig.PADDING_MEDIUM, AppConfig.PADDING_MEDIUM, AppConfig.PADDING_MEDIUM, AppConfig.PADDING_MEDIUM + 65]
        self.spacing = 12
        self.build_ui()
        
        # Vincular cambios de ancho para responsividad
        self.bind(size=self._on_size_change, width=self._on_width_change)
    
    def _on_size_change(self, instance, size):
        """Ajusta el layout cuando cambia el tamaño (por drawer)"""
        if hasattr(self, 'alimentos_scroll'):
            self._update_responsive_layout()
    
    def _on_width_change(self, instance, width):
        """Ajusta el layout cuando cambia el ancho (por drawer)"""
        from kivy.clock import Clock
        # Programar actualización después de un pequeño delay para que la animación termine
        Clock.schedule_once(lambda dt: self._update_responsive_layout(), 0.1)
    
    def _update_responsive_layout(self):
        """Actualiza el layout para ser responsivo"""
        if not hasattr(self, 'alimentos_layout') or self.width <= 0:
            return
        
        available_width = self.width - (self.padding[0] + self.padding[2])
        
        # Actualizar títulos y headers
        for child in self.children:
            if isinstance(child, BoxLayout) and hasattr(child, 'children'):
                # Buscar título y resumen en el header
                for widget in child.children:
                    if isinstance(widget, ModernLabel):
                        if hasattr(widget, 'text') and 'Calorias del dia' in widget.text:
                            # Es el resumen
                            widget.text_size = (available_width, None)
                        elif hasattr(widget, 'text') and 'Mis Alimentos' in widget.text:
                            # Es el título
                            widget.text_size = (available_width, None)
        
        # Actualizar todas las tarjetas de alimentos
        if hasattr(self, 'alimentos_layout'):
            for child in self.alimentos_layout.children:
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
        
        # Actualizar resumen también
        if hasattr(self, 'resumen_label'):
            self.resumen_label.text_size = (available_width, None)
    
    def build_ui(self) -> None:
        """Construye la interfaz del módulo"""
        # El título ahora está en el header de MainScreen junto con la flecha
        # Espaciador más grande entre header y contenido
        self.add_widget(Widget(size_hint_y=None, height=25))
        
        # Resumen de calorías - responsivo (más abajo)
        resumen_container = BoxLayout(orientation='horizontal', size_hint_y=None, height=30, padding=[0, 0, 0, 0])
        
        self.resumen_label = ModernLabel(
            text='Calorias del dia: 0',
            label_type='subtitle',
            size_hint_x=1,
            size_hint_y=None,
            height=30,
            halign='left'
        )
        self.resumen_label.color = self.theme.PINK_DARK
        
        resumen_container.add_widget(self.resumen_label)
        self.add_widget(resumen_container)
        
        # Espaciador más pequeño antes del botón crear (para que esté más cerca)
        self.add_widget(Widget(size_hint_y=None, height=5))
        
        # Botón crear - responsivo al ancho disponible
        create_btn = ModernButton(
            text='+ Nuevo Alimento',
            button_type='success',
            size_hint_y=None,
            height=45
        )
        create_btn.bind(on_press=self.show_create_form)
        self.add_widget(create_btn)
        
        # Espaciador pequeño
        self.add_widget(Widget(size_hint_y=None, height=10))
        
        # Lista de alimentos con scroll
        self.alimentos_scroll = ScrollView()
        self.alimentos_layout = BoxLayout(
            orientation='vertical',
            spacing=15,
            size_hint_y=None
        )
        self.alimentos_layout.bind(minimum_height=self.alimentos_layout.setter('height'))
        self.alimentos_scroll.add_widget(self.alimentos_layout)
        self.add_widget(self.alimentos_scroll)
        
        # Cargar alimentos
        self.load_alimentos()
    
    def load_alimentos(self) -> None:
        """Carga y muestra los alimentos del usuario agrupados por fecha"""
        self.alimentos_layout.clear_widgets()
        user_data = self.data_manager.get_current_user_data()
        
        total_calorias_hoy = 0
        
        if user_data and user_data['alimentacion']:
            # Agregar fecha por defecto a alimentos que no la tengan
            updated = False
            for alimento in user_data['alimentacion']:
                if 'fecha' not in alimento or not alimento['fecha']:
                    alimento['fecha'] = get_today_date()
                    updated = True
            if updated:
                self.data_manager.update_user_data('alimentacion', user_data['alimentacion'])
            
            # Agrupar alimentos por fecha
            alimentos_grouped = group_by_date(user_data['alimentacion'], 'fecha')
            
            if alimentos_grouped:
                for fecha_display, alimentos in alimentos_grouped.items():
                    # Calcular calorías del día si es hoy
                    if fecha_display == 'Hoy':
                        total_calorias_hoy = sum(ali.get('calorias', 0) for ali in alimentos)
                    
                    # Título de la fecha
                    fecha_title = self._create_date_header(fecha_display)
                    self.alimentos_layout.add_widget(fecha_title)
                    
                    # Alimentos de ese día
                    for i, alimento in enumerate(alimentos):
                        # Encontrar índice global en la lista original
                        global_index = user_data['alimentacion'].index(alimento)
                        alimento_widget = self._create_alimento_card(alimento, global_index)
                        self.alimentos_layout.add_widget(alimento_widget)
            else:
                self._show_empty_message()
        else:
            self._show_empty_message()
        
        # Actualizar resumen
        self.resumen_label.text = f'Calorias del dia: {total_calorias_hoy:.0f}'
        
        # Actualizar layout responsivo después de un pequeño delay para asegurar que los widgets estén renderizados
        from kivy.clock import Clock
        Clock.schedule_once(lambda dt: self._update_responsive_layout(), 0.1)
    
    def _show_empty_message(self):
        """Muestra mensaje cuando no hay alimentos"""
        empty_msg = ModernLabel(
            text='No hay alimentos registrados.\nPresiona "Nuevo Alimento" para agregar.',
            label_type='small',
            size_hint_y=None,
            height=60,
            halign='center'
        )
        available_width = self.width - (self.padding[0] + self.padding[2]) if self.width > 0 else 280
        empty_msg.text_size = (available_width, None)
        self.alimentos_layout.add_widget(empty_msg)
    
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
    
    def _create_alimento_card(self, alimento: dict, index: int) -> BoxLayout:
        """Crea una tarjeta para mostrar un alimento"""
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
        
        # Info del alimento - formato más limpio
        alimento_text = alimento.get('alimento', 'Sin nombre')
        cantidad = alimento.get('cantidad', 0)
        calorias = alimento.get('calorias', 0)
        proteinas = alimento.get('proteinas', 0)
        
        # Formato en múltiples líneas para mejor legibilidad
        info_text = f"{alimento_text}"
        info_text += f"\n{cantidad}g - {calorias:.0f} cal"
        if proteinas > 0:
            info_text += f"\n{proteinas:.0f}g prot"
        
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
        edit_btn.bind(on_press=lambda x: self.show_edit_form(alimento, index))
        
        delete_btn = ModernButton(
            text='Eliminar',
            button_type='danger',
            size_hint_x=0.5,
            size_hint_y=None,
            height=30,
            font_size='9sp'
        )
        delete_btn.bind(on_press=lambda x: self.delete_alimento(index))
        
        btn_container.add_widget(edit_btn)
        btn_container.add_widget(delete_btn)
        
        card.add_widget(info_container)
        card.add_widget(btn_container)
        
        return card
    
    def show_create_form(self, instance) -> None:
        """Muestra el formulario de creación"""
        self._show_alimento_form(None, None, "Nuevo Alimento")
    
    def show_edit_form(self, alimento: dict, index: int) -> None:
        """Muestra el formulario de edición"""
        self._show_alimento_form(alimento, index, "Editar Alimento")
    
    def _show_alimento_form(self, alimento: dict = None, index: int = None, title: str = "Alimento") -> None:
        """Muestra formulario de alimento"""
        content = BoxLayout(orientation='vertical', spacing=12, padding=10)
        
        # Formulario
        form = GridLayout(cols=2, spacing=10, size_hint_y=None, height=200)
        
        form.add_widget(ModernLabel(text='Alimento:', label_type='small', size_hint_x=0.35))
        alimento_input = ModernTextInput(hint_text='')
        form.add_widget(alimento_input)
        
        form.add_widget(ModernLabel(text='Cantidad (g):', label_type='small', size_hint_x=0.35))
        cantidad_input = ModernTextInput(hint_text='', input_filter='float')
        form.add_widget(cantidad_input)
        
        form.add_widget(ModernLabel(text='Calorias:', label_type='small', size_hint_x=0.35))
        calorias_input = ModernTextInput(hint_text='', input_filter='float')
        form.add_widget(calorias_input)
        
        form.add_widget(ModernLabel(text='Proteinas (g):', label_type='small', size_hint_x=0.35))
        proteinas_input = ModernTextInput(hint_text='', input_filter='float')
        form.add_widget(proteinas_input)
        
        # Si es edición, llenar datos
        if alimento:
            alimento_input.text = alimento.get('alimento', '')
            cantidad_input.text = str(alimento.get('cantidad', 0))
            calorias_input.text = str(alimento.get('calorias', 0))
            proteinas_input.text = str(alimento.get('proteinas', 0)) if alimento.get('proteinas', 0) > 0 else ''
        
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
            alim = alimento_input.text.strip()
            cant = cantidad_input.text.strip()
            cals = calorias_input.text.strip()
            prots = proteinas_input.text.strip()
            
            if not alim or not cant or not cals:
                self.show_popup("Error", "Completa alimento, cantidad y calorias")
                return
            
            try:
                alimento_data = {
                    'alimento': alim,
                    'cantidad': float(cant),
                    'calorias': float(cals),
                    'proteinas': float(prots) if prots else 0.0,
                    'fecha': alimento.get('fecha', get_today_date()) if alimento else get_today_date()
                }
                
                user_data = self.data_manager.get_current_user_data()
                if user_data:
                    if index is not None:
                        # Editar - mantener la fecha original
                        alimento_data['fecha'] = alimento.get('fecha', get_today_date())
                        user_data['alimentacion'][index] = alimento_data
                    else:
                        # Crear - usar fecha de hoy
                        alimento_data['fecha'] = get_today_date()
                        user_data['alimentacion'].append(alimento_data)
                    
                    self.data_manager.update_user_data('alimentacion', user_data['alimentacion'])
                    self.load_alimentos()
                    popup.dismiss()
                    self.show_popup("Éxito", "Alimento guardado correctamente")
            except ValueError:
                self.show_popup("Error", "Valores numericos invalidos")
        
        save_btn.bind(on_press=save)
        cancel_btn.bind(on_press=popup.dismiss)
        
        popup.open()
    
    def delete_alimento(self, index: int) -> None:
        """Elimina un alimento"""
        user_data = self.data_manager.get_current_user_data()
        if user_data and 0 <= index < len(user_data['alimentacion']):
            user_data['alimentacion'].pop(index)
            self.data_manager.update_user_data('alimentacion', user_data['alimentacion'])
            self.load_alimentos()
            self.show_popup("Éxito", "Alimento eliminado")
