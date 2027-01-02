# Campaign files: what we know (for Octavius)

`knowledge/files/file_types.md` says that we have neither an example nor a reference for `.aoe2campaign`. Now there is a reference: [aoe2-campaign-parser](https://github.com/bangbang93/aoe2-campaign-parser) by bangbang93 (MIT, TypeScript, seen at b8a7c5c). Still no example.

**What its code says.** A campaign is a container of whole scenarios. First a mark of four bytes that begins with `1` or `2`, then the name of the campaign (256 bytes), the number of scenarios, for each its length, its place in the file and two names, and then the scenarios themselves. Kind `2` has an extra list of numbers after the mark and names of varying length.

**What we tried, 2 January 2027.**
- Kind 1, a made-up campaign without scenarios: read and written back byte for byte.
- Kind 2, likewise: reading works. Writing is **faulty**: the list of numbers is counted one too high, and the tool cannot read its own file again.
- A scenario of the Definitive Edition, 1.41 (from the Tetris project): it does not open. The code knows scenarios only up to the old games, and it opens every scenario when it opens a campaign.

**So:** useful as a description of the container, not as a tool for campaigns of the Definitive Edition. No lessons until we have tried our own reader on a real `.aoe2campaign`.
