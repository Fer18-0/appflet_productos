from app.components.popup import show_popup, show_popup_auto_close,show_snackbar,confirm_dialog
import flet as ft
from app.styles.estilos import Buttons,Card,Colors,Textos, inputs

def home_view(page:ft.Page):
    titulo = ft.Text("Mi tiendita SJR", style=Textos.H1)
    subtitulo= ft.Text("Registro de productos", style=Textos.H2)
    nombre=ft.TextField(label="Nombre del producto", **inputs.INPUT_PRIMARY)
    precio=ft.TextField(label="Precio", **inputs.INPUT_PRIMARY)
    cantidad=ft.TextField(label="Cantidad", **inputs.INPUT_PRIMARY)

    async def on_click(e):
        titulo="Guardar producto"

        p=float(precio.value)
        c=int(cantidad.value)
        t=p*c
        mensaje=f"Producto: {nombre.value}\n, Precio: {precio.value}\n, Cantidad: {cantidad.value}\n, Total: {t}"
        print(mensaje)
     #await show_popup(page,titulo,mensaje,bgcolor=Colors.BLACK,txtcolor=Colors.WHITE)
     #await show_popup_auto_close(page,titulo,mensaje,bgcolor=Colors.BLACK,txtcolor=Colors.WHITE, seconds=1)
     #await show_snackbar(page,titulo,mensaje,bgcolor=Colors.BLACK,txtcolor=Colors.WHITE)
        await confirm_dialog(page,titulo,mensaje,ejecutar_confirm_dialog,bgcolor=Colors.BLACK,txtcolor=Colors.WHITE)
     
    
    def ejecutar_confirm_dialog():
        print("Producto guardado")

    btn=ft.Button("Guardar producto", style=Buttons.BUTTON_PRIMARY,on_click=on_click)

    columna = ft.Column(
        controls=[titulo, subtitulo, nombre, precio, cantidad, btn],
       spacing=16      
    )

    card=ft.Container(content=columna, **Card.tarjeta)

    return ft.Container(
        padding=10,
        alignment=ft.Alignment(0,0), #primer num es vertical y el segundo horizontal
        content=card
    )
    
