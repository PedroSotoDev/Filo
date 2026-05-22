import typer
from filo.commands.hello import hi, bye
from filo.commands.scan import scan
from filo.commands.classify import classify_by_extension

app = typer.Typer(help="Todos los comandos")


app.command(name="hi",help="saludo")(hi)
app.command(name="bye",help="despedida")(bye)
app.command(name="scan",help="escaner de carpetas")(scan)
app.command(name="clasif",help="clasificar por extension")(classify_by_extension)


if __name__ == "__main__":
    app() 