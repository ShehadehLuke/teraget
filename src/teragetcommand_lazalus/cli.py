import typer
from teragetcommand.teraget import teraget

app = typer.Typer()
app.command()(teraget)

if __name__ == "__main__":
    app()