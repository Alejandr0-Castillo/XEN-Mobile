"""
Módulo de Perfil renovado - Estilo Discord
Con foto de perfil, nombre, objetivo y calculadora IMC
"""

from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.image import AsyncImage
from kivy.uix.filechooser import FileChooserIconView
from kivy.uix.popup import Popup
from kivy.uix.widget import Widget
from kivy.graphics import Color, Ellipse, Rectangle, Line, StencilPush, StencilPop, StencilUse, RoundedRectangle
import sys

from screens.base_screen import BaseScreen
from utils.theme import Theme, AppConfig
from utils.widgets import ModernTextInput, ModernButton, ModernLabel


class PerfilNuevoModule(BoxLayout, BaseScreen):
    """Módulo de perfil estilo Discord - diseño moderno y limpio"""
    
    def __init__(self, data_manager, **kwargs):
        super().__init__(**kwargs)
        self.data_manager = data_manager
        self.theme = Theme()
        self.orientation = 'vertical'
        self.spacing = 0
        self.profile_image_path = None
        self.profile_image_widget = None
        self._image_loaded = False
        self.build_ui()
        
        # Cargar imagen cuando el widget sea visible
        from kivy.clock import Clock
        Clock.schedule_once(lambda dt: self._on_widget_visible(), 0.2)
    
    def build_ui(self) -> None:
        """Construye la interfaz del perfil estilo Discord - diseño responsivo"""
        # Layout principal con ScrollView para mejor manejo del espacio
        scroll = ScrollView(size_hint=(1, 1))
        content = BoxLayout(
            orientation='vertical',
            size_hint_y=None,
            spacing=0,
            padding=[0, 0, 0, 0]  # Sin padding para banner completo
        )
        content.bind(minimum_height=content.setter('height'))
        
        # SECCIÓN 1: Banner + Foto de perfil (ancho completo)
        profile_header = self._create_profile_header()
        content.add_widget(profile_header)
        
        # Contenedor para el resto del contenido (con padding responsivo)
        main_content = BoxLayout(
            orientation='vertical',
            size_hint_y=None,
            spacing=0,
            padding=[15, 5, 15, 15]  # Padding reducido arriba para acercar el nombre a la foto
        )
        main_content.bind(minimum_height=main_content.setter('height'))
        
        # SECCIÓN 2: Nombre (más arriba y a la izquierda)
        nombre_container = BoxLayout(
            orientation='vertical',
            size_hint_y=None,
            spacing=10,
            padding=[0, 0, 0, 0]  # Sin padding para acercar al nombre a la foto
        )
        
        self.nombre_label = ModernLabel(
            text='jugarlol con masdedos',
            label_type='title',
            size_hint_y=None,
            height=35
        )
        self.nombre_label.color = self.theme.TEXT_PRIMARY
        self.nombre_label.halign = 'left'
        self.nombre_label.valign = 'bottom'
        nombre_container.add_widget(self.nombre_label)
        
        # Botón Editar Perfil - justo después del nombre (como en imagen 2)
        # Usar un botón simple sin animaciones de color
        from kivy.uix.button import Button
        edit_btn = Button(
            text='Editar Perfil',
            size_hint_y=None,
            height=40,
            background_color=(0, 0, 0, 0),  # Transparente
            color=self.theme.PURPLE,
            font_size='14sp',
            font_name='GGSans',
            bold=True
        )
        # Agregar borde similar a outline
        with edit_btn.canvas.before:
            Color(*self.theme.PURPLE)
            from kivy.graphics import Line
            edit_btn.bind(
                pos=lambda i, v: setattr(edit_btn, '_border_needs_update', True),
                size=lambda i, v: setattr(edit_btn, '_border_needs_update', True)
            )
        edit_btn.bind(on_press=self.open_edit_dialog)
        nombre_container.add_widget(edit_btn)
        
        main_content.add_widget(nombre_container)
        
        # SECCIÓN 3: Objetivo (después del botón)
        info_section = self._create_info_section()
        main_content.add_widget(info_section)
        
        # Espaciador pequeño
        spacer = BoxLayout(size_hint_y=None, height=10)
        main_content.add_widget(spacer)
        
        # SECCIÓN 4: Calculadora IMC (ajustada para que quepa)
        imc_section = self._create_imc_section()
        main_content.add_widget(imc_section)
        
        # Espaciador pequeño antes del botón
        spacer2 = BoxLayout(size_hint_y=None, height=10)
        main_content.add_widget(spacer2)
        
        # SECCIÓN 5: Botones Cerrar Sesión y Eliminar Cuenta (después de IMC, antes del menú)
        buttons_container = BoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=45,
            spacing=10
        )
        
        logout_btn = ModernButton(
            text='Cerrar Sesión',
            button_type='danger',
            size_hint_x=0.5,
            size_hint_y=None,
            height=45
        )
        logout_btn.bind(on_press=self._logout)
        
        delete_btn = ModernButton(
            text='Eliminar Cuenta',
            button_type='danger',
            size_hint_x=0.5,
            size_hint_y=None,
            height=45
        )
        delete_btn.bind(on_press=self._delete_account)
        
        buttons_container.add_widget(logout_btn)
        buttons_container.add_widget(delete_btn)
        main_content.add_widget(buttons_container)
        
        # Espaciador final pequeño
        final_spacer = BoxLayout(size_hint_y=None, height=10)
        main_content.add_widget(final_spacer)
        
        content.add_widget(main_content)
        scroll.add_widget(content)
        self.add_widget(scroll)
        
        # Cargar datos existentes
        self.load_profile()
    
    def _logout(self, instance):
        """Cierra la sesión del usuario y navega al login"""
        self.data_manager.logout_user()
        # Obtener el ScreenManager desde el widget padre
        from kivy.app import App
        app = App.get_running_app()
        if app and hasattr(app, 'root'):
            app.root.current = 'login'
    
    def _delete_account(self, instance):
        """Elimina la cuenta del usuario actual"""
        # Mostrar confirmación antes de eliminar
        from kivy.uix.popup import Popup
        from kivy.uix.boxlayout import BoxLayout
        from kivy.uix.label import Label
        from kivy.uix.button import Button
        
        content = BoxLayout(orientation='vertical', spacing=10, padding=20)
        content.add_widget(Label(
            text='¿Estás seguro de que quieres eliminar tu cuenta?\nEsta acción no se puede deshacer.',
            text_size=(300, None),
            halign='center'
        ))
        
        buttons = BoxLayout(orientation='horizontal', spacing=10, size_hint_y=None, height=40)
        
        cancel_btn = Button(text='Cancelar')
        confirm_btn = Button(text='Eliminar', background_color=(0.9, 0.2, 0.2, 1))
        
        popup = Popup(
            title='Confirmar eliminación',
            content=content,
            size_hint=(0.8, 0.4)
        )
        
        def confirm_delete(btn):
            success, message = self.data_manager.delete_user()
            popup.dismiss()
            if success:
                self.show_popup("Cuenta eliminada", message)
                # Obtener el ScreenManager y volver al login
                from kivy.app import App
                app = App.get_running_app()
                if hasattr(app, 'root') and hasattr(app.root, 'current'):
                    app.root.current = 'login'
            else:
                self.show_popup("Error", message)
        
        confirm_btn.bind(on_press=confirm_delete)
        cancel_btn.bind(on_press=popup.dismiss)
        
        buttons.add_widget(cancel_btn)
        buttons.add_widget(confirm_btn)
        content.add_widget(buttons)
        
        popup.open()
        parent = self.parent
        while parent and not hasattr(parent, 'current'):
            parent = parent.parent
        if parent:
            parent.current = 'login'
    
    def _create_profile_header(self) -> BoxLayout:
        """Crea el header con foto de perfil estilo Discord - banner ancho completo"""
        from kivy.uix.floatlayout import FloatLayout
        
        header = FloatLayout(
            size_hint_y=None,
            height=160,
            size_hint_x=1  # Ancho completo
        )
        
        # Asegurar que el header esté por debajo del botón del menú
        # El botón del menú estará en el header de main_screen que está por encima
        
        # Banner superior (color sólido) - ANCHO COMPLETO, sin padding
        banner = BoxLayout(
            size_hint=(1, 1),
            pos_hint={'x': 0, 'y': 0}
        )
        with banner.canvas.before:
            Color(*self.theme.PURPLE)
            self.banner_bg = Rectangle(size=banner.size, pos=banner.pos)
        banner.bind(
            pos=lambda i, v: setattr(self.banner_bg, 'pos', i.pos),
            size=lambda i, v: setattr(self.banner_bg, 'size', i.size)
        )
        
        # Widget para la foto circular - centrado horizontalmente, superpuesto al banner
        photo_widget = Widget(
            size_hint=(None, None),
            size=(124, 124),  # Incluye borde de 2px
            pos_hint={'center_x': 0.5, 'center_y': 0.5}
        )
        
        # Borde blanco exterior
        with photo_widget.canvas.after:
            Color(1, 1, 1, 1)
            self.photo_border = Ellipse(
                size=(124, 124),
                pos=(photo_widget.x, photo_widget.y)
            )
        
        # Fondo placeholder (morado claro) - círculo interior
        with photo_widget.canvas.before:
            Color(*self.theme.PURPLE, 0.3)
            self.photo_bg = Ellipse(
                size=(120, 120),
                pos=(photo_widget.x + 2, photo_widget.y + 2)
            )
        
        # Contenedor para la imagen (se recortará con stencil)
        image_container = Widget(
            size_hint=(None, None),
            size=(120, 120),
            pos_hint={'center_x': 0.5, 'center_y': 0.5}
        )
        
        # Stencil para recortar la imagen en forma circular
        with image_container.canvas:
            StencilPush()
            Color(1, 1, 1, 1)
            self.photo_stencil = Ellipse(
                size=(120, 120),
                pos=(image_container.x, image_container.y)
            )
            StencilUse()
            StencilPop()
        
        # Bindings para actualizar posiciones
        photo_widget.bind(
            pos=self._update_photo_canvas,
            size=self._update_photo_canvas
        )
        
        image_container.bind(
            pos=self._update_image_stencil,
            size=self._update_image_stencil
        )
        
        # Guardar referencias
        self.photo_widget = photo_widget
        self.image_container = image_container
        self.photo_box = photo_widget  # Mantener compatibilidad
        
        header.add_widget(banner)
        header.add_widget(photo_widget)
        header.add_widget(image_container)
        
        return header
    
    def _update_photo_canvas(self, instance, value):
        """Actualiza la posición del canvas de la foto"""
        if hasattr(self, 'photo_border'):
            self.photo_border.pos = (instance.x, instance.y)
        if hasattr(self, 'photo_bg'):
            self.photo_bg.pos = (instance.x + 2, instance.y + 2)
    
    def _update_image_stencil(self, instance, value):
        """Actualiza la posición del stencil de la imagen"""
        if hasattr(self, 'photo_stencil'):
            self.photo_stencil.pos = (instance.x, instance.y)
        if hasattr(self, 'photo_image_rect'):
            # Actualizar posición de la imagen si existe
            tex_width, tex_height = self.photo_image_rect.texture.size if hasattr(self.photo_image_rect, 'texture') and self.photo_image_rect.texture else (120, 120)
            target_size = 120
            scale_x = target_size / tex_width if tex_width > 0 else 1
            scale_y = target_size / tex_height if tex_height > 0 else 1
            scale = max(scale_x, scale_y)
            new_width = tex_width * scale
            new_height = tex_height * scale
            offset_x = (new_width - target_size) / 2
            offset_y = (new_height - target_size) / 2
            self.photo_image_rect.pos = (instance.x - offset_x, instance.y - offset_y)
            self.photo_image_rect.size = (new_width, new_height)
    
    def _create_info_section(self) -> BoxLayout:
        """Crea la sección de objetivo del usuario - en un cuadro responsivo"""
        info = BoxLayout(
            orientation='vertical',
            size_hint_y=None,
            height=90,  # Altura inicial - se ajustará dinámicamente
            spacing=12,  # Más espacio entre título y contenido
            padding=[0, 10, 0, 0]  # Más padding arriba
        )
        
        # Label "Objetivo" más grande y a la izquierda (como "Add a bio" en Discord)
        objetivo_title_label = ModernLabel(
            text='Objetivo',
            label_type='subtitle',  # Más grande (subtitle en lugar de normal)
            size_hint_y=None,
            height=35  # Más altura
        )
        objetivo_title_label.color = self.theme.TEXT_PRIMARY  # Negro
        objetivo_title_label.halign = 'left'
        objetivo_title_label.valign = 'bottom'
        info.add_widget(objetivo_title_label)
        
        # Cuadro contenedor para el objetivo
        objetivo_card = BoxLayout(
            orientation='vertical',
            size_hint_y=None,
            height=64,  # Altura inicial (40px label + 24px padding)
            padding=[12, 12, 12, 12],
            spacing=0
        )
        
        # Fondo del cuadro (card)
        with objetivo_card.canvas.before:
            Color(*self.theme.BG_CARD)  # Fondo blanco/gris claro
            self.objetivo_card_bg = RoundedRectangle(
                size=objetivo_card.size,
                pos=objetivo_card.pos,
                radius=[AppConfig.BORDER_RADIUS_MEDIUM]
            )
        
        objetivo_card.bind(
            pos=lambda i, v: setattr(self.objetivo_card_bg, 'pos', i.pos) if hasattr(self, 'objetivo_card_bg') else None,
            size=lambda i, v: setattr(self.objetivo_card_bg, 'size', i.size) if hasattr(self, 'objetivo_card_bg') else None
        )
        
        # Objetivo del usuario - dentro del cuadro
        self.objetivo_label = ModernLabel(
            text='Sin objetivo definido',
            label_type='normal',
            size_hint_y=None,
            height=40  # Altura inicial mínima
        )
        self.objetivo_label.color = self.theme.TEXT_PRIMARY
        self.objetivo_label.halign = 'left'
        self.objetivo_label.valign = 'top'
        
        # Guardar referencia al card para actualizaciones
        self.objetivo_card = objetivo_card
        
        # Calcular ancho disponible (responsivo)
        def update_objetivo_size(*args):
            if not hasattr(self, 'objetivo_label') or not hasattr(self, 'objetivo_card'):
                return
            
            available_width = self.width - 54 if self.width > 0 else 300  # Descontar padding del contenedor (15*2) + padding del card (12*2)
            # Limitar ancho máximo para mejor legibilidad (máximo ~170 caracteres)
            max_width = 330  # Aproximadamente para 170 caracteres con fuente pequeña
            self.objetivo_label.text_size = (min(available_width, max_width), None)
            self.objetivo_label.texture_update()
            
            # Ajustar altura del label según el contenido
            if self.objetivo_label.texture:
                text_height = self.objetivo_label.texture.height
                # Altura mínima y máxima
                min_height = 40
                max_height = 200  # Altura máxima para ~170 caracteres en múltiples líneas
                label_height = max(min_height, min(text_height + 10, max_height))
                self.objetivo_label.height = label_height
                self.objetivo_card.height = label_height + 24  # Altura del label + padding
                # Actualizar altura del contenedor info también
                info.height = 35 + 12 + self.objetivo_card.height + 10  # título + spacing + card + padding
        
        # Vincular cambios de tamaño para responsividad
        self.bind(width=update_objetivo_size)
        
        objetivo_card.add_widget(self.objetivo_label)
        info.add_widget(objetivo_card)
        
        # Vincular después de agregar el label
        self.objetivo_label.bind(text=update_objetivo_size)
        
        # Actualizar tamaño inicial después de un pequeño delay
        from kivy.clock import Clock
        Clock.schedule_once(lambda dt: update_objetivo_size(), 0.1)
        
        return info
    
    def _create_imc_section(self) -> BoxLayout:
        """Crea la sección de calculadora IMC - tamaño aumentado para mejor visualización"""
        imc_layout = BoxLayout(
            orientation='vertical',
            size_hint_y=None,
            height=300,  # Aumentado de 240 a 300
            spacing=12,  # Aumentado de 8 a 12
            padding=[15, 12, 15, 15]  # Padding aumentado
        )
        
        # Fondo de la sección
        with imc_layout.canvas.before:
            Color(*self.theme.BG_CARD)
            self.imc_bg = Rectangle(size=imc_layout.size, pos=imc_layout.pos)
        
        imc_layout.bind(
            pos=lambda i, v: setattr(self.imc_bg, 'pos', i.pos),
            size=lambda i, v: setattr(self.imc_bg, 'size', i.size)
        )
        
        # Título - tamaño aumentado
        title = ModernLabel(
            text='Calculadora IMC',
            label_type='subtitle',
            size_hint_y=None,
            height=40  # Aumentado de 30 a 40
        )
        title.color = self.theme.PURPLE
        title.halign = 'left'
        title.valign = 'middle'
        
        # Formulario IMC - altura aumentada
        form = GridLayout(
            cols=2, 
            spacing=12,  # Aumentado de 10 a 12
            size_hint_y=None, 
            height=120,  # Aumentado de 100 a 120
            padding=[0, 8, 0, 8]  # Padding aumentado
        )
        
        form.add_widget(ModernLabel(text='Altura (cm):', label_type='small', size_hint_x=0.35))
        self.altura_input = ModernTextInput(hint_text='180', input_filter='float')
        form.add_widget(self.altura_input)
        
        form.add_widget(ModernLabel(text='Peso (kg):', label_type='small', size_hint_x=0.35))
        self.peso_input = ModernTextInput(hint_text='70', input_filter='float')
        form.add_widget(self.peso_input)
        
        # Botón calcular - altura aumentada
        calc_btn = ModernButton(
            text='Calcular IMC',
            button_type='primary',
            size_hint_y=None,
            height=50  # Aumentado de 45 a 50
        )
        calc_btn.bind(on_press=lambda x: self.calculate_imc())
        
        # Resultado - altura aumentada para evitar corte
        self.imc_label = ModernLabel(
            text='IMC: -',
            label_type='subtitle',
            size_hint_y=None,
            height=60,  # Aumentado de 50 a 60
            text_size=(None, None)
        )
        self.imc_label.color = self.theme.PINK_DARK
        self.imc_label.halign = 'center'
        self.imc_label.valign = 'middle'
        self.imc_label.bind(texture_size=self.imc_label.setter('text_size'))
        
        imc_layout.add_widget(title)
        imc_layout.add_widget(form)
        imc_layout.add_widget(calc_btn)
        imc_layout.add_widget(self.imc_label)
        
        return imc_layout
    
    def open_edit_dialog(self, instance) -> None:
        """Abre el diálogo de edición de perfil"""
        content = BoxLayout(
            orientation='vertical',
            spacing=12,
            padding=15
        )
        
        # Botón cambiar foto
        photo_btn = ModernButton(
            text='📷 Cambiar Foto de Perfil',
            button_type='outline',
            size_hint_y=None,
            height=45
        )
        photo_btn.bind(on_press=lambda x: self.select_image(edit_popup))
        
        # Input nombre
        content.add_widget(ModernLabel(text='Nombre de Usuario', label_type='small', size_hint_y=None, height=25))
        nombre_input = ModernTextInput(hint_text='Tu nombre', size_hint_y=None, height=45)
        nombre_input.text = self.nombre_label.text if self.nombre_label.text != 'Sin nombre' else ''
        
        # Input objetivo - multiline y limitado a 170 caracteres
        objetivo_label_container = BoxLayout(orientation='horizontal', size_hint_y=None, height=25)
        objetivo_title = ModernLabel(text='Objetivo (máx. 170 caracteres)', label_type='small', size_hint_x=1)
        objetivo_label_container.add_widget(objetivo_title)
        content.add_widget(objetivo_label_container)
        
        objetivo_input = ModernTextInput(
            hint_text='Tu objetivo (máximo 170 caracteres)',
            multiline=True,
            size_hint_y=None,
            height=100  # Más alto para múltiples líneas
        )
        objetivo_text = self.objetivo_label.text if self.objetivo_label.text != 'Sin objetivo definido' else ''
        objetivo_input.text = objetivo_text[:170] if len(objetivo_text) > 170 else objetivo_text
        
        # Limitar entrada a 170 caracteres
        original_text = objetivo_input.text
        def limit_text(instance, value):
            if len(instance.text) > 170:
                instance.text = instance.text[:170]
        
        objetivo_input.bind(text=limit_text)
        
        # Botones
        btn_layout = BoxLayout(size_hint_y=None, height=50, spacing=10)
        
        save_btn = ModernButton(text='Guardar', button_type='success')
        cancel_btn = ModernButton(text='Cancelar', button_type='danger')
        
        btn_layout.add_widget(save_btn)
        btn_layout.add_widget(cancel_btn)
        
        content.add_widget(photo_btn)
        content.add_widget(nombre_input)
        content.add_widget(objetivo_input)
        content.add_widget(btn_layout)
        
        edit_popup = Popup(
            title='Editar Perfil',
            content=content,
            size_hint=(0.9, None),
            height=400
        )
        
        def on_save(btn):
            self.save_profile_data(
                nombre_input.text,
                objetivo_input.text
            )
            edit_popup.dismiss()
        
        save_btn.bind(on_press=on_save)
        cancel_btn.bind(on_press=edit_popup.dismiss)
        
        edit_popup.open()
    
    def select_image(self, parent_popup) -> None:
        """Abre selector de imagen de galería"""
        content = BoxLayout(orientation='vertical', spacing=10)
        
        # Detectar plataforma para establecer ruta inicial
        if sys.platform == 'win32':
            initial_path = 'C:\\'
        else:
            initial_path = '/'
        
        file_chooser = FileChooserIconView(
            filters=['*.png', '*.jpg', '*.jpeg', '*.gif'],
            path=initial_path
        )
        
        btn_layout = BoxLayout(size_hint_y=None, height=50, spacing=10, padding=10)
        
        select_btn = ModernButton(text='Seleccionar', button_type='success')
        cancel_btn = ModernButton(text='Cancelar', button_type='danger')
        
        btn_layout.add_widget(select_btn)
        btn_layout.add_widget(cancel_btn)
        
        content.add_widget(file_chooser)
        content.add_widget(btn_layout)
        
        image_popup = Popup(
            title='Seleccionar Foto de Perfil',
            content=content,
            size_hint=(0.95, 0.9)
        )
        
        def on_select(btn):
            if file_chooser.selection:
                self.profile_image_path = file_chooser.selection[0]
                self.update_profile_image()
                self.show_popup("✓ Éxito", "Foto seleccionada correctamente")
                image_popup.dismiss()
            else:
                self.show_popup("Aviso", "No seleccionaste ninguna imagen")
        
        select_btn.bind(on_press=on_select)
        cancel_btn.bind(on_press=image_popup.dismiss)
        
        image_popup.open()
    
    def update_profile_image(self) -> None:
        """Actualiza la imagen de perfil en la UI con formato circular"""
        if not self.profile_image_path or not hasattr(self, 'image_container'):
            return
        
        # Limpiar canvas anterior
        self.image_container.canvas.clear()
        
        # Recrear el stencil y la imagen
        try:
            from kivy.core.image import Image as CoreImage
            
            # Cargar imagen
            img = CoreImage(self.profile_image_path)
            texture = img.texture
            
            # Ajustar textura para que cubra completamente el círculo (cover mode)
            tex_width, tex_height = texture.size
            target_size = 120
            
            # Calcular escala para cubrir completamente el área (cover)
            scale_x = target_size / tex_width if tex_width > 0 else 1
            scale_y = target_size / tex_height if tex_height > 0 else 1
            scale = max(scale_x, scale_y)  # Usar el mayor para cubrir todo
            
            # Calcular nuevo tamaño
            new_width = tex_width * scale
            new_height = tex_height * scale
            
            # Calcular offset para centrar (la imagen será más grande que el círculo)
            offset_x = (new_width - target_size) / 2
            offset_y = (new_height - target_size) / 2
            
            # Dibujar con stencil para recorte circular
            with self.image_container.canvas:
                # Stencil para recortar en círculo
                StencilPush()
                Color(1, 1, 1, 1)
                Ellipse(
                    size=(target_size, target_size),
                    pos=(self.image_container.x, self.image_container.y)
                )
                StencilUse()
                
                # Dibujar la imagen (más grande para cubrir todo)
                Color(1, 1, 1, 1)
                self.photo_image_rect = Rectangle(
                    texture=texture,
                    size=(new_width, new_height),
                    pos=(
                        self.image_container.x - offset_x,
                        self.image_container.y - offset_y
                    )
                )
                
                StencilPop()
            
            # Guardar offset para actualizaciones futuras
            self._image_offset_x = offset_x
            self._image_offset_y = offset_y
            self._image_target_size = target_size
            
            # Actualizar cuando cambie la posición
            def update_image_pos(instance, value):
                if hasattr(self, 'photo_image_rect') and hasattr(self, '_image_offset_x'):
                    # Recrear el canvas con la nueva posición
                    self.image_container.canvas.clear()
                    with self.image_container.canvas:
                        StencilPush()
                        Color(1, 1, 1, 1)
                        Ellipse(
                            size=(self._image_target_size, self._image_target_size),
                            pos=(instance.x, instance.y)
                        )
                        StencilUse()
                        Color(1, 1, 1, 1)
                        self.photo_image_rect.pos = (
                            instance.x - self._image_offset_x,
                            instance.y - self._image_offset_y
                        )
                        StencilPop()
            
            # Desvincular bindings anteriores si existen
            if hasattr(self, '_image_pos_binding'):
                self.image_container.unbind(pos=self._image_pos_binding)
            
            self._image_pos_binding = update_image_pos
            self.image_container.bind(pos=update_image_pos)
            
        except Exception as e:
            print(f"Error cargando imagen: {e}")
            import traceback
            traceback.print_exc()
            # Si falla, mantener el placeholder
    
    def _on_widget_visible(self) -> None:
        """Se ejecuta cuando el widget es visible - carga la imagen si existe"""
        if self.profile_image_path and hasattr(self, 'image_container'):
            from kivy.clock import Clock
            Clock.schedule_once(lambda dt: self.update_profile_image(), 0.1)
    
    def load_profile(self) -> None:
        """Carga el perfil del usuario desde la base de datos"""
        # Limpiar datos previos primero
        self.profile_image_path = None
        
        user_data = self.data_manager.get_current_user_data()
        if user_data and user_data.get('profile'):
            profile = user_data['profile']
            
            # Cargar nombre
            nombre = profile.get('nombre', '').strip()
            if hasattr(self, 'nombre_label'):
                self.nombre_label.text = nombre if nombre else 'Sin nombre'
            
            # Cargar objetivo - limitar a 170 caracteres
            objetivo = profile.get('objetivo', '').strip()
            if hasattr(self, 'objetivo_label'):
                if objetivo:
                    # Limitar a 170 caracteres
                    objetivo_limitado = objetivo[:170] if len(objetivo) > 170 else objetivo
                    self.objetivo_label.text = objetivo_limitado
                else:
                    self.objetivo_label.text = 'Sin objetivo definido'
            
            # Cargar altura y peso para IMC - limpiar si no hay datos
            altura = profile.get('altura')
            peso = profile.get('peso')
            
            if hasattr(self, 'altura_input'):
                if altura and altura > 0:
                    self.altura_input.text = str(altura)
                else:
                    self.altura_input.text = ''
            
            if hasattr(self, 'peso_input'):
                if peso and peso > 0:
                    self.peso_input.text = str(peso)
                else:
                    self.peso_input.text = ''
            
            # Limpiar imagen si no hay photo_path
            if hasattr(self, 'image_container'):
                self.image_container.canvas.clear()
            
            # Cargar foto de perfil solo si existe
            photo_path = profile.get('photo_path')
            if photo_path and photo_path.strip():
                self.profile_image_path = photo_path
                # Cargar imagen después de que el widget esté renderizado
                from kivy.clock import Clock
                Clock.schedule_once(lambda dt: self.update_profile_image(), 0.3)
            else:
                # Asegurar que no haya foto si no hay ruta
                self.profile_image_path = None
                if hasattr(self, 'image_container'):
                    self.image_container.canvas.clear()
            
            # Calcular IMC solo si hay datos válidos
            if hasattr(self, 'altura_input') and hasattr(self, 'peso_input'):
                if hasattr(self, 'imc_label'):
                    if self.altura_input.text and self.peso_input.text:
                        try:
                            # Intentar calcular solo si ambos valores son válidos
                            float(self.altura_input.text)
                            float(self.peso_input.text)
                            self.calculate_imc()
                        except ValueError:
                            self.imc_label.text = 'IMC: -'
                    else:
                        self.imc_label.text = 'IMC: -'
        else:
            # Si no hay datos de usuario, inicializar valores por defecto
            if hasattr(self, 'nombre_label'):
                self.nombre_label.text = 'Sin nombre'
            if hasattr(self, 'objetivo_label'):
                self.objetivo_label.text = 'Sin objetivo definido'
            if hasattr(self, 'altura_input'):
                self.altura_input.text = ''
            if hasattr(self, 'peso_input'):
                self.peso_input.text = ''
            if hasattr(self, 'imc_label'):
                self.imc_label.text = 'IMC: -'
            if hasattr(self, 'image_container'):
                self.image_container.canvas.clear()
            self.profile_image_path = None
    
    def save_profile_data(self, nombre: str, objetivo: str) -> None:
        """Guarda los datos del perfil (nombre, objetivo, foto) - limita objetivo a 170 caracteres"""
        try:
            # Obtener datos actuales del perfil
            user_data = self.data_manager.get_current_user_data()
            current_profile = user_data.get('profile', {}) if user_data else {}
            
            # Limitar objetivo a 170 caracteres
            objetivo_limitado = objetivo.strip()[:170] if len(objetivo.strip()) > 170 else objetivo.strip()
            
            # Actualizar solo nombre, objetivo y foto (mantener altura/peso)
            profile_data = {
                'nombre': nombre.strip(),
                'objetivo': objetivo_limitado,
                'altura': current_profile.get('altura', 0.0),
                'peso': current_profile.get('peso', 0.0),
                'photo_path': self.profile_image_path
            }
            
            success = self.data_manager.update_user_data('profile', profile_data)
            
            if success:
                # Actualizar UI
                self.nombre_label.text = nombre.strip() if nombre.strip() else 'Sin nombre'
                objetivo_text = objetivo_limitado if objetivo_limitado else 'Sin objetivo definido'
                self.objetivo_label.text = objetivo_text
                self.show_popup("✓ Éxito", "Perfil actualizado correctamente")
            else:
                self.show_popup("✗ Error", "No se pudo guardar el perfil")
        except Exception as e:
            self.show_popup("✗ Error", f"Error al guardar: {str(e)}")
    
    def calculate_imc(self) -> None:
        """Calcula, muestra y guarda el IMC"""
        try:
            altura_text = self.altura_input.text.strip()
            peso_text = self.peso_input.text.strip()
            
            if not altura_text or not peso_text:
                self.imc_label.text = 'IMC: -'
                return
            
            altura = float(altura_text) / 100  # Convertir cm a metros
            peso = float(peso_text)
            
            if altura <= 0 or peso <= 0:
                self.show_popup("Error", "Altura y peso deben ser mayores a 0")
                self.imc_label.text = 'IMC: Error'
                return
            
            # Calcular IMC
            imc = peso / (altura ** 2)
            categoria = self._get_imc_categoria(imc)
            self.imc_label.text = f'IMC: {imc:.1f} ({categoria})'
            
            # Guardar altura y peso en el perfil
            self._save_imc_data(float(altura_text), peso)
            
        except ValueError:
            self.show_popup("Error", "Ingresa valores numéricos válidos")
            self.imc_label.text = 'IMC: Error'
        except ZeroDivisionError:
            self.imc_label.text = 'IMC: Error'
    
    def _save_imc_data(self, altura: float, peso: float) -> None:
        """Guarda los datos de altura y peso"""
        try:
            user_data = self.data_manager.get_current_user_data()
            current_profile = user_data.get('profile', {}) if user_data else {}
            
            # Actualizar solo altura y peso (mantener nombre, objetivo, foto)
            profile_data = {
                'nombre': current_profile.get('nombre', ''),
                'objetivo': current_profile.get('objetivo', ''),
                'altura': altura,
                'peso': peso,
                'photo_path': current_profile.get('photo_path', self.profile_image_path)
            }
            
            self.data_manager.update_user_data('profile', profile_data)
        except Exception as e:
            print(f"Error guardando datos IMC: {e}")
    
    def _get_imc_categoria(self, imc: float) -> str:
        """Determina la categoría del IMC según estándares OMS"""
        if imc < 18.5:
            return "Bajo peso"
        elif imc < 25:
            return "Normal"
        elif imc < 30:
            return "Sobrepeso"
        else:
            return "Obesidad"

