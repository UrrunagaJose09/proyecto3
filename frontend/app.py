import flet as ft
import requests

def main(page: ft.Page):
    page.title = "Analizador Computacional Gauss-Seidel"
    page.theme_mode = ft.ThemeMode.DARK
    page.scroll = "adaptive"

    # =========================
    # CAMPOS
    # =========================
    def campo(nombre, valor):
        return ft.TextField(
            label=nombre,
            value=valor,
            width=90,
            height=55,
            text_align=ft.TextAlign.CENTER
        )

    a11 = campo("A11", "5")
    a12 = campo("A12", "2")
    a13 = campo("A13", "1")
    a21 = campo("A21", "1")
    a22 = campo("A22", "4")
    a23 = campo("A23", "2")
    a31 = campo("A31", "1")
    a32 = campo("A32", "2")
    a33 = campo("A33", "5")

    b1 = campo("b1", "11")
    b2 = campo("b2", "15")
    b3 = campo("b3", "20")

    tolerancia = campo("Tol", "0.00001")
    max_iter = campo("Iter", "50")

    # =========================
    # RESULTADOS
    # =========================
    solucion = ft.Text("", size=18, weight=ft.FontWeight.BOLD)
    iteraciones = ft.Text("")
    condicion = ft.Text("")
    estabilidad = ft.Text("")
    error = ft.Text("")

    lista = ft.ListView(expand=True, spacing=10)

    # =========================
    # FUNCIÓN RESOLVER
    # =========================
    def resolver(e):
        error.value = ""
        solucion.value = ""
        iteraciones.value = ""
        condicion.value = ""
        estabilidad.value = ""
        lista.controls.clear()

        datos = {
            "matrix": [
                [float(a11.value), float(a12.value), float(a13.value)],
                [float(a21.value), float(a22.value), float(a23.value)],
                [float(a31.value), float(a32.value), float(a33.value)]
            ],
            "vector": [
                float(b1.value),
                float(b2.value),
                float(b3.value)
            ],
            "tol": float(tolerancia.value),
            "max_iter": int(max_iter.value)
        }

        try:
            respuesta = requests.post(
                "http://backend:8000/api/gauss-seidel",
                json=datos,
                timeout=10
            )
            resultado = respuesta.json()

            if resultado.get("exito"):
                if resultado.get("converge"):
                    solucion.value = f"✅ Solución: {resultado['solucion']}"
                    solucion.color = "green"
                else:
                    solucion.value = f"⚠ No convergió: {resultado['solucion']}"
                    solucion.color = "orange"

                iteraciones.value = f"Iteraciones: {resultado['iteraciones']}"
                condicion.value = f"Número de condición: {resultado['numero_condicion']}"
                estabilidad.value = f"Estado: {resultado['clasificacion']}"

                for paso in resultado["traza"]:
                    lista.controls.append(
                        ft.Card(
                            content=ft.Container(
                                padding=10,
                                content=ft.Column(
                                    [
                                        ft.Text(f"Iteración {paso['k']}", weight=ft.FontWeight.BOLD),
                                        ft.Text(f"X = {paso['x']}"),
                                        ft.Text(f"Y = {paso['y']}"),
                                        ft.Text(f"Z = {paso['z']}")
                                    ],
                                    spacing=5
                                )
                            )
                        )
                    )
            else:
                error.value = resultado.get("error", "Error desconocido")
        except Exception as ex:
            error.value = f"Error de conexión con el backend: {ex}"

        page.update()

    # =========================
    # BOTÓN
    # =========================
    boton = ft.ElevatedButton(
        "Resolver Sistema",
        icon=ft.Icons.PLAY_ARROW,
        on_click=resolver,
        width=260,
        height=55,
    )

    # =========================
    # TARJETA DE ENTRADA
    # =========================
    entrada = ft.Card(
        content=ft.Container(
            padding=20,
            width=380,
            content=ft.Column(
                [
                    ft.Text("Datos del Sistema", size=20, weight=ft.FontWeight.BOLD),
                    ft.Divider(),
                    ft.Text("Matriz A", weight=ft.FontWeight.BOLD),
                    ft.Row([a11, a12, a13]),
                    ft.Row([a21, a22, a23]),
                    ft.Row([a31, a32, a33]),
                    ft.Text("Vector b", weight=ft.FontWeight.BOLD),
                    ft.Row([b1, b2, b3]),
                    ft.Divider(),
                    ft.Row([tolerancia, max_iter]),
                    ft.Container(height=10),
                    boton
                ],
                spacing=10
            )
        )
    )

    # =========================
    # TARJETA RESULTADOS
    # =========================
    resultados = ft.Card(
        content=ft.Container(
            width=340,
            padding=20,
            content=ft.Column(
                [
                    ft.Text("Resultados", size=20, weight=ft.FontWeight.BOLD),
                    ft.Divider(),
                    error, solucion, iteraciones, condicion, estabilidad
                ],
                spacing=10
            )
        )
    )

    # =========================
    # TARJETA HISTORIAL
    # =========================
    historial = ft.Card(
        content=ft.Container(
            width=350,
            height=500,
            padding=20,
            content=ft.Column(
                [
                    ft.Text("Historial de Iteraciones", size=20, weight=ft.FontWeight.BOLD),
                    ft.Divider(),
                    lista
                ]
            )
        )
    )

    # =========================
    # CONTENIDO PRINCIPAL
    # =========================
    logo = ft.Image(src="logo.png", width=180, height=180)

    contenido = ft.Column(
        [
            logo,
            ft.Text(
                "Analizador Computacional\nMétodo de Gauss-Seidel",
                size=32,
                weight=ft.FontWeight.BOLD,
                color="white",
                text_align=ft.TextAlign.CENTER
            ),
            ft.Container(height=15),
            ft.Row(
                [entrada, resultados, historial],
                alignment=ft.MainAxisAlignment.CENTER,
                spacing=30,
                wrap=True
            )
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        scroll=ft.ScrollMode.AUTO
    )

    # =========================
    # FONDO (Compatible Flet 0.85.3)
    # =========================
    page.add(
        ft.Stack(
            [
                ft.Image(
                    src="fondo.png",
                    expand=True
                ),
                ft.Container(
                    content=contenido,
                    padding=25,
                    expand=True,
                )
            ],
            expand=True
        )
    )

if __name__ == "__main__":
    ft.app(
        target=main,
        view=ft.AppView.WEB_BROWSER,
        port=8550,
        host="0.0.0.0",
        assets_dir="assets"
    )
