from typing import Union
import typer

app = typer.Typer()

@app.command()
def hello(name: str) -> None:
  print(f"hello {name}")

@app.command()
def goodbye(name: str, formal: bool = False, intro: str | None = None) -> None:
  if intro != None:
    print("test test hehe")
  if formal:
    print(f"goodbye {name}")
  else:
    print(f"bye bye {name}")

if __name__ == "__main__":
  app()
