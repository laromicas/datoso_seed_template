"""The definition of the seed."""
from datoso.seed import DatInfo, FetchContext, NameContext, NameParts, SeedDefinition, Source, split_name

from datoso_seed_template import __description__, __version__

URL = 'https://example.org/dats.zip'


def name(dat: DatInfo, _ctx: NameContext) -> NameParts:
    """Say what a DAT is; datoso finds its place. Here the names are ``<company> - <system>``."""
    company, system = split_name(dat.name)
    return NameParts(company=company, system=system, date=dat.header.get('date'))


def fetch(ctx: FetchContext) -> None:
    """Download the DATs into ``dats/`` (with sub-folders: one ``Source`` for each)."""
    ctx.extract(ctx.download(URL))


SEED = SeedDefinition(
    name='template', prefix='template', description=__description__, version=__version__,
    fetch=fetch,
    sources=(Source(folder='', namer=name),),
    # How ``datoso import`` knows its DATs: be precise, the rules of every seed compete
    rules=({'name': 'Template', 'key': 'homepage', 'operator': 'contains', 'value': 'example.org'},),
)
