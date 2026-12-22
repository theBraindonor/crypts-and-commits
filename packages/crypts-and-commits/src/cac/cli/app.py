import typer
from typer.core import TyperGroup

from cac.cli.bootstrap import app as bootstrap_app
from cac.cli.boss import app as boss_app
from cac.cli.campaign import app as campaign_app
from cac.cli.common import configure_output_encoding, handle_closed_pipes
from cac.cli.docs import app as docs_app
from cac.cli.encounter import app as encounter_app
from cac.cli.index import app as index_app
from cac.cli.lore import app as lore_app
from cac.cli.prime import app as prime_app
from cac.cli.quest import app as quest_app
from cac.cli.region import app as region_app
from cac.cli.ruling import app as ruling_app
from cac.cli.rumor import app as rumor_app
from cac.cli.travel import app as travel_app
from cac.cli.wanderer import app as wanderer_app
from cac.cli.world import app as world_app


class CacGroup(TyperGroup):
    """The root command. Closed pipes are handled here because --help and usage errors never reach the callback."""

    def main(self, *args, **kwargs):
        handle_closed_pipes()
        return super().main(*args, **kwargs)


app = typer.Typer(
    name="cac",
    cls=CacGroup,
    help="Crypts and Commits CLI.",
    context_settings={"help_option_names": ["-h", "--help"]},
)
app.add_typer(bootstrap_app, name="bootstrap")
app.add_typer(boss_app, name="boss")
app.add_typer(campaign_app, name="campaign")
app.add_typer(docs_app, name="docs")
app.add_typer(encounter_app, name="encounter")
app.add_typer(index_app, name="index")
app.add_typer(lore_app, name="lore")
app.add_typer(prime_app, name="prime")
app.add_typer(quest_app, name="quest")
app.add_typer(region_app, name="region")
app.add_typer(rumor_app, name="rumor")
app.add_typer(ruling_app, name="ruling")
app.add_typer(travel_app, name="travel")
app.add_typer(wanderer_app, name="wanderer")
app.add_typer(world_app, name="world")


@app.callback()
def main() -> None:
    """Crypts and Commits - a Coding Assistant Continuity Framework."""
    configure_output_encoding()
