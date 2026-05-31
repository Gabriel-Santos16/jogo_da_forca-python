import PySimpleGUI as sg
from forca import Jogo


def pedir_palavra():
    layout = [
        [sg.Text("Digite a palavra secreta")],
        [sg.Input(key="-PALAVRA-", password_char="*")],
        [sg.Button("Confirmar"), sg.Button("Cancelar")]
    ]

    janela = sg.Window(
        "Nova Partida",
        layout,
        modal=True
    )

    while True:
        evento, valores = janela.read()

        if evento in (sg.WINDOW_CLOSED, "Cancelar"):
            janela.close()
            return None

        if evento == "Confirmar":

            palavra = valores["-PALAVRA-"].strip().lower()

            if palavra.isalpha():
                janela.close()
                return palavra

            sg.popup_error(
                "Digite apenas letras."
            )


def desenhar_forca(graph, tentativas_restantes):

    graph.erase()

    # Estrutura
    graph.draw_line((20, 20), (20, 180))
    graph.draw_line((20, 180), (100, 180))
    graph.draw_line((100, 180), (100, 150))

    erros = 6 - tentativas_restantes

    if erros >= 1:
        graph.draw_circle((100, 130), 20)

    if erros >= 2:
        graph.draw_line((100, 110), (100, 60))

    if erros >= 3:
        graph.draw_line((100, 95), (75, 80))

    if erros >= 4:
        graph.draw_line((100, 95), (125, 80))

    if erros >= 5:
        graph.draw_line((100, 60), (75, 30))

    if erros >= 6:
        graph.draw_line((100, 60), (125, 30))


def criar_janela(jogo):

    layout = [

        [
            sg.Text(
                "JOGO DA FORCA",
                font=("Arial", 20, "bold")
            )
        ],

        [
            sg.Graph(
                canvas_size=(200, 200),
                graph_bottom_left=(0, 0),
                graph_top_right=(200, 200),
                key="-GRAPH-"
            )
        ],

        [sg.Text("Palavra")],

        [
            sg.Text(
                " ".join(jogo.rascunho),
                key="-PALAVRA_EXIBIDA-",
                font=("Courier New", 24)
            )
        ],

        [sg.Text("Digite uma letra")],

        [
            sg.Input(
                key="-LETRA-",
                size=(3, 1),
                enable_events=True
            ),
            sg.Button("Tentar")
        ],

        [
            sg.Text(
                "Letras usadas:",
                font=("Arial", 10, "bold")
            )
        ],

        [
            sg.Text(
                "",
                key="-USADAS-"
            )
        ]
    ]

    return sg.Window(
        "Jogo da Forca",
        layout,
        finalize=True
    )


def jogar_partida(palavra):

    jogo = Jogo(palavra)

    janela = criar_janela(jogo)

    desenhar_forca(
        janela["-GRAPH-"],
        jogo.ntentativas
    )

    while True:

        evento, valores = janela.read()

        if evento == sg.WINDOW_CLOSED:
            janela.close()
            return None

        # Limita a 1 caractere
        if evento == "-LETRA-":

            texto = valores["-LETRA-"]

            if len(texto) > 1:
                janela["-LETRA-"].update(
                    texto[-1]
                )

        if evento == "Tentar":

            letra = valores["-LETRA-"].lower()

            if len(letra) != 1:
                continue

            jogo.tentar(letra)

            janela["-LETRA-"].update("")

            janela["-PALAVRA_EXIBIDA-"].update(
                " ".join(jogo.rascunho)
            )

            janela["-USADAS-"].update(
                ", ".join(jogo.tentativas)
            )

            desenhar_forca(
                janela["-GRAPH-"],
                jogo.ntentativas
            )

            if jogo.vencido:

                janela.close()

                return (
                    True,
                    "".join(jogo.palavra)
                )

            if jogo.ntentativas <= 0:

                janela.close()

                return (
                    False,
                    "".join(jogo.palavra)
                )


def popup_final(vitoria, palavra):

    if vitoria:

        escolha = sg.popup_yes_no(
            f"Parabéns!\n\n"
            f"Você acertou a palavra:\n"
            f"{palavra}\n\n"
            f"Deseja jogar novamente?",
            title="Vitória"
        )

    else:

        escolha = sg.popup_yes_no(
            f"Você perdeu!\n\n"
            f"A palavra era:\n"
            f"{palavra}\n\n"
            f"Deseja jogar novamente?",
            title="Derrota"
        )

    return escolha == "Yes"


def main():

    while True:

        palavra = pedir_palavra()

        if palavra is None:
            break

        resultado = jogar_partida(palavra)

        if resultado is None:
            break

        vitoria, palavra = resultado

        jogar_novamente = popup_final(
            vitoria,
            palavra
        )

        if not jogar_novamente:
            break


if __name__ == "__main__":
    main()