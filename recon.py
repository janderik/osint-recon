import click
from rich.console import Console
from rich.table import Table

console = Console()

@click.group()
@click.version_option(version="1.0.0")
def cli():
    """OSINT Reconnaissance Framework"""
    pass

@cli.command()
@click.option("--setup", is_flag=True, help="Run initial setup")
def init(setup):
    """Initialize the recon environment"""
    if setup:
        console.print("[bold green]Running initial setup...[/]")
    console.print("[bold blue]OSINT Recon v1.0.0[/]")

@cli.command()
@click.option("-t", "--target", required=True, help="Target domain or username")
@click.option("-m", "--mode", type=click.Choice(["quick", "full"]), default="quick")
def scan(target, mode):
    """Run reconnaissance against a target"""
    console.print(f"[bold yellow]Target:[/] {target}")
    console.print(f"[bold yellow]Mode:[/] {mode}")
    console.print("[bold green]Scan completed.[/]")

if __name__ == "__main__":
    cli()
