import click
from src.llm_cache import create_app
from src.llm_cache.core.vector_service import get_vector_service

app = create_app()

@click.group()
def cli():
    """Management script for LLM Cache Redis."""
    pass

@cli.command()
def init_index():
    """Initializes the Redis vector search index."""
    with app.app_context():
        service = get_vector_service()
        result = service.init_index()
        click.echo(result)

if __name__ == '__main__':
    cli()
