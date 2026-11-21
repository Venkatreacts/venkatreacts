"""Each section module exposes build(theme, data) -> {asset_name: svg}."""
from sections import buttons, constellation, hero, observatory, patches, stack, terminal

SECTIONS = [hero.build, buttons.build, terminal.build, patches.build, observatory.build,
            constellation.build, stack.build]
