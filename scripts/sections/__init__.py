"""Each section module exposes build(theme, data) -> {asset_name: svg}."""
from sections import buttons, hero

SECTIONS = [hero.build, buttons.build]
