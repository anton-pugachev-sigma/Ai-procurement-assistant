from dataclasses import dataclass, field

from src.services.catalog import Catalog
from src.services.purchase import Purchase


@dataclass
class AgentDeps:
    """Зависимости, передаваемые в инструменты Pydantic AI агента."""

    catalog: Catalog = field(default_factory=Catalog)
    purchase: Purchase = field(default_factory=Purchase)
