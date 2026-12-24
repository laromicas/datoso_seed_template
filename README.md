<!-- template -->
# Template of the datoso seeds

A seed that works, to start a new one from. In the workspace of datoso:

```bash
datoso-dev new-seed <name>      # copies it to datoso_seed_<name> and writes the name everywhere
```

Without the workspace: *Use this template* on GitHub, then put your name in the place of `template` and `Template` in
all files and in the name of the folder `src/datoso_seed_template`, and remove this part, `[tool.datoso-dev]`,
and the `if:` line of `.github/workflows/python-publish.yml` (with it, your seed is never published).

Then follow [Writing a new seed](https://github.com/laromicas/datoso_dev/blob/master/docs/seeds/writing-a-seed.md).

<!-- /template -->
# Datoso Seed Template

A seed of [datoso](https://github.com/laromicas/datoso), which downloads DAT files and organizes them into a
[ROMVault](https://www.romvault.com/) DatRoot. This one has the DATs of Template.

```bash
pip install datoso_seed_template
datoso template --fetch --process
datoso template --help
```

## License

[MIT](LICENSE)
