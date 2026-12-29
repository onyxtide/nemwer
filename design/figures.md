# The figures

<img src="screens/boards/stages.webp" alt="A cat of raw stone that is polished part by part until it is a figurine of blue glass and gold, and other figures in the same style" width="800">

## Stone that begins to shine

Every chapter has an animal with a true story from the history of its subject. It starts as raw, dark stone. Each idea that somebody learns polishes a part of it, from the feet up, until blue facets shine between fine gold lines. With the checkpoint at the end its eyes light up, and the figurine of blue glass and gold is complete.

It stays a figurine. No animal with fur, feathers or skin takes its place. The owner decided this on 25 December 2026, because it is simpler and keeps all figures in one family.

| Stage | Where it is used |
| --- | --- |
| **Raw or half polished** | On the map, at the end of a lesson and in the profile. One look says how far somebody is in the chapter |
| **Fully polished** | In lessons, because the shapes are clear and light enough to turn on a simple phone. And as the reward for a whole chapter: in the profile it can be turned round, with a soft golden glow behind it |

Three rules keep the figures in one family:

- **One stone.** Raw stone is `#1E2C49`, rough, with lines of dull bronze `#4A4534`. Polished facets run from `#0A2360` over `#14459F` and `#2A78D2` to `#6DB3F7`, held by gold lines. Eyes and suns are golden citrine.
- **Animals may have a character, science may not.** A cell, a molecule or a planet is cut from the same stone, but it keeps its true structure, uses the colours for pictures from [the look](look.md#colours), and never has a face.
- **Friendly, never silly.** Animals can be sleepy, curious or surprised. They are not hurt and don't suffer. Schrödinger's cat falls asleep.

The Nemwer bull is always polished stone. It carries the sun of the day.

[The recipe](3d/README.md) makes all of them with scripts, and explains how to add the next animal.

## How many parts are polished

Share the parts out over the ideas of the chapter and round down. Only the eyes, which come last, wait for the checkpoint. With 5 ideas and 9 parts, that is 1, 3, 5, 7 and 8, and all 9 after the checkpoint. Each part must be visible from the front, so that every idea shows.

```js
const polished = Math.min(Math.floor((known * parts) / ideas), whole ? parts : parts - 1);
```

## Pictures

All pictures in [`figures/`](figures/) have a transparent background and work on both looks.

| File | What it shows |
| --- | --- |
| `bull-front.webp` and `sun.webp` | The bull without its sun, and the sun alone, for the goal of the day |
| `bull-side.webp` | The bull with its sun, for the profile |
| `cat-raw.webp`, `cat-1-of-8.webp` to `cat-7-of-8.webp`, `cat-polished.webp` | The stages of Schrödinger's cat in a chapter of eight ideas, all in one frame, so that one can fade into the next |
| `rabbit-5-of-10.webp`, `rabbit-polished.webp` | Fibonacci's rabbit |
| `box-awake.webp`, `box-asleep.webp`, `box-closed.webp` | The cat in its box, for the lesson. All three are seen from the place where the 3D figure starts, so that one can fade into the other |
| `cell.webp` | An animal cell, cut open |

**The sun of the day.** Lay `bull-front.webp` over `sun.webp`. When the bull is 640 wide and 860 high, the sun is 260 wide and stands 190 from the left. Its top edge is at 197 when nothing is done today and at 24 when the goal is reached. The bull hides whatever is still below its forehead. With a goal of three ideas, the two steps between are 111 and 71.

## The animals of the subjects

Every chapter has its own animal, and no two chapters have the same. Whoever writes a chapter chooses its animal and finds a source for its story.

These were the first ideas, one for each subject, from before the maps were written. Several have moved since then. The platypus, for example, now belongs to biology, and the honeybee to mathematics. **Where a map in `curriculum/` says something else, the map is right.**

| Subject | Animal | Its story | Source |
| --- | --- | --- | --- |
| Mathematics | Rabbit | In 1202 Fibonacci asked how many pairs of rabbits you would have after a year. His answer became one of the best known number patterns. | [MacTutor, University of St Andrews](https://mathshistory.st-andrews.ac.uk/Glossary/fibonacci_sequence) |
| Physics | Frog | In 1997 physicists let a live frog float inside a very strong magnet. Water is pushed away by magnets, only very weakly. | [Berry and Geim, 1997](https://michaelberryphysics.wordpress.com/wp-content/uploads/2013/07/berry285.pdf) |
| Quantum mechanics | Cat | In 1935 Schrödinger imagined a cat that is dead and alive at once, to show how strange the theory gets for big things. Ours only falls asleep. | [Schrödinger, 1935](https://doi.org/10.1007/BF01491891) |
| Quantum computing | Kitten | Small superpositions of light are called Schrödinger kittens. In 2006 a French team made one by taking a single photon out of a beam. | [Ourjoumtsev and others, 2006](https://doi.org/10.1126/science.1122858) |
| Astrophysics | Pigeon | In 1964 two astronomers blamed the pigeons in their antenna for a hiss that would not go away. The birds were innocent. It was the afterglow of the Big Bang. | [American Physical Society](https://www.aps.org/funding-recognition/historic-sites/holmdel-horn-antenna) |
| Space science | Tardigrade | In 2007 these animals, half a millimetre long, spent ten days in open space. Many of them survived. | [Jönsson and others, 2008](https://doi.org/10.1016/j.cub.2008.06.048) |
| Chemistry | Snake | Kekulé said that the ring of benzene came to him in a daydream of a snake biting its own tail. Historians are not so sure. | [Linda Hall Library](https://www.lindahall.org/about/news/scientist-of-the-day/august-kekule) |
| Biochemistry | Firefly | In 1947 William McElroy made ground-up fireflies glow again with ATP, the fuel that every living cell runs on. | [McElroy, 1947](https://doi.org/10.1073/pnas.33.11.342) |
| Biophysics | Gecko | A gecko runs up glass without glue. Tiny hairs on its feet hold on by the weak pull between molecules. | [Autumn and others, 2002](https://doi.org/10.1073/pnas.192252799) |
| Biology | Giant tortoise | In 1835 Darwin was told that a tortoise’s shell gives away which Galápagos island it comes from. | [FLACSO Ecuador](https://flacso.edu.ec/laglobal/cabinet/naturalia/darwins-tortoise) |
| Cell biology | Salamander | Walther Flemming watched salamander cells divide and drew what he saw. In 1882 he published it as mitosis. | [Genetics Unzipped](https://geneticsunzipped.com/transcripts/2019/4/25/stabchen-in-the-dark) |
| Genetics | Fruit fly | Thomas Hunt Morgan watched how traits pass from fly to fly, and confirmed that genes sit in a row on the chromosomes. | [The Nobel Prize](https://www.nobelprize.org/prizes/medicine/1933/morgan/facts/) |
| Neuroscience | Squid | One nerve fibre of the squid is so thick that Hodgkin and Huxley could slip an electrode inside and catch a nerve signal, in 1939. | [Schwiening, 2012](https://pmc.ncbi.nlm.nih.gov/articles/PMC3424716) |
| Bioinformatics | Worm (*C. elegans*) | In 1998 this worm, one millimetre long, became the first animal whose genome had been read. | [Wellcome Collection](https://wellcomecollection.org/works/y826vgxa) |
| Marine biology | Sea otter | Where otters live, kelp forests grow. Where they are gone, sea urchins eat the forest. | [Estes and Palmisano, 1974](https://doi.org/10.1126/science.185.4156.1058) |
| Botany | Hawk moth | Darwin saw an orchid with a nectar tube almost 30 cm long and predicted a moth with a tongue to match. It was found in 1903, after his death. | [Smithsonian Gardens](https://gardens.si.edu/collections/explore/object/ofeo-sg_2018-0370A) |
| Zoology | Platypus | When the first platypus skin reached Europe, some took it for a duck’s beak sewn onto a mole. | [Natural History Museum](https://www.nhm.ac.uk/discover/the-platypus-puzzle.html) |
| Medicine | Sled dog | In 1925 teams of sled dogs carried medicine against diphtheria 1,085 km through the Alaskan winter to the town of Nome. | [Alaska State Archives](https://archives.alaska.gov/education/serum.html) |
| Pharmacology | Cone snail | The venom of a sea snail led to a medicine for severe pain that other medicines cannot ease. It was approved in 2004. | [A review of 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11110537) |
| Engineering | Kingfisher | It dives without a splash. The best nose for a Japanese bullet train turned out to be almost the shape of its beak. | [Japan for Sustainability](https://www.japanfs.org/en/news/archives/news_id027795.html) |
| Agriculture | Honeybee | 87 of the 115 leading food crops depend on animals that carry pollen. | [Klein and others, 2007](https://doi.org/10.1098/rspb.2006.3721) |

