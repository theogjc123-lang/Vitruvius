# Campaign files: what we know (for Octavius)

`knowledge/files/file_types.md` says that we have neither an example nor a reference for `.aoe2campaign`. Since 2 January 2027 we know of both.

**Real examples.** Three lie in the tests of [genie-rs](https://github.com/SiegeEngineers/genie-rs/tree/default/crates/genie-cpx/test/campaigns) by SiegeEngineers: `acam1.aoe2campaign` and `rcam3.aoe2campaign` (campaigns of the game itself) and `AIImprovementsTest.aoe2campaign`. We do not copy them here: the first two belong to the makers of the game.

**References.**
- genie-rs, `crates/genie-cpx` (GPL-3.0, Rust): reads the container.
- [rge_campaign](https://github.com/withmorten/rge_campaign) by withmorten (C; we found no licence file): lists, unpacks and packs, also for the Definitive Edition.
- [aoe2-campaign-parser](https://github.com/bangbang93/aoe2-campaign-parser) by bangbang93 (MIT, TypeScript): good for the old games only, see below.

**The container of the Definitive Edition**, as both first references read it. All numbers are little-endian.
1. `2.00`, four letters
2. how many package numbers follow (4 bytes), then these numbers, 4 bytes each. In all three files: 6, namely 2 3 4 5 6 7
3. the name of the campaign, 256 bytes, ended by a zero; what stands behind the zero is rubbish
4. how many scenarios (4 bytes)
5. for each: size and place in the file (4 bytes each), then two names. Each name is `60 0a`, its length (2 bytes), and the letters
6. the scenarios themselves, whole

We looked at the beginnings of the three files: points 1 to 4, and the start of 5, are so.

**A correction.** The first version of this note said that aoe2-campaign-parser reads the newer kind rightly and only writes it wrongly. That was tried on a made-up file, built after its own idea. Beside the real files its reading is one number too long as well. It also did not open our scenario of version 1.41.

**Not done yet:** a small reader and packer of our own, tried on the three files. No lessons before that.
