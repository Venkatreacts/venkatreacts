"""Each section module exposes build(theme, data) -> {asset_name: svg}."""
from sections import buttons, hero, patches, terminal

SECTIONS = [hero.build, buttons.build, terminal.build, patches.build]
