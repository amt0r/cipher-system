from ui.app import App
from ui.theme import setup_theme


def main():
    setup_theme()
    app = App()
    app.mainloop()


if __name__ == "__main__":
    main()
