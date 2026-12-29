# Draft of the bioinformatics map

This is the full text of the planned map: 32 units, 221 concepts and 147 lessons. It is a plan in plain text. It has not been
turned into `curriculum/bioinformatics/*.yaml`, `nemwer check` has never seen it, and no independent reader has read it.
Start with [bioinformatics.md](bioinformatics.md).

How to read it:

- A concept is one line: `id | title | level | needs | related | aliases | sources — summary`. The levels are f (foundations),
  c (core), a (advanced) and e (expert). A dash means that the field is empty.
- An id with a slash, such as `genetics/mutation`, belongs to another subject.
- Sources are ids of records in `sources/records/`. A question mark means that nobody has confirmed yet that the source covers the idea.
- A lesson is `id | title | concepts — goal`. “First two” and “last two” mean the concepts of the unit in the order given.
  Where a lesson has no title of its own, the title is its id written out.
- “Short” gives the short title where the title is too long for one.

## 1. Life written as text

Unit id: `life-as-text`. **Question:** How can a living thing fit into a text file? **Summary:** DNA as a long word in an alphabet of four letters, and the first things a computer can do with it: copy, turn round, compare and count.

**Animal:** quagga "Quagga", higuchi-quagga-dna, where: Abstract. Story: The last quagga died in 1883. A century later, researchers took DNA from the dried muscle of a museum specimen and read 229 letters of it. Twelve of them differ from those of a mountain zebra.

- sequence-as-text | Life as letters | f | – | genetics/double-helix genetics/dna-carries-genes | – | mehta-introduction-bioinformatics hendrix-applied-bioinformatics fruggiero-bioinformatics-analyzing-data-living — DNA is a chain of four kinds of building blocks, so a string of the letters A, C, G and T can stand for it.
- letters-into-bits | From letters to bits | f | sequence-as-text | mathematics/number-bases mathematics/information-entropy | – | ondov-mash (says 3 Gbp genome = 750 MB with 2-bit encoding) — four letters = two yes-or-no answers = two bits (write a ≤25-word summary).
- reverse-complement | Reading the other strand | f | sequence-as-text | genetics/double-helix genetics/dna-replication | – | mehta-introduction-bioinformatics hendrix-applied-bioinformatics — The two strands of DNA fix each other: swap A with T and C with G, then read backwards.
- hamming-distance | Counting differences | f | sequence-as-text | genetics/mutation | – | hendrix-applied-bioinformatics? prezza-algorithms-massive-data? — Put two texts of the same length one above the other, and count the places where their letters differ.
- gc-content | The share of G and C | f | sequence-as-text | mathematics/percentages | – | mehta-introduction-bioinformatics hendrix-applied-bioinformatics data-carpentry-genomics — The share of letters that are G or C. It differs from one living thing to the next, and along a single genome.
- k-mers | Words of a fixed length | f | sequence-as-text | mathematics/counting-principle | – | mehta-introduction-bioinformatics — Every stretch of k letters in a text is one of its k-mers. How often each one occurs is a kind of fingerprint.

**Lessons:**

1. four-letters | Four letters for everything alive | sequence-as-text letters-into-bits — Write DNA as text, and find out how little room a genome needs.
2. the-other-strand | The strand that reads backwards | reverse-complement — Work out one strand of DNA from the other, without any extra information.
3. spot-the-differences | Spot the differences | hamming-distance — Compare two texts letter by letter, as the quagga was compared with a zebra.
4. counting-letters-and-words | Counting letters and words | gc-content k-mers — Describe a sequence you can't read by counting what is in it.

**Checkpoint:** "The last quagga": Take a short text of DNA and do everything with it that you have learned: store it, turn it round, compare it and count it.

## 2. Thinking in steps

Unit id: `thinking-in-steps`. **Question:** How can a machine that understands nothing solve a problem? **Summary:** The few ideas that every program is made of, and why some of them stay fast when the data grows.

**Animal:** portia-spider "Portia spider", cross-spiders-planned-detours, where: Abstract, for all 15 species. The introduction tells how Portia fimbriata was tested in the same way before. Story: From a tower, the spider sees prey in one of two boxes. To reach it, it has to climb down and walk a detour on which the prey is out of sight. It usually picks the right way.

- values-and-names | Names for values | f | – | mathematics/variables | – | ekmekci-python-primer-bioscientists — A program keeps a value, such as a number or a text, under a name, so that later steps can use it.
- conditions-and-loops | Choices and repeats | f | values-and-names | mathematics/algorithms mathematics/logical-statements | – | ekmekci-python-primer-bioscientists — A program can do a step only when something is true, and repeat a step for each item in a list.
- reusable-functions | Steps you can use again | f | conditions-and-loops | mathematics/functions | – | ekmekci-python-primer-bioscientists — A few steps get one name, take something in and give something back. After that you can use them without thinking about what is inside.
- doubling-the-data | When the data doubles | f | conditions-and-loops | mathematics/computational-complexity | running-time | morin-open-data-structures — Ask what happens to the work when the data doubles. Does it stay, double or grow fourfold? That tells you more than a stopwatch.
- binary-search | Halving the search | f | doubling-the-data | mathematics/logarithms | – | morin-open-data-structures? prezza-algorithms-massive-data? — In a sorted list, look in the middle and drop the half that can't hold the answer. A million entries take about twenty looks.
- hash-table | Straight to the shelf | c | doubling-the-data | – | hash-function | morin-open-data-structures — A rule turns each word into the number of its shelf, so looking it up takes about the same time however many words there are.
- recursion | The problem inside the problem | c | reusable-functions | mathematics/recurrence-relations mathematics/mathematical-induction | – | morin-open-data-structures? — Some problems hold smaller copies of themselves. A function can call itself on them, until a copy is small enough to answer at once.

**Lessons:**

1. names-for-values | A name for everything | first two — Follow a small program line by line, and say what it will do before it does it.
2. write-it-once | Write it once, use it often | reusable-functions — Turn steps that you keep repeating into one that you can trust.
3. when-the-data-doubles | When the data doubles | doubling-the-data binary-search — Judge a program by what it does when there is ten times more data, not by how fast it feels today.
4. straight-to-the-shelf | Straight to the right shelf | hash-table — Find one word among billions without looking at the others.
5. the-problem-inside-the-problem | The problem inside the problem (short "Problems inside problems") | recursion — Solve a big problem by trusting a smaller one.

**Checkpoint:** "Plan the detour": Read, repair and speed up a small program that looks for a word in DNA.

## 3. The libraries of life

Unit id: `libraries-of-life`. **Question:** Where do you look up a gene that somebody else has read? **Summary:** The public collections where researchers share what they read, how one entry is found among billions, and how far you can trust what it says.

**Animal:** tibetan-bear "Tibetan brown bear", lan-himalayan-bears, where: Abstract; the dog's tooth is in Results, “Identity and phylogenetic placement of the Tibetan Plateau–Himalayan samples”. Story: Hair, bone and droppings said to come from the yeti were compared with sequences in a public library. One tooth came from a dog. Everything else came from bears of the region, such as this one.

- sequence-database | A library for everyone | f | sequence-as-text | – | genbank | abugessaisa-practical-guide-life-science-databases oza-ten-simple-rules-using arita-insdc — Researchers put the sequences they read into public libraries. Three big ones, in America, Europe and Japan, swap new entries every day.
- accession-number | A number that never changes | f | sequence-database | – | – | abugessaisa-practical-guide-life-science-databases oza-ten-simple-rules-using — Each entry gets a number of its own. The number stays the same, and a version behind it shows whether the sequence was corrected.
- fasta-format | The simplest file | f | sequence-as-text | – | – | mehta-introduction-bioinformatics hendrix-applied-bioinformatics data-carpentry-genomics — A text file for sequences. A line that starts with a > gives the name, and the letters follow on the lines below.
- sequence-annotation | Notes in the margin | f | sequence-database fasta-format | – | – | mehta-introduction-bioinformatics hendrix-applied-bioinformatics — A sequence alone says little. An annotation marks where genes and other features begin and end, and what they are thought to do.
- genome-browser | A map you can zoom | f | sequence-annotation | – | – | lee-introduction-ucsc-genome-browser abugessaisa-practical-guide-life-science-databases — A genome browser draws a stretch of a genome as a map, with every kind of note on a track of its own.
- genome-coordinates | Where counting starts | f | sequence-annotation | mathematics/coordinates | – | lee-introduction-ucsc-genome-browser? — An address in a genome is a chromosome, a start and an end. Some files count from zero and others from one, which causes many mistakes.
- curated-record | Checked by a person | c | accession-number sequence-annotation | – | – | abugessaisa-practical-guide-life-science-databases dessimoz-gene-ontology-handbook uniprot-2025 — Some entries were filled in by a program, others were read and checked by a person. Good libraries say which is which.
- annotation-errors | Errors that spread | c | curated-record | – | – | dessimoz-gene-ontology-handbook salzberg-genome-annotation — A wrong note is copied to every similar sequence, and from there to others. A mistake can outlive the study that made it.

**Lessons:**

1. a-library-for-everyone | A library open to everyone | first two — Find the entry behind a number in a paper, and know who keeps it.
2. the-simplest-file | The simplest file in biology | fasta-format — Read a file of sequences with your own eyes, and spot what would trip a program.
3. notes-in-the-margin | Notes in the margin | sequence-annotation genome-browser — Find your way around a genome with a map instead of a list of letters.
4. where-counting-starts | Where does counting start? | genome-coordinates — Cut exactly the right piece out of a sequence, whichever way a file counts.
5. who-checked-this | Who checked this? | curated-record annotation-errors — Judge how far you can trust what a library says about a sequence.

**Checkpoint:** "The yeti file": Look up, read and judge the records behind one strange sample.

## 4. Reading in scraps

Unit id: `reading-in-scraps`. **Question:** How do you trust a machine that reads billions of letters and gets some of them wrong? **Summary:** Machines read DNA in short pieces, many times over and with mistakes. Here is what the pieces look like, how sure each letter is, and what chance leaves out.

**Animal:** poodle "Standard poodle", kirkness-dog-genome, link https://www.jcvi.org/media-center/how-do-boxers-differ-poodles-researchers-collar-genomes, where: Abstract, for the reads and the coverage; pieces counted in https://hal.science/hal-00303768/document (not opened yet: check what this document is); the name is in the institute's press release behind the link. Story: Shadow, a standard poodle, gave the DNA for a survey of the dog genome in 2003. Each letter was read only 1.5 times on average, and the genome stayed in more than a million pieces.

- sequencing-read | A read | f | sequence-as-text | genetics/dna-sequencing | – | barua-what-next-generation-sequencing mehta-introduction-bioinformatics data-carpentry-genomics — Machines can't read a genome from end to end. They read short pieces of it, and each piece is called a read.
- sequencing-coverage | How often each letter is read | f | sequencing-read | – | sequencing-depth | mehta-introduction-bioinformatics data-carpentry-genomics — The average number of times that each letter is read. More coverage means that mistakes in single reads matter less.
- base-quality | How sure is each letter? | f | sequencing-read | mathematics/powers mathematics/logarithmic-scales | phred-score | mehta-introduction-bioinformatics data-carpentry-genomics — The machine gives each letter a score for how sure it is. Every ten points mean that mistakes are ten times rarer.
- fastq-format | Four lines for each read (or The FASTQ file) | f | fasta-format base-quality | – | – | mehta-introduction-bioinformatics data-carpentry-genomics galaxy-training-network — Four lines for each read: its name, its letters, a plus sign, and one character per letter that stands for the quality.
- coverage-gaps | What chance leaves out | c | sequencing-coverage | mathematics/poisson-distribution | lander-waterman | mehta-introduction-bioinformatics? — Reads land at random places. Some letters are read many times and a few never, and a simple rule of chance predicts how many.
- read-trimming | Clean before you cook | c | fastq-format | – | adapter-trimming | data-carpentry-genomics mehta-introduction-bioinformatics galaxy-training-network — Before the analysis, programs cut off uncertain ends and scraps of the chemistry, and throw away reads that are no use.
- long-reads | Long or exact? | c | base-quality | genetics/dna-sequencing | – | amarasinghe-long-read-sequencing-analysis warburton-long-read-dna-sequencing — Some machines read thousands of letters in one go. Long reads cross difficult places, and for years they were less exact than short ones.

**Lessons:**

1. a-genome-in-scraps | A genome in scraps | first two — Say how many pieces it takes to read a genome, and why nobody reads it only once.
2. how-sure-is-each-letter | How sure is each letter? | base-quality fastq-format — Read a file from a sequencing machine, and find the letters that it doubts.
3. what-chance-leaves-out | What chance leaves out | coverage-gaps — Predict how much of a genome will stay unread, before anyone switches on a machine.
4. clean-before-you-cook | Clean before you cook | read-trimming — Decide which parts of the raw data to keep, and what you lose by being too strict.
5. long-or-exact | Long or exact? | long-reads — Choose the right kind of read for a question, and give your reasons.

**Checkpoint:** "Shadow's genome": Plan, read and clean the data of a small genome, as the poodle's was read.

## 5. Work that can be repeated

Unit id: `repeatable-work`. **Question:** Could a stranger get your result from your files? **Summary:** Good habits that make an analysis easy to check: tidy tables, typed commands, a history of changes, and the same tools everywhere.

**Animal:** swamp-sparrow "Swamp sparrow", lachlan-bird-song-traditions, where: Abstract. Story: Young swamp sparrows copy the syllables of their songs from older birds, and get fewer than two in a hundred wrong. Some syllables may have been passed on for more than 500 years.

- tidy-data | A table a machine can read | f | – | – | – | data-carpentry-genomics — One row for each thing you measured, one column for each property, and one value in each box. Then any program can read it.
- sample-metadata | Data about the data | f | tidy-data | – | – | data-carpentry-genomics oza-ten-simple-rules-using — Who took the sample, when, where and how. Without such notes, even perfect data can't answer a question.
- command-line | Typing to a computer | f | – | – | – | brandies-ten-simple-rules-getting data-carpentry-genomics hendrix-applied-bioinformatics lee-happy-belly-bioinformatics — Instead of clicking, you type what the computer should do. The same line can then be kept, shared and repeated on a thousand files.
- version-control | A diary of changes | f | command-line | – | git | blischak-version-control-git — A program keeps every saved version of your files, with who changed what and why, so that you can always go back.
- software-environment | The same tools everywhere | c | command-line | – | container | nust-ten-simple-rules-writing — The result can depend on the version of each tool. An environment writes the versions down, or packs the tools up with the analysis.
- workflow | A recipe that runs itself | c | command-line | – | pipeline | galaxy-training-network data-carpentry-genomics — The steps of an analysis are written down with what each one needs, so that a machine runs them in order and repeats only what changed.
- code-testing | Trust, but test | c | reusable-functions | – | – | taschuk-ten-simple-rules-making — Give your program small problems with known answers, and let it try them again after every change.
- computational-notebook | Text, code and results together | c | conditions-and-loops | – | jupyter | rule-ten-simple-rules-jupyter — A document that holds the explanation, the code and its results side by side. It must run from top to bottom to prove anything.

**Lessons:**

1. a-table-a-machine-can-read (same title) | tidy-data sample-metadata — Turn a messy table into one that nobody has to guess about.
2. typing-to-a-computer | command-line — Join small commands together to do in a second what takes a day by hand.
3. a-diary-of-changes | version-control — Go back to any earlier version of your work, and see who changed what.
4. the-same-result-elsewhere | The same result somewhere else (short "Same result elsewhere") | software-environment workflow — Pack an analysis so that it gives the same answer on another computer.
5. trust-but-test | Trust, but test | code-testing computational-notebook — Find out that your program is wrong before somebody else does.

**Checkpoint:** "Could a stranger do it?": Repair a small analysis until somebody else can run it and get the same answer.

## 6. Lining up two sequences

Unit id: `lining-up-sequences`. **Question:** How do you compare two texts when letters have been lost along the way? **Summary:** Letters change, vanish and slip in. Aligning two sequences means finding the most likely way in which they belong together, and a table finds it.

**Animal:** king-cobra "King cobra", kvon-snake-limb-enhancer, where: Abstract; section on the 17-letter gap with Figure 4A; Figure on mice with the cobra version (truncated limbs). Story: A switch in DNA that helps limbs grow has lost 17 letters in snakes. When mice were given the king cobra's version of it, their legs stayed short.

- dot-plot | A picture of likeness | f | sequence-as-text | – | – | hendrix-applied-bioinformatics? — Write one sequence along the top and one down the side, and mark every match. Likeness shows up as slanting lines.
- sequence-alignment | Letters side by side | f | hamming-distance | genetics/mutation | – | mehta-introduction-bioinformatics hendrix-applied-bioinformatics — Two sequences are written one above the other, with gaps where letters seem to be missing, so that related letters stand together.
- alignment-score | Points for likeness | c | sequence-alignment | – | – | mehta-introduction-bioinformatics hendrix-applied-bioinformatics — Points for each match, and penalties for each difference and each gap. The alignment with the best total is taken as the best guess.
- global-alignment | Filling in the table | c | alignment-score | mathematics/dynamic-programming | needleman-wunsch | mehta-introduction-bioinformatics hendrix-applied-bioinformatics — A table holds the best score for every pair of beginnings. Each box needs only its three neighbours, and the last one holds the answer.
- local-alignment | The best shared part | c | global-alignment | – | smith-waterman | mehta-introduction-bioinformatics hendrix-applied-bioinformatics — A small change to the table finds the stretch that two sequences share, even when everything around it is different.
- substitution-matrix | Not all swaps are equal | c | alignment-score | genetics/genetic-code | blosum pam | hendrix-applied-bioinformatics mehta-introduction-bioinformatics — In proteins, some swaps of building blocks are common and others rare. A table learned from real families gives each swap its points.
- affine-gap-penalty | One long gap or many short ones | c | global-alignment | – | – | hendrix-applied-bioinformatics? mehta-introduction-bioinformatics? — Opening a gap costs more than making it longer, because one event can remove many letters at once.

**Lessons:**

1. a-picture-of-likeness | first two — See repeats, gaps and reversals at a glance, and turn the picture into an alignment.
2. points-for-likeness | alignment-score — Say which of two alignments is better, and what your answer depends on.
3. fill-in-the-table | Fill in the table | global-alignment — Find the best alignment of two short sequences with your own hands.
4. the-best-shared-part | local-alignment — Find the part that two otherwise different sequences have in common.
5. not-all-swaps-are-equal | last two — Score proteins in a way that follows what evolution really does.

**Checkpoint:** "The missing seventeen": Line up short sequences in every way you know, and find the letters that one of them has lost.

## 7. Searching the library

Unit id: `searching-the-library`. **Question:** How do you search billions of letters while somebody waits? **Summary:** Comparing everything with everything takes too long. So programs look for short shared words first, and then ask whether a match could be luck.

**Animal:** woolly-monkey "Woolly monkey", doolittle-simian-sarcoma-virus, link https://pmc.ncbi.nlm.nih.gov/articles/PMC5425171/, where: Abstract. That the virus came from a woolly monkey is in Theilen and others (1971), 10.1093/jnci/47.4.881; that sequences were compared is told by Canzar and Salzberg behind the link. Story: A virus from a woolly monkey's tumour carries a cancer gene. Compared with known proteins in 1983, it matched a human growth factor so closely that both seem to stem from one gene.

- k-mer-index | An index for words | c | k-mers hash-table | – | – | alser-technology-dictates-algorithms-recent prezza-algorithms-massive-data mehta-introduction-bioinformatics — Like the index at the back of a book, it lists every place where each short word occurs.
- seed-and-extend | Start small, then extend | c | k-mer-index local-alignment | – | blast | mehta-introduction-bioinformatics hendrix-applied-bioinformatics alser-technology-dictates-algorithms-recent — Look up short words that two sequences share, then stretch the match in both directions as long as the score keeps growing.
- e-value | Could it be luck? | c | seed-and-extend alignment-score | mathematics/expected-value mathematics/hypothesis-tests | – | mehta-introduction-bioinformatics hendrix-applied-bioinformatics — The number of matches at least this good that chance alone would produce in a library of this size.
- search-sensitivity | What a fast search misses | c | seed-and-extend | mathematics/conditional-probability | – | alser-technology-dictates-algorithms-recent? mehta-introduction-bioinformatics? — A fast search looks only near shared words, so it can miss distant relatives. Shorter words find more of them, and take longer.
- sequence-homology | Cousins or lookalikes? | c | e-value | biology/homology biology/convergent-evolution | – | mehta-introduction-bioinformatics hendrix-applied-bioinformatics — Homologous sequences come from one ancestor. That is a yes or a no, and a percentage of likeness is only the evidence.
- orthologs-and-paralogs | Split by species or by copying | c | sequence-homology | – | – | dessimoz-gene-ontology-handbook hendrix-applied-bioinformatics — Related genes parted either when a species split or when a gene was copied. Copies in one genome often take on different jobs.
- minhash-sketch | A genome in a thousand words | a | k-mers hash-table | mathematics/randomised-algorithms mathematics/sets | minhash | prezza-algorithms-massive-data ondov-mash — Keep only the smallest thousand of a genome's scrambled word numbers. Two such samples tell how much two whole genomes have in common.

**Lessons:**

1. an-index-for-words | first two — Search a library without reading all of it.
2. could-it-be-luck | e-value search-sensitivity — Read the results of a search as a sceptic, and know what it may have missed.
3. cousins-or-lookalikes | sequence-homology orthologs-and-paralogs — Tell shared ancestry from mere likeness, and say which kind of cousins two genes are.
4. a-genome-in-a-thousand-words | minhash-sketch — Compare whole genomes in a blink, by keeping almost nothing of them.

**Checkpoint:** "The virus and the monkey": Follow a strange sequence from the first shared word to a claim about its origin.

## 8. Finding genes

Unit id: `finding-genes`. **Question:** How do you find a gene in a text without spaces? **Summary:** A genome has no punctuation that a computer can see. Genes give themselves away by their starts and stops, by weak signals, and by their rhythm.

**Animal:** pufferfish "Pufferfish", aparicio-fugu-genome, where: Abstract. Story: The genome of this pufferfish has 365 million letters. Genes fill about a third of it, and fewer than a sixth of the letters are repeats. Three quarters of the proteins predicted for people have a strong match in it.

- open-reading-frame | A stretch without a stop | c | reverse-complement genetics/genetic-code | – | – | mehta-introduction-bioinformatics — DNA can be read in threes from six starting points. A long stretch without a stop signal may be a gene.
- position-weight-matrix | A signal with preferences | c | sequence-alignment | genetics/enhancer mathematics/probability mathematics/logarithms | pssm | hendrix-applied-bioinformatics mehta-introduction-bioinformatics — Signals in DNA vary a little from place to place. A table of how often each letter occurs at each position describes them.
- sequence-logo | Letters drawn by weight | c | position-weight-matrix | mathematics/information-entropy | – | hendrix-applied-bioinformatics — Letters are stacked and drawn tall where a signal is strict, and low where almost anything goes.
- hidden-markov-model | States you can't see | a | position-weight-matrix | mathematics/markov-chains | – | yoon-hidden-markov-models — Every letter is produced by a state that nobody sees, such as being inside a gene. States follow one another with fixed chances.
- viterbi-algorithm | The best path | a | hidden-markov-model global-alignment | mathematics/dynamic-programming | – | yoon-hidden-markov-models — Of all the paths through the hidden states, a table finds the one that explains the letters best, without trying them all.
- gene-prediction | Putting the evidence together | a | open-reading-frame hidden-markov-model genetics/rna-splicing | – | genome-annotation | mehta-introduction-bioinformatics salzberg-genome-annotation yoon-hidden-markov-models — Programs join signals, the statistics of coding DNA, RNA reads and known proteins into one best guess of where each gene lies.

**Lessons:**

1. six-ways-to-read | Six ways to read a text | open-reading-frame — Search a stretch of DNA for genes in all six reading frames.
2. a-signal-with-preferences | position-weight-matrix sequence-logo — Describe a signal that never looks quite the same twice, and score new places for it.
3. states-you-cannot-see | States you can't see | hidden-markov-model — Build a small model of a genome with genes and gaps, and let it speak.
4. the-best-path | The best path through | viterbi-algorithm — Find the hidden path that explains a sequence best, box by box.
5. putting-the-evidence-together | gene-prediction — Weigh several kinds of evidence, and say where a gene begins and ends.

**Checkpoint:** "Genes in a small genome": Find the genes in a short stretch of DNA, and say how sure you are of each.

## 9. Families of sequences

Unit id: `families-of-sequences`. **Question:** Which letters has evolution refused to change? **Summary:** Line up many relatives at once, and a pattern appears. What never changes is probably important, and what changes freely is probably not.

**Animal:** sled-dog "Sled dog", moon-balto-genome, where: Abstract. Story: In 1925 the sled dog Balto helped to carry medicine to the town of Nome in Alaska. The genomes of 240 mammals, lined up, showed which of his letters matter, and from them what he looked like.

- multiple-sequence-alignment | Stacking many sequences | c | sequence-alignment substitution-matrix | – | – | hendrix-applied-bioinformatics — Many related sequences are lined up together, so that each column holds letters that go back to the same place in an ancestor.
- progressive-alignment | One after another | c | multiple-sequence-alignment global-alignment | – | – | hendrix-applied-bioinformatics — The best stack of many sequences takes too long to find. So programs join the closest pair first, then add the others one by one.
- sequence-conservation | Letters that never change | c | multiple-sequence-alignment | biology/natural-selection genetics/mutation | – | hendrix-applied-bioinformatics mehta-introduction-bioinformatics — Where a change does harm, evolution removes it. So letters that stay the same in many species probably do something important.
- domain-families | Building blocks of proteins | c | sequence-conservation | – | pfam | mistry-pfam mehta-introduction-bioinformatics — Proteins are built from parts that turn up again and again in new combinations. Each family of parts has a typical pattern.
- profile-hmm | A portrait of a family | a | multiple-sequence-alignment hidden-markov-model | – | – | yoon-hidden-markov-models eddy-accelerated-profile-hmm-searches mistry-pfam — A hidden model of a whole family knows which letters are expected at each place and where gaps are normal, and so finds distant relatives.
- dn-ds | Silent and loud changes | a | sequence-conservation genetics/genetic-code | genetics/selection-coefficient biology/natural-selection | ka-ks | kryazhimskiy-population-genetics-dn-ds — Some changes in a gene alter the protein, others don't. The ratio of their rates shows whether selection holds a gene still or pushes it.

**Lessons:**

1. stack-them-up | Stack them up | first two — Line up a whole family of sequences, and see why the order matters.
2. letters-that-never-change | sequence-conservation — Read importance from what stays the same.
3. building-blocks-of-proteins | domain-families — Recognise the parts that a new protein is made of.
4. a-portrait-of-a-family | profile-hmm — Find relatives so distant that a simple search misses them.
5. silent-and-loud-changes | dn-ds — Tell a gene that is being held still from one that is being pushed.

**Checkpoint:** "What Balto's genome kept": Use a family of sequences to judge which changes matter.

## 10. Trees from sequences

Unit id: `trees-from-sequences`. **Question:** Can letters tell you who is related to whom? **Summary:** From a table of differences to the most likely family tree, and to an honest answer about which branches you can trust.

**Animal:** aardvark "Aardvark", springer-african-mammals, where: Abstract. Story: Aardvarks, elephants and golden moles don't look like relatives. In 1997 a comparison of five genes put them in one group, together with manatees, hyraxes and elephant shrews. Their common ancestor probably lived in Africa.

- evolutionary-distance | How far apart? | c | hamming-distance sequence-alignment | mathematics/logarithms genetics/mutation | jukes-cantor | zou-common-methods-phylogenetic-tree hendrix-applied-bioinformatics — The same place can change twice, which hides the first change. A correction turns the differences you see into the changes that happened.
- distance-tree | A tree from a table | c | evolutionary-distance | biology/clade | neighbour-joining | hendrix-applied-bioinformatics zou-common-methods-phylogenetic-tree — Join the two closest sequences, treat them as one, and repeat. A refined version allows for branches that change at different speeds.
- tree-search | Too many trees | c | distance-tree | biology/parsimony mathematics/computational-complexity | – | zou-common-methods-phylogenetic-tree — Ten species can be joined in more than two million ways (2,027,025 unrooted). Programs start with a good tree and keep trying small changes to it.
- rooting-a-tree | Where does the tree begin? | c | distance-tree | – | outgroup | zou-common-methods-phylogenetic-tree? hendrix-applied-bioinformatics? — Most methods say how species are joined, not where the tree begins. A relative from outside the group shows the place of the root.
- substitution-model | Rules for change | a | evolutionary-distance | mathematics/markov-chains | – | zou-common-methods-phylogenetic-tree — How often each letter turns into each other one, and whether some places change faster, written down as a model of chance.
- maximum-likelihood-tree | The most likely tree | a | substitution-model tree-search mathematics/maximum-likelihood | – | – | zou-common-methods-phylogenetic-tree — For each tree, work out how likely it would produce the sequences we see. The tree with the highest value wins.
- tree-support | How sure is a branch? | a | maximum-likelihood-tree | mathematics/bootstrap biology/long-branch-attraction | bootstrap-support | zou-common-methods-phylogenetic-tree — Draw columns of the alignment again and again, and build a tree each time. A branch that keeps coming back is better supported.
- ancestral-sequence | Letters of an ancestor | a | maximum-likelihood-tree | biology/ancestral-state-reconstruction | – | selberg-ancestral-sequence-reconstruction — A tree and a model of change let us work out the most likely letters of an ancestor that nobody has ever seen.

**Lessons:**

1. how-far-apart | How far apart are they? | first two — Build a family tree from nothing but a table of differences.
2. too-many-trees | tree-search rooting-a-tree — Search among more trees than anybody could draw, and find where the best one begins.
3. the-most-likely-tree | substitution-model maximum-likelihood-tree — Compare trees by how well each one explains the letters we see.
4. how-sure-is-a-branch | tree-support — Give every branch a fair measure of doubt.
5. letters-of-an-ancestor | ancestral-sequence — Work out a sequence that vanished millions of years ago.

**Checkpoint:** "Cousins from Africa": Build, root and question a tree of mammals from their sequences.

## 11. Putting a genome together

Unit id: `putting-a-genome-together`. **Question:** How do you solve a jigsaw with billions of pieces and no picture on the box? **Summary:** From overlapping scraps to whole chromosomes: two kinds of networks, the trouble with repeats, and how the last gaps were closed.

**Animal:** antarctic-krill "Antarctic krill", shao-krill-genome, where: Abstract. Story: The genome of Antarctic krill has 48 billion letters, because pieces that copy themselves have spread through it. Putting it together is a jigsaw in which a great many pieces look alike.

- genome-assembly | A jigsaw without a picture | c | sequencing-coverage | genetics/genome-size | – | mehta-introduction-bioinformatics — Reads that overlap are joined into longer and longer stretches, until as much of the genome as possible is in one piece.
- overlap-graph | Pieces that overlap | c | genome-assembly sequence-alignment | mathematics/networks mathematics/hamilton-paths | – | mehta-introduction-bioinformatics — Each read is a point, with an arrow where its end matches the start of another. A path through the points spells the genome.
- de-bruijn-graph | Walking through words | c | k-mers genome-assembly | mathematics/euler-paths | – | mehta-introduction-bioinformatics — Cut the reads into short words and join words that overlap by all but one letter. A walk along every link spells the genome.
- assembly-repeats | Pages that repeat | c | overlap-graph de-bruijn-graph | genetics/transposable-element | – | mehta-introduction-bioinformatics amarasinghe-long-read-sequencing-analysis — If a stretch occurs in many places and is longer than a read, nobody can tell which copy a read came from.
- assembly-quality | How good is it? | c | genome-assembly | mathematics/mean-and-median | n50 busco | mehta-introduction-bioinformatics — Long pieces are good, but they must also be right and complete. N50 measures length, and a list of expected genes tests completeness.
- scaffolding | Which piece comes next? | a | assembly-repeats long-reads | genetics/chromosome cell-biology/chromatin | – | garg-computational-methods-chromosome-scale taylor-beyond-human-genome-project — Long reads, or contacts inside the folded chromosome, show which pieces lie near each other, even when the gap between them stays unread.
- haplotype-phasing | Mother's copy, father's copy | a | scaffolding | genetics/crossing-over genetics/linkage-disequilibrium | haplotype | garg-computational-methods-chromosome-scale taylor-beyond-human-genome-project — We carry two versions of each chromosome, one from each parent. Phasing sorts the differences into the two copies they belong to.
- complete-genome | From end to end | a | assembly-repeats long-reads | – | telomere-to-telomere | nurk-complete-human-genome taylor-beyond-human-genome-project (nurk: all chromosomes except Y, "nearly 200 million bp … 1,956 gene predictions, 99 … protein coding") — In 2022 the last gaps in a human genome were closed. The new parts, almost 200 million letters, are mostly repeats.

**Lessons:**

1. a-jigsaw-without-a-picture | genome-assembly overlap-graph — Join scraps of text into a whole, and see where it goes wrong.
2. walking-through-words | de-bruijn-graph — Put a genome back together by taking a walk through a network of words.
3. pages-that-repeat | assembly-repeats assembly-quality — See why repeats break an assembly, and judge how good the result is.
4. which-piece-comes-next | scaffolding — Put pieces in order across a gap that nobody could read.
5. from-end-to-end | haplotype-phasing complete-genome — Follow the last steps to a genome without gaps, for both copies of each chromosome.

**Checkpoint:** "Put it back together": Assemble a small genome with repeats, and say which parts you would trust.

## 12. Placing reads on a map

Unit id: `placing-reads`. **Question:** How do you find a billion short snippets in a book of three billion letters? **Summary:** When a finished genome exists, each new read only needs its place on it. The trick is to rearrange the genome so that looking up is almost free.

**Animal:** aurochs "Aurochs", park-aurochs-genome, where: Results, the paragraph on sequencing (2.86 billion filtered reads, 805 million or 28.1 % mapped to the cattle genome); the age is in the abstract. Story: From a bone about 6,750 years old, researchers read the genome of a British aurochs. Of 2.86 billion short reads, only 28 in 100 found a place on the genome of a modern cow.

- reference-genome | A map for every read | c | genome-assembly | – | – | data-carpentry-genomics mehta-introduction-bioinformatics matthews-gentle-introduction-pangenomics — One agreed genome for a species serves as the map. New reads are placed on it, and differences are reported against it.
- read-mapping | Where does it belong? | c | reference-genome seed-and-extend sequencing-read | – | read-alignment | alser-technology-dictates-algorithms-recent data-carpentry-genomics galaxy-training-network — For each read, find the place in the reference that it matches best, allowing for a few mistakes and real differences.
- alignment-file | One line for each read | c | read-mapping | – | sam-format bam-format | data-carpentry-genomics galaxy-training-network — One line says where a read landed, how its letters line up, and how sure the program is. The small version is packed for machines.
- mapping-quality | How sure is the place? | c | alignment-file base-quality | – | – | alser-technology-dictates-algorithms-recent? koboldt-variant-calling-best-practices? — A read that fits one place much better than any other gets a high score. One that fits two places equally gets almost none.
- suffix-array | Every ending in order | a | binary-search reference-genome | – | – | prezza-algorithms-massive-data — Sort all the endings of a text by alphabet. Every place where a word occurs then stands in one block, and halving finds it fast.
- burrows-wheeler-transform | A shuffle you can undo | a | suffix-array | mathematics/data-compression | bwt | mehta-introduction-bioinformatics prezza-algorithms-massive-data — A special shuffle of a text puts equal letters next to each other, so that it packs small. The shuffle can be undone exactly.
- fm-index | Search without unpacking | a | burrows-wheeler-transform | – | – | prezza-algorithms-massive-data alser-technology-dictates-algorithms-recent — With two small tables, a word can be found in a shuffled and packed text, letter by letter from its end, without unpacking it.
- minimizers | A signpost in each window | a | k-mer-index long-reads | – | – | alser-technology-dictates-algorithms-recent — Of all the words in each short window, keep only the smallest. Two texts that share a stretch keep the same signposts.

**Lessons:**

1. a-map-for-every-read | reference-genome read-mapping — Place a read on a genome, with mistakes and real differences in the way.
2. one-line-for-each-read | alignment-file mapping-quality — Read what a mapping program reports, and spot the reads it only guessed.
3. every-ending-in-order | suffix-array — Find any word in a long text in a few steps, by sorting its endings first.
4. a-shuffle-you-can-undo | burrows-wheeler-transform fm-index — Shuffle a text, pack it, search it, and get it back.
5. a-signpost-in-each-window | minimizers — Compare long reads by a handful of signposts instead of every word.

**Checkpoint:** "A wild cow's bone": Place old and damaged reads on a modern genome, and explain the ones that don't fit.

## 13. Real differences

Unit id: `real-differences`. **Question:** Which differences in a genome are real, and which are the machine's mistakes? **Summary:** Everybody's genome differs from the reference. Finding where means weighing evidence, from single letters to whole missing pieces, and then asking what each change does.

**Animal:** tasmanian-devil "Tasmanian devil", murchison-tasmanian-devil-genome, where: Abstract. Story: A cancer spreads from devil to devil when they bite. It began in one female. Compared with healthy devils, its genome has collected more than 17,000 changed letters since.

- variant-calling | Real or a misprint? | c | read-mapping sequencing-coverage | genetics/mutation | – | koboldt-variant-calling-best-practices data-carpentry-genomics galaxy-training-network — At each place, compare the letters of all the reads with the reference, and decide whether the genome really differs there.
- genotype-likelihood | Weighing the evidence | a | variant-calling base-quality mapping-quality | mathematics/bayes-theorem mathematics/binomial-distribution | – | koboldt-variant-calling-best-practices? — How well do the reads fit with two old letters, one of each, or two new ones? Uncertain letters count for less.
- vcf-format | A list of differences | c | variant-calling genome-coordinates | – | – | data-carpentry-genomics galaxy-training-network — One line for each place that differs: where it is, what the reference says, what the reads say, and how sure the caller is.
- variant-filtering | Throwing out the doubtful | c | vcf-format | – | – | koboldt-variant-calling-best-practices data-carpentry-genomics — Real differences and mistakes leave different traces. Filters drop calls with too few reads, or with support from only one direction.
- structural-variant-calling | Pieces gone or turned round | a | variant-calling long-reads | genetics/structural-variant | – | mahmoud-structural-variant-calling — Large changes show up as reads that stop halfway, pairs that lie too far apart, or a coverage that suddenly halves.
- somatic-variant | Changes picked up in life | a | variant-filtering | genetics/oncogene cell-biology/cancer-cell | – | koboldt-variant-calling-best-practices kim-mutational-signatures — Some changes are inherited, others appear in single cells during life. Comparing a tumour with healthy tissue from the same body tells them apart.
- mutational-signature | A diary of damage | a | somatic-variant | genetics/mutation genetics/dna-repair | – | kim-mutational-signatures — Sunlight, tobacco smoke and faulty repair each leave their own pattern of changes, so a list of mutations can tell what caused them.
- variant-effect-prediction | Does this change matter? | a | vcf-format sequence-conservation genetics/genetic-code | – | – | monti-toward-identification-functional-sequences koboldt-variant-calling-best-practices? — Programs guess the effect of a change from where it lies, what it does to the protein, and how well the place is conserved.

**Lessons:**

1. real-or-a-misprint | variant-calling genotype-likelihood — Decide from a stack of reads whether a genome really differs.
2. a-list-of-differences | vcf-format variant-filtering — Read the list that every variant caller writes, and clean it without losing the truth.
3. pieces-gone-or-turned-round | structural-variant-calling — Find changes that are larger than any read.
4. a-tumours-diary | A tumour's diary | somatic-variant mutational-signature — Read in a list of changes what a cancer has been through.
5. does-this-change-matter | variant-effect-prediction — Sort thousands of differences by how likely they are to do anything at all.

**Checkpoint:** "The devil's cancer": Follow differences from raw reads to a short list worth a closer look.

## 14. Thousands of questions at once

Unit id: `thousands-of-questions`. **Question:** If you ask 20,000 questions, how many wrong answers will look right? **Summary:** Testing every gene at once breaks the usual rules of statistics. Here is how to count false alarms, let chance speak, and plan an experiment that can answer.

**Animal:** moustached-bat "Moustached bat", thomas-adaptive-convergence-null-model, link https://pmc.ncbi.nlm.nih.gov/articles/PMC3836225/, where: Abstract. The number 200 is from the abstract of the study it answers, behind the link, which also read the genome of this bat (Pteronotus parnellii). Story: In 2013 nearly 200 genes seemed to have changed in the same way in dolphins and in bats like this one. Two years later, measured against what chance does on its own, the surplus was gone.

- false-discovery-rate | Counting false alarms | c | mathematics/multiple-comparisons | mathematics/hypothesis-tests | benjamini-hochberg | mehta-introduction-bioinformatics — Among the results you call real, what share is wrong? Ranking the p-values lets you keep that share below a limit.
- p-value-histogram | The shape of chance | c | false-discovery-rate | mathematics/histograms | – | breheny-p-value-histograms — When nothing is going on, p-values are spread evenly. A peak near zero shows that some effects are real, and a strange shape shows trouble.
- null-model | What would chance do? | c | – | mathematics/hypothesis-tests | – | openintro-statistics thomas-adaptive-convergence-null-model — A picture of the world in which nothing interesting happens. A result is worth something only if it beats that picture.
- permutation-test | Let chance have a go | c | null-model | mathematics/monte-carlo-method | – | openintro-statistics — Shuffle the labels many times and repeat the analysis. If the shuffled data often do as well, your result means little.
- kinds-of-replicates | Ten mice or one mouse ten times | c | – | biology/pseudoreplication | biological-replicate | lazic-what-is-n deshpande-rna-seq-data-science — Measuring one mouse ten times shows how good the machine is. Measuring ten mice shows how much mice differ, which is what counts.
- batch-effect | The Monday problem | c | kinds-of-replicates | mathematics/confounding | – | yu-batch-effects-omics luecken-single-cell-rna-seq-best-practices amezquita-orchestrating-single-cell-analysis-bioconductor — Samples handled on the same day resemble each other. Such traces of the work can be larger than the effect you are looking for.
- balanced-batches | Sharing out the trouble | c | batch-effect | biology/experimental-design mathematics/confounding mathematics/latin-squares | – | yu-batch-effects-omics deshpande-rna-seq-data-science — If every day has samples from every group, the trouble of the day can be told apart from the effect. Afterwards it is too late.

**Lessons:**

1. false-alarms-add-up | first two — Keep the share of wrong answers under control when you ask thousands of questions at once.
2. let-chance-have-a-go | null-model permutation-test — Find out what your own method would find in data where nothing is going on.
3. ten-mice-or-one-mouse | Ten mice, or one mouse ten times (short "Ten mice or one mouse") | kinds-of-replicates — Choose what to repeat, and stop fooling yourself with numbers that only look large.
4. the-monday-problem | batch-effect balanced-batches — Spot traces of the working day in a result, and plan them away.

**Checkpoint:** "Dolphins and bats": Judge a surprising result from thousands of tests, and plan the study that could settle it.

## 15. Shapes in big tables

Unit id: `shapes-in-big-tables`. **Question:** How do you look at a table with twenty thousand columns? **Summary:** Nobody can read such a table line by line. Colours, distances, groups and maps make its patterns visible, and sometimes they show patterns that aren't there.

**Animal:** gentoo-penguin "Gentoo penguin", horst-palmer-penguins, where: Figure 5, which names Simpson's paradox (computed: −0.235 overall; 0.391, 0.654, 0.643 within species). Story: Among more than 300 penguins of three kinds, the longer the bill, the shallower it seems to be. Look at the gentoos alone, and it turns round: longer bills are deeper. The other two kinds agree.

- heatmap | A table in colour | c | tidy-data | – | – | hattab-ten-simple-rules-colorize amezquita-orchestrating-single-cell-analysis-bioconductor galaxy-training-network — Every number becomes a patch of colour, so that the eye finds patterns in thousands of rows. The choice of colours can mislead.
- log-and-scale | Ratios instead of gaps | c | tidy-data | mathematics/logarithms mathematics/standard-deviation | – | amezquita-orchestrating-single-cell-analysis-bioconductor luecken-single-cell-rna-seq-best-practices — Taking logarithms turns doubling and halving into equal steps. Scaling lets genes with small numbers count as much as those with large ones.
- profile-similarity | Who is like whom? | c | log-and-scale | mathematics/correlation mathematics/pythagorean-theorem | – | amezquita-orchestrating-single-cell-analysis-bioconductor — Two genes can be alike in size or in the way they rise and fall. Which of the two you measure decides the result.
- clustering | Finding groups | c | profile-similarity | – | hierarchical-clustering k-means | amezquita-orchestrating-single-cell-analysis-bioconductor — Programs put similar things together without being told the groups. They always find some, even where there are none.
- pca-plot | Reading a map of samples | c | log-and-scale | mathematics/principal-component-analysis | – | amezquita-orchestrating-single-cell-analysis-bioconductor luecken-single-cell-rna-seq-best-practices dutheil-statistical-population-genomics — Two or three new axes carry most of the differences. On such a map, samples that lie close are usually alike.
- simpsons-paradox | Groups that hide a pattern | c | profile-similarity | mathematics/confounding mathematics/correlation | – | horst-palmer-penguins openintro-statistics — A trend in the whole can turn round inside every group. So ask which groups are mixed together before you believe it.

**Lessons:**

1. a-table-in-colour | heatmap log-and-scale — Turn a wall of numbers into a picture that doesn't lie.
2. who-is-like-whom | profile-similarity clustering — Group genes that behave alike, and know when the groups are only in your head.
3. a-map-of-samples | pca-plot — Read a map with a thousand hidden directions, and say what its axes mean.
4. groups-that-hide-a-pattern | simpsons-paradox — Catch a trend that turns round as soon as you look inside the groups.

**Checkpoint:** "Three kinds of penguins": Explore a new table from the first picture to a claim that you can defend.

## 16. Which genes are busy?

Unit id: `busy-genes`. **Question:** What turns a lone grasshopper into part of a swarm, if its genes stay the same? **Summary:** Cells copy the genes they need into RNA. Counting the copies shows which genes are busy, as long as the comparison is fair.

**Animal:** migratory-locust "Migratory locust", kang-locust-phase-genes, where: Abstract. Story: In a crowd, a solitary locust turns into a swarming one, and it can turn back. Its genes stay the same, but 532 of them are busier in one form than in the other.

- rna-seq | Counting messages | c | read-mapping genetics/transcription | – | transcriptomics | deshpande-rna-seq-data-science cockrum-primer-generating-using-transcriptome mehta-introduction-bioinformatics — The RNA in a sample is read in pieces, and each piece is traced back to its gene. Busy genes give more pieces.
- expression-matrix | Genes in rows, samples in columns | c | rna-seq tidy-data | – | count-matrix | deshpande-rna-seq-data-science mehta-introduction-bioinformatics amezquita-orchestrating-single-cell-analysis-bioconductor — A table with a row for each gene, a column for each sample, and in each box the number of reads counted.
- expression-normalisation | A fair comparison | c | expression-matrix | mathematics/proportionality | tpm rpkm | mehta-introduction-bioinformatics deshpande-rna-seq-data-science — Long genes and deeply read samples give more reads. Counts are corrected for both before anything is compared.
- fold-change | How many times more? | c | expression-normalisation log-and-scale | mathematics/logarithms | – | mehta-introduction-bioinformatics deshpande-rna-seq-data-science — The ratio between two groups, usually as a logarithm, so that twice as much and half as much are equally far from zero.
- spliced-alignment | Reads that jump | a | rna-seq genetics/rna-splicing | – | – | deshpande-rna-seq-data-science alser-technology-dictates-algorithms-recent — RNA has parts cut out, so a read can match two places far apart in the genome. The program must allow for long jumps.
- overdispersion | More spread than dice | a | expression-matrix kinds-of-replicates | mathematics/poisson-distribution mathematics/variance | negative-binomial | mar-rise-distributions-why-non love-deseq2 — Counts from living things vary more than pure chance would make them. A model with extra spread keeps that from looking like an effect.
- differential-expression | Which genes really changed? | a | overdispersion fold-change false-discovery-rate | – | – | love-deseq2 deshpande-rna-seq-data-science mehta-introduction-bioinformatics — For each gene, ask whether the groups differ by more than the spread within them, and share what is known about spread between genes.
- isoform-quantification | One gene, several messages | a | spliced-alignment expression-normalisation | genetics/rna-splicing | – | su-splice-variants-isoforms deshpande-rna-seq-data-science — A gene can give several versions of its message. Reads that fit more than one are shared out by their likely origin.

**Lessons:**

1. counting-messages | first two — Turn millions of scraps of RNA into one table of counts.
2. a-fair-comparison | expression-normalisation fold-change — Compare genes and samples without being fooled by length or luck.
3. more-spread-than-dice | overdispersion differential-expression — Decide which genes really changed, with only a few samples in each group.
4. one-gene-several-messages | spliced-alignment isoform-quantification — Work out which versions of a message a cell made, from pieces that fit several.

**Checkpoint:** "Lone or swarming?": Go from raw counts to a short list of genes that really differ.

## 17. From genes to meaning

Unit id: `from-genes-to-meaning`. **Question:** You have a list of 300 genes. What are they telling you? **Summary:** A list of names isn't an answer. Shared vocabularies, maps of pathways and networks turn it into a story, and chance has to be ruled out again.

**Animal:** yak "Yak", qiu-yak-genome, where: Abstract. Story: Yaks live where the air is thin. Compared with those of lowland cattle, the yak genes that have changed fast are unusually often about coping with little oxygen and using food.

- gene-ontology | A shared vocabulary | c | sequence-annotation | – | – | dessimoz-gene-ontology-handbook mehta-introduction-bioinformatics — Thousands of agreed terms, linked from general to special, describe what gene products do, where they do it and in which process.
- function-transfer | Jobs by likeness | c | gene-ontology orthologs-and-paralogs annotation-errors | – | evidence-codes | dessimoz-gene-ontology-handbook — Most genes were never tested. Their job is copied from a relative, and a code says how each claim was reached.
- enrichment-analysis | More than chance? | c | gene-ontology false-discovery-rate | mathematics/combinations | over-representation-analysis | dessimoz-gene-ontology-handbook mehta-introduction-bioinformatics maleki-gene-set-analysis-challenges — If a term turns up in your list much more often than in a random list of the same size, it may mean something.
- gene-set-ranking | The whole ranking | a | enrichment-analysis permutation-test differential-expression | – | gsea | maleki-gene-set-analysis-challenges cockrum-primer-generating-using-transcriptome — Instead of cutting a list, rank all genes and ask whether the members of a group gather near the top or the bottom.
- pathway-database | Maps of who does what | c | gene-ontology | cell-biology/cell-signalling | – | reactome abugessaisa-practical-guide-life-science-databases — People who know a process draw it as a map of steps. A database keeps the maps, so that programs can use them.
- biological-network | Genes as points and lines | c | pathway-database | mathematics/networks | protein-interaction-network | koutrouli-guide-conquer-biological-network — Genes or proteins are points, and a line means that two of them work together. A few points have very many lines.
- guilt-by-association | Known by its company | a | biological-network profile-similarity | – | gene-co-expression | gillis-guilt-by-association koutrouli-guide-conquer-biological-network muzio-biological-network-analysis-deep — Genes that are busy together often work together. So an unknown gene can borrow a first guess from its neighbours in the network.
- multi-omics-integration | Several kinds of evidence | a | biological-network pca-plot | – | – | hasin-multi-omics-approaches-disease jendoubi-approaches-integrating-metabolomics-multi baiao-technical-review-multi-omics — DNA, RNA, proteins and small molecules each show one side of a cell. Put together, they show links that none of them shows alone.

**Lessons:**

1. a-shared-vocabulary | gene-ontology function-transfer — Say what a gene does in words that every database understands, and how anybody knows.
2. more-than-chance | enrichment-analysis — Find out whether a list of genes has a theme, or only seems to.
3. the-whole-ranking | gene-set-ranking — Find small changes that many genes make together.
4. maps-of-who-does-what | pathway-database biological-network — Find your genes on a map, and know who drew it.
5. known-by-its-company | guilt-by-association multi-omics-integration — Make a first guess about an unknown gene from the company it keeps.

**Checkpoint:** "Life in thin air": Turn a list of genes into a claim about an animal, and say what could be wrong with it.

## 18. Machines that learn from examples

Unit id: `learning-from-examples`. **Question:** How can a program be right for the wrong reason? **Summary:** Some rules are too tangled to write down, so a program learns them from examples. The hard part is to find out what it really learned.

**Animal:** horse "Horse", pfungst-clever-hans, link https://www.gutenberg.org/ebooks/33936, where: Chapter II, section I “Problems solved by tapping”, the test with numbers on cards (49 tries without knowledge, 8 % right; 42 with knowledge, 98 % right). Story: Clever Hans tapped out the number written on a card. When the person asking knew the number, he was right 98 times in 100. When nobody knew it, 8 times. He was reading people, not numbers.

- supervised-learning | Learning from cases | c | conditions-and-loops or none | mathematics/linear-regression mathematics/classification | – | montesinos-lopez-genomic-prediction sapoval-deep-learning-biosciences — A program sees many examples with the right answer, and adjusts itself until it can answer new cases of the same kind.
- held-out-data | The exam it hasn't seen | c | supervised-learning | mathematics/overfitting | cross-validation | montesinos-lopez-genomic-prediction sapoval-deep-learning-biosciences — A program must be tested on examples that it never learned from. Otherwise it may only have learned the answers by heart.
- data-leakage | The answer in the question | c | held-out-data sequence-homology | – | – | bernett-protein-interaction-prediction — If test examples are close relatives of training examples, the exam is too easy. Related sequences have to stay on the same side.
- shortcut-learning | Right for the wrong reason | c | held-out-data | mathematics/confounding | clever-hans-effect | lapuschkin-clever-hans-predictors pfungst-clever-hans — A program takes the easiest clue that works, such as a mark on the pictures, and fails as soon as the clue is gone.
- precision-and-recall | Finding rare things | c | supervised-learning | mathematics/classification mathematics/bayes-theorem | – | saito-precision-recall-plot — How many of your finds are real, and how many real ones did you find? When the thing is rare, plain accuracy tells you little.
- regularised-regression | More genes than samples | a | held-out-data | mathematics/linear-regression mathematics/overfitting | lasso ridge-regression | montesinos-lopez-genomic-prediction — With more genes than samples, some rule always fits. A price on large weights keeps the rule small enough to hold for new cases.
- random-forest | A crowd of small trees | a | held-out-data | – | decision-tree | montesinos-lopez-genomic-prediction — Many simple question trees, each grown on a different part of the data, vote together. The crowd usually makes fewer mistakes than any one tree.
- convolutional-network | A detector that slides | a | position-weight-matrix held-out-data mathematics/neural-networks | – | – | sapoval-deep-learning-biosciences monti-toward-identification-functional-sequences montesinos-lopez-genomic-prediction — Small detectors slide along the sequence, and layers above them combine what they find. The network learns the patterns by itself.

**Lessons:**

1. learning-from-cases | first two — Train a small program, and give it an exam that it can't cheat in.
2. right-for-the-wrong-reason | data-leakage shortcut-learning — Catch a program that has learned something else than you think.
3. finding-rare-things | precision-and-recall — Choose a measure that doesn't praise a program for finding nothing.
4. more-genes-than-samples | regularised-regression random-forest — Learn from few samples with thousands of columns, without fooling yourself.
5. a-detector-that-slides | convolutional-network — Look inside a network that finds signals in DNA, and see what its first layer has learned.

**Checkpoint:** "Is Hans clever?": Test a program that seems to know the answers, and find out how it does it.

## 19. From letters to shapes

Unit id: `from-letters-to-shapes`. **Question:** Can a computer tell the shape of a protein from its letters alone? **Summary:** A protein is a chain that folds into a shape. Here is how shapes are stored and compared, and how programs learned to predict them from sequences.

**Animal:** rock-hyrax "Rock hyrax", mirceta-myoglobin-surface-charge, where: Abstract. Story: This small animal of dry rocks seems to have had ancestors that spent time in water. The clue is the charge on the surface of one muscle protein, worked out for the ancestors of 130 mammals.

- structure-file | A shape in a file | c | sequence-database | biophysics/x-ray-crystallography biophysics/cryo-em | pdb-format | rcsb-pdb mehta-introduction-bioinformatics — A public library holds the shapes of more than 200,000 proteins, each as a list of atoms with three numbers for their place.
- surface-charge | What the surface says | c | structure-file | – | – | mirceta-myoglobin-surface-charge — A protein meets the world with its surface. Charges, hollows and greasy patches there hint at what it touches.
- structure-comparison | One shape on another | c | structure-file | mathematics/rotations-in-space mathematics/standard-deviation | rmsd | rcsb-pdb? mehta-introduction-bioinformatics? jumper-alphafold? — Turn one shape until it lies best on another, then measure the average distance that is left. Shapes stay alike longer than sequences.
- homology-modelling | A shape borrowed from a relative | c | structure-comparison sequence-homology | – | – | mehta-introduction-bioinformatics? — If a related protein has a known shape, the new sequence can be laid on it. The closer the relative, the better the model.
- coevolving-positions | Positions that change together | a | multiple-sequence-alignment structure-file | mathematics/mutual-information mathematics/correlation | contact-prediction | marks-protein-structure-evolutionary-variation — When two places in a protein touch, a change in one is often answered by a change in the other. Large families show it.
- structure-prediction | A shape from letters | a | coevolving-positions homology-modelling | mathematics/attention-mechanism | alphafold | jumper-alphafold bowman-alphafold-protein-folding sapoval-deep-learning-biosciences — Since 2020, programs such as AlphaFold turn a sequence and its relatives into a shape that often comes close to a measured one.
- prediction-confidence | How sure is the shape? | a | structure-prediction | – | plddt | jumper-alphafold bowman-alphafold-protein-folding — The program gives a score for each part. Low scores often mark parts that have no fixed shape, and a high one is no proof.
- alternative-conformations | More than one pose | e | prediction-confidence | biophysics/conformational-ensemble | – | bowman-alphafold-protein-folding — Many proteins switch between shapes to do their work. One predicted shape shows one pose, and how to predict the others is still open.

**Lessons:**

1. a-shape-in-a-file | first two — Open the file of a protein, find its atoms, and read its surface.
2. one-shape-on-another | structure-comparison homology-modelling — Compare two shapes with a number, and borrow a shape for a sequence without one.
3. positions-that-change-together (short "Changing together") | coevolving-positions — Find out which parts of a protein touch, from nothing but the sequences of its relatives.
4. a-shape-from-letters | structure-prediction prediction-confidence — Follow a sequence through a prediction, and judge which parts of the shape to believe.
5. more-than-one-pose | alternative-conformations — See what a single predicted shape leaves out, and what nobody can predict yet.

**Checkpoint:** "The diver's protein": Go from a sequence to a shape, and say what the shape can and can't tell you.

## 20. Who lives here?

Unit id: `who-lives-here`. **Question:** How do you count thousands of kinds of microbes that nobody can grow? **Summary:** A spoonful of soil or a gut holds more kinds of microbes than any list. Reading their DNA shows who is there and what they could do.

**Animal:** termite "Termite", warnecke-termite-gut, where: Abstract. Story: A termite's gut is home to a crowd of bacteria. All the DNA in the hindguts of wood-eating termites was read together, and it holds a large set of genes for breaking down wood.

- amplicon-sequencing | A name tag for bacteria | c | sequencing-read | biology/bacterium genetics/pcr | 16s-rrna | bharti-microbiome-analysis perez-cobas-metagenomic-approaches-microbial lee-happy-belly-bioinformatics — All bacteria share one gene with parts that never change and parts that vary. Reading only this gene gives each kind a name tag.
- taxonomic-classification | Whose tag is it? | c | amplicon-sequencing k-mers sequence-database | biology/scientific-names biology/tree-of-life | – | bharti-microbiome-analysis perez-cobas-metagenomic-approaches-microbial lee-happy-belly-bioinformatics — Each tag or read is compared with a library of known kinds. What isn't in the library stays unknown or gets a wrong name.
- rarefaction | Have you looked long enough? | c | taxonomic-classification | biology/species-diversity mathematics/sampling | – | mcmurdie-rarefying-microbiome-data bharti-microbiome-analysis? — The more you read, the more kinds you find. A curve that has gone flat shows that you have seen most of them.
- alpha-and-beta-diversity | How many kinds, and how different? | c | taxonomic-classification | biology/species-diversity mathematics/information-entropy | – | bharti-microbiome-analysis perez-cobas-metagenomic-approaches-microbial — One number says how varied a single place is. Another says how much two places differ in who lives there.
- compositional-data | Shares, not amounts | a | amplicon-sequencing alpha-and-beta-diversity | mathematics/percentages | – | gloor-microbiome-datasets-compositional — Sequencing gives shares of a whole. If one kind grows, all other shares fall, although nothing else has changed.
- contamination-controls | Guests from the lab | a | taxonomic-classification | – | – | salter-reagent-contamination — Reagents and hands carry bacteria too. A sample with nothing in it, read like the others, shows which names don't belong.
- shotgun-metagenomics | All the DNA at once | a | taxonomic-classification read-mapping | – | – | perez-cobas-metagenomic-approaches-microbial bharti-microbiome-analysis — All the DNA in a sample is read, not only one gene. That shows what the community could do, not only who is there.
- metagenome-assembled-genome | A genome from the crowd | a | shotgun-metagenomics genome-assembly k-mers clustering | – | genome-binning | mirete-metagenome-assembled-genomes-mags — Pieces with similar word counts and coverage probably belong together. Sorting them gives whole genomes of microbes that nobody has grown.

**Lessons:**

1. a-name-tag-for-bacteria | first two — Find out who lives in a drop of water without growing anything.
2. how-many-kinds | rarefaction alpha-and-beta-diversity — Compare two places fairly, even if one was looked at longer.
3. shares-not-amounts | compositional-data contamination-controls — Avoid two mistakes that have misled many studies of microbes.
4. all-the-dna-at-once | shotgun-metagenomics metagenome-assembled-genome — Rebuild the genome of a microbe that nobody has ever grown.

**Checkpoint:** "The termite's helpers": Describe a community of microbes from its DNA, with all the doubts that belong to it.

## 21. Measuring pictures

Unit id: `measuring-pictures`. **Question:** How can a computer recognise one shark by its spots? **Summary:** A digital picture is a table of numbers. That makes it possible to clean it, find things in it, measure them and follow them, without cheating.

**Animal:** whale-shark "Whale shark", arzoumanian-whale-shark-patterns, where: Abstract. Story: Every whale shark has its own pattern of pale spots. A program made to compare pictures of stars was taught to compare sharks, and matched pictures of the same shark more than nine times in ten.

- digital-image | A picture is a table | f | – | – | pixel | miura-bioimage-data-analysis-workflows — A picture on a computer is a grid of small squares, and each square holds numbers for how bright it is.
- image-integrity | Change it, but honestly | f | digital-image | – | – | schmied-checklists-publishing-images — Making a whole picture brighter is fair if you say so. Changing parts of it, or hiding data, is not.
- image-filter | Smooth, sharpen, find edges | c | digital-image | mathematics/convolution | – | miura-bioimage-data-analysis-workflows — Each new value is worked out from a small neighbourhood of the old ones. The weights decide whether the picture gets smoother or sharper.
- image-segmentation | Where does one cell end? | c | image-filter | – | – | miura-bioimage-data-analysis-workflows — The program decides for every square whether it belongs to a thing or to the background, and where one thing ends and the next begins.
- object-measurement | From picture to numbers | c | image-segmentation tidy-data | – | – | miura-bioimage-data-analysis-workflows — Once things are outlined, their number, size, shape and brightness go into a table. A scale bar turns squares into real lengths.
- photo-identification | Known by its spots | c | object-measurement | mathematics/similarity | – | arzoumanian-whale-shark-patterns — The pattern of distances between spots stays the same when a picture is turned or enlarged, so it can be compared like a fingerprint.
- colocalisation | Together, or only close? | a | image-segmentation profile-similarity | biophysics/diffraction-limit | – | miura-bioimage-data-analysis-workflows — Two colours in the same place may mean that two molecules meet. Blur and chance can produce the same picture, so both must be tested.
- object-tracking | Following a crowd | a | image-segmentation | – | – | miura-bioimage-data-analysis-workflows — Things found in one picture are linked to those in the next. When paths cross, the program has to decide who is who.

**Lessons:**

1. a-picture-is-a-table | first two — Read a picture as numbers, and know which changes to it are fair.
2. smooth-sharpen-find-edges | image-filter — Clean a noisy picture with one small table of weights.
3. where-does-one-cell-end | image-segmentation object-measurement — Outline cells in a picture, and turn them into a table of measurements.
4. stars-on-a-shark | photo-identification — Recognise one animal among thousands by a method made for the night sky.
5. together-or-just-close | colocalisation object-tracking — Tell a real meeting from a chance one, and follow things that move.

**Checkpoint:** "Which shark is it?": Take a picture from raw squares to a measured and honest result.

## 22. Weighing proteins

Unit id: `weighing-proteins`. **Question:** How can you name a protein by weighing its pieces? **Summary:** Proteins can't be copied like DNA. Instead they are cut up and weighed, and a program works out which proteins the weights belong to.

**Animal:** gigantopithecus "Gigantopithecus", welker-gigantopithecus-proteome, where: Abstract, and the introduction for the fossils (thousands of teeth and four partial jaws). Story: This giant ape is known only from teeth and a few lower jaws. In 2019 traces of protein from a tooth almost two million years old showed that its closest living relatives are orangutans.

- peptide-spectrum | Weighing the pieces | c | – | chemistry/mass-spectrum genetics/translation | – | sinha-beginners-guide-proteomics shuken-introduction-proteomics galaxy-training-network — A protein is cut into short pieces, and a machine weighs them and their fragments. The weights form a pattern of peaks.
- spectrum-search | Name that piece | c | peptide-spectrum sequence-database | – | peptide-identification | shuken-introduction-proteomics galaxy-training-network — A program works out the peaks that each known protein would give, and looks for the best match to the peaks that were measured.
- target-decoy | Decoys in the list | a | spectrum-search false-discovery-rate | – | – | ludwig-swath-ms-tutorial li-protein-inference galaxy-training-network — Nonsense proteins are mixed into the library on purpose. The number of matches to them shows how many of the others are false.
- protein-inference | Pieces that fit two puzzles | a | spectrum-search | – | – | li-protein-inference — Many pieces occur in more than one protein. The program has to decide which proteins were there, and sometimes can't.
- protein-quantification | How much was there? | a | protein-inference | – | – | ludwig-swath-ms-tutorial shuken-introduction-proteomics — Taller peaks mean more protein, but each piece flies differently. So the same piece is compared between samples, not with other pieces.
- metabolomics | Peaks without names | a | peptide-spectrum | – | – | souza-computational-methods-processing-interpreting jendoubi-approaches-integrating-metabolomics-multi — The small molecules of a cell leave peaks too. Most of those peaks can't be given a name yet.

**Lessons:**

1. weighing-the-pieces | peptide-spectrum — Read the pattern that a piece of protein leaves on a scale for molecules.
2. name-that-peptide | Name that piece | spectrum-search target-decoy — Match peaks with a library, and count your mistakes with the help of decoys.
3. pieces-that-fit-two-puzzles (short "Pieces that fit twice") | protein-inference protein-quantification — Go from pieces to proteins, and from peaks to amounts, without claiming too much.
4. peaks-without-names | metabolomics — See what is in a cell besides genes and proteins, and how much of it is still unknown.

**Checkpoint:** "The giant ape's tooth": Name an old protein from its peaks, and say how sure you are.

## 23. One cell at a time

Unit id: `one-cell-at-a-time`. **Question:** How do you read 50,000 cells one by one without mixing them up? **Summary:** An average over a million cells hides the rare ones. Reading each cell on its own brings them back, together with a new set of traps.

**Animal:** roundworm "Roundworm", cao-worm-single-cells, where: Abstract; the 762 cells are in the introduction. Story: At this stage of its life the worm has 762 body cells. In 2017 researchers read nearly 50,000 cells from many worms, one by one, and sorted them into 27 kinds.

- cell-barcodes | A label for each cell | a | expression-matrix | cell-biology/single-cell-sequencing | unique-molecular-identifier | luecken-single-cell-rna-seq-best-practices amezquita-orchestrating-single-cell-analysis-bioconductor — Each cell gets its own short word of DNA, and each molecule another. After reading everything together, the words show what came from where.
- single-cell-quality-control | Broken cells and doublets | a | cell-barcodes | – | – | amezquita-orchestrating-single-cell-analysis-bioconductor luecken-single-cell-rna-seq-best-practices — Some droplets hold a broken cell, some two cells, some none. Simple counts for each label help to find and remove them.
- cell-clustering | Neighbours and groups | a | single-cell-quality-control clustering pca-plot | mathematics/networks | – | amezquita-orchestrating-single-cell-analysis-bioconductor luecken-single-cell-rna-seq-best-practices — Each cell is linked to those most like it, and groups are cut out of the network. How finely to cut is your choice.
- embedding-plots | Pretty maps that mislead | a | cell-clustering | – | umap tsne | chari-specious-art-single-cell amezquita-orchestrating-single-cell-analysis-bioconductor luecken-single-cell-rna-seq-best-practices — Maps such as UMAP keep neighbours together. The size of the islands and the distance between them mean little.
- marker-genes | What kind of cell is it? | a | cell-clustering differential-expression | – | cell-type-annotation | amezquita-orchestrating-single-cell-analysis-bioconductor luecken-single-cell-rna-seq-best-practices — Genes that are busy in one group and quiet in the others help to name it. Testing them on the same data flatters the result.
- pseudobulk | Cells are not replicates | a | marker-genes kinds-of-replicates | – | – | squair-false-discoveries-single-cell amezquita-orchestrating-single-cell-analysis-bioconductor — A thousand cells from one mouse are still one mouse. Adding up the cells of each animal first gives an honest comparison.

**Lessons:**

1. a-label-for-each-cell | first two — Sort a billion reads back into the cells they came from, and drop the broken ones.
2. neighbours-and-groups | cell-clustering embedding-plots — Find groups of cells, and read their map without seeing things that aren't there.
3. what-kind-of-cell | marker-genes — Give each group a name, and know when you are flattering yourself.
4. cells-are-not-replicates | pseudobulk — Compare groups of animals with single-cell data, and get the numbers right.

**Checkpoint:** "Twenty-seven kinds": Take a small worm apart cell by cell, and defend the list of kinds that you find.

## 24. Switches and open pages

Unit id: `open-pages`. **Question:** If every cell has the same text, how do you see which pages are open? **Summary:** Cells read only part of their genome. Reads pile up where DNA is open, marked or held by a protein, and the piles show how genes are switched.

**Animal:** labrador "Labrador", wang-dog-human-ageing, where: Abstract. Story: The marks on the DNA of 104 Labradors change with age, as ours do. Matched with people's, they show that dogs age fast at first and more slowly later, so one year is not seven of ours.

- peak-calling | Where reads pile up | a | read-mapping null-model false-discovery-rate | genetics/enhancer | chip-seq | galaxy-training-network sande-computational-approaches-understand-transcription monti-toward-identification-functional-sequences — Fish out the DNA that a certain protein holds, and read it. Places where many more reads land than chance would allow are its sites.
- open-chromatin | The open pages | a | peak-calling | cell-biology/chromatin | atac-seq | sande-computational-approaches-understand-transcription monti-toward-identification-functional-sequences galaxy-training-network — Most DNA is packed away. An enzyme can cut or tag only the open parts, so reads from them show what is in use.
- motif-discovery | The key to a switch | a | peak-calling position-weight-matrix | – | transcription-factor-binding-site | hendrix-applied-bioinformatics sande-computational-approaches-understand-transcription — If the same short pattern turns up in many peaks, it may be the place where the protein grips. Chance must be ruled out.
- methylation-data | Marks on the letters | a | variant-calling genetics/dna-methylation | – | bisulfite-sequencing | zhu-methylation-data-analysis-interpretation — A chemical step changes plain C letters but not marked ones. Compared with the reference, each read then shows where the marks were.
- epigenetic-clock | A clock in the marks | a | methylation-data regularised-regression | cell-biology/cellular-senescence biology/ageing | – | zhu-methylation-data-analysis-interpretation wang-dog-human-ageing — Some marks come and go so steadily with age that a program can estimate an animal's age from them. What drives the clock is open.
- chromatin-contact-map | Who touches whom | a | read-mapping | cell-biology/chromatin | hi-c | oluwadare-genome-structures-hi-c — Pieces of DNA that touch in the folded genome are joined and read in pairs. A map of the pairs shows loops and neighbourhoods.
- regulatory-sequence-model | A program that reads switches | e | convolutional-network open-chromatin | genetics/enhancer | – | avsec-enformer monti-toward-identification-functional-sequences sapoval-deep-learning-biosciences — Networks trained on thousands of experiments predict from letters alone where DNA is open, and what a single changed letter would do.

**Lessons:**

1. where-reads-pile-up | first two — Find the places in a genome that are in use, and the piles that are only noise.
2. the-key-to-a-switch | motif-discovery — Find the short pattern that a protein looks for, among thousands of sequences.
3. marks-on-the-letters | methylation-data epigenetic-clock — Read chemical marks from DNA, and estimate an age from them.
4. who-touches-whom | chromatin-contact-map — Work out how a genome is folded, from nothing but pairs of reads.
5. a-program-that-reads-switches (short ≤28 chars, e.g. "Reading switches") | regulatory-sequence-model — Ask a trained network what a change in a switch would do, and test its answer.

**Checkpoint:** "Which pages are open?": Use several kinds of reads to explain why a gene is busy in one cell and quiet in another.

## 25. A cell in the computer

Unit id: `a-cell-in-the-computer`. **Question:** Could you tell what a microbe eats from its genome? **Summary:** If you know the parts of a cell, you can try to run it. Some models need only the parts list, others need numbers that nobody has measured.

**Animal:** sharpshooter "Glassy-winged sharpshooter", wu-sharpshooter-symbionts, where: Abstract. Story: This insect lives on plant sap that holds hardly any food. The genomes of two bacteria inside it show how they share the work: one makes vitamins, the other most of the amino acids.

- metabolic-reconstruction | From genes to reactions | a | function-transfer pathway-database | – | – | tettelin-pangenome sauter-introduction-systems-biology — Each enzyme gene in a genome stands for a reaction. Put together, they give a map of what a microbe can make and eat.
- flux-balance-analysis | Everything in must come out | a | metabolic-reconstruction | mathematics/linear-programming mathematics/linear-systems | – | tettelin-pangenome sauter-introduction-systems-biology — Inside a growing cell nothing piles up, so what is made must be used. This rule and a goal, such as growth, predict the traffic.
- gene-essentiality | Take one away | a | flux-balance-analysis | genetics/mutation | – | tettelin-pangenome? — Remove one gene from the model, and see whether it can still grow. Experiments then show where the model is wrong.
- regulatory-network-inference | Who controls whom? | a | guilt-by-association regularised-regression | genetics/enhancer mathematics/causal-inference | – | chen-inferring-gene-regulatory-networks sande-computational-approaches-understand-transcription — From thousands of snapshots of busy genes, programs guess which gene controls which. Being busy together is not yet proof of control.
- parameter-identifiability | Too many knobs | e | mathematics/differential-equation | mathematics/bayesian-inference | – | gutenkunst-sloppy-parameters qiao-evolution-systems-biology-systems — A model with many unknown numbers can fit the data in many ways. Some of the numbers can never be found from such data.
- whole-cell-model | The whole cell at once | e | flux-balance-analysis parameter-identifiability | cell-biology/minimal-cell | – | ahn-horst-whole-cell-model — A few models try to follow every gene and molecule of a small cell through its life. They show above all what is still unknown.

**Lessons:**

1. what-a-microbe-can-make | What can this microbe make? | metabolic-reconstruction — Turn a list of genes into a map of meals and products.
2. everything-in-must-come-out | flux-balance-analysis gene-essentiality — Predict how a microbe grows from one simple rule of book-keeping.
3. who-controls-whom | regulatory-network-inference — Guess the wiring of a cell from snapshots, and see why the guess is hard to prove.
4. too-many-knobs | parameter-identifiability whole-cell-model — Find out when a model explains something, and when it only has enough knobs to fit.

**Checkpoint:** "Two bacteria, one insect": Read from two small genomes how their owners live together.

## 26. Trees with dates

Unit id: `trees-with-dates`. **Question:** How can letters tell when an outbreak began? **Summary:** Viruses change while they spread, so their family tree carries dates. It shows when an outbreak began, how fast it grew, and what the samples can't tell.

**Animal:** pangolin "Pangolin", otoole-pangolin-tool, where: Abstract. Story: The program that gives names to the branches of the COVID-19 virus is called pangolin. The word is made of first letters: Phylogenetic Assignment of Named Global Outbreak Lineages.

- tip-dating | Ticking letters | a | maximum-likelihood-tree biology/molecular-clock | – | – | rambaut-tempest hassler-data-integration-bayesian-phylogenetics — If samples have dates and letters change at a steady pace, the tree can be laid along a calendar, and its root gets a date.
- genomic-epidemiology | Who infected whom? | a | tip-dating | biology/virus-emergence | – | campbell-genomes-informative-transmission — Close genomes suggest that two cases are linked, and different ones rule a direct link out. They rarely prove who infected whom.
- lineage-names | Names for branches | a | genomic-epidemiology | – | – | otoole-pangolin-tool — So that people can talk about a growing tree, its branches get names by fixed rules, and a program gives each new genome its name.
- bayesian-phylogenetics | A crowd of trees | a | maximum-likelihood-tree mathematics/bayesian-inference | mathematics/markov-chain-monte-carlo | – | hassler-data-integration-bayesian-phylogenetics zou-common-methods-phylogenetic-tree — Instead of one best tree, collect thousands of trees, each as often as the evidence supports it. Their agreement shows what is certain.
- phylodynamics | Growth written in a tree | e | bayesian-phylogenetics genetics/coalescent | biology/growth-by-doubling | – | volz-viral-phylodynamics hassler-data-integration-bayesian-phylogenetics — When a virus spreads fast, many branches split close together. The shape of a dated tree therefore shows how fast the numbers grew.
- uneven-sampling | Where nobody looked | e | phylodynamics | mathematics/sampling | – | kalkauskas-sampling-bias-phylogeography — Places that read more genomes seem to be the source of everything. How to correct for this is still being worked out.

**Lessons:**

1. ticking-letters | tip-dating — Put dates on a family tree, and find out when it began.
2. who-infected-whom | genomic-epidemiology lineage-names — Follow an outbreak from genome to genome, and say only what the letters allow.
3. a-crowd-of-trees | bayesian-phylogenetics — Replace one best tree with a thousand likely ones, and read how sure you can be.
4. growth-written-in-a-tree | phylodynamics uneven-sampling — Read the speed of an outbreak from the shape of its tree, and see how uneven data mislead.

**Checkpoint:** "When did it begin?": Date and describe an outbreak from a handful of genomes, and name what you can't know.

## 27. Histories written in genomes

Unit id: `histories-in-genomes`. **Question:** Can a handful of genomes tell whether a species will survive? **Summary:** A genome remembers how many ancestors it had, who mixed with whom, and what was favoured. Here is how to read those memories, and where they blur.

**Animal:** vaquita "Vaquita", robinson-vaquita-genomes, where: Abstract. Story: Around 2022 only about ten vaquitas were left. Twenty genomes show that this porpoise was rare for ages and carries few harmful variants, so it could recover if none died in fishing nets any more.

- nucleotide-diversity | How varied is a species? | a | variant-filtering | genetics/hardy-weinberg biology/variation | heterozygosity | dutheil-statistical-population-genomics — Take two copies of the same stretch at random, and count how often their letters differ. Large and old populations tend to have more.
- runs-of-homozygosity | Long stretches without a difference | a | nucleotide-diversity | genetics/linkage-disequilibrium | – | robinson-vaquita-genomes dutheil-statistical-population-genomics? — When parents are related, their child inherits the same long stretch twice. The length of such runs shows how recent the shared ancestor was.
- population-structure | Groups without labels | a | pca-plot nucleotide-diversity | genetics/gene-flow | admixture | dutheil-statistical-population-genomics lawson-structure-admixture-bar-plots tan-genomic-analysis-admixed-populations — Small differences in how common variants are let a program sort genomes into groups. The groups depend on who was sampled, not on nature alone.
- site-frequency-spectrum | Rare variants and old crowds | a | nucleotide-diversity | genetics/genetic-drift | – | dutheil-statistical-population-genomics — Count how many variants are seen once, twice, and so on. Too many rare ones point to growth, too few to a loss of numbers.
- selection-scan | Traces of selection | a | site-frequency-spectrum null-model | genetics/selection-coefficient genetics/linkage-disequilibrium | – | dutheil-statistical-population-genomics — When a useful variant spreads fast, it carries its neighbours along and leaves a stretch with little variety. History alone can imitate that.
- demographic-inference | The size of a lost crowd | e | site-frequency-spectrum genetics/coalescent | – | psmc | dutheil-statistical-population-genomics — The differences within a single genome are enough to estimate how many ancestors lived at each time. The result rests on assumptions.
- population-simulation | Worlds in the computer | e | demographic-inference | – | – | dutheil-statistical-population-genomics robinson-vaquita-genomes — Let thousands of made-up populations live in the computer, with or without an event, and see which of them end up like the real one.
- ancestral-recombination-graph | Every stretch has its own tree | e | demographic-inference genetics/crossing-over | – | tree-sequence | lewanski-era-arg-introduction-ancestral dutheil-statistical-population-genomics — Crossing over gives each stretch of a genome its own family tree. One network holds them all, and new programs can estimate it.

**Lessons:**

1. how-varied-is-a-species | first two — Measure variety in a few genomes, and see traces of related parents.
2. groups-without-labels | population-structure — Find groups in genomes, and say what they do and don't mean.
3. rare-variants-and-old-crowds (short "Rare variants, old crowds") | site-frequency-spectrum demographic-inference — Estimate the numbers of a species long before anyone counted it.
4. traces-of-selection | selection-scan — Look for genes that evolution has favoured, and rule out what only looks like it.
5. worlds-in-the-computer | population-simulation — Test a claim about the past by letting it happen a thousand times.
6. every-stretch-has-its-tree | Every stretch has its own tree (short "Every stretch has a tree") | ancestral-recombination-graph — Follow one genome back through many family trees at once.

**Checkpoint:** "Ten vaquitas": Read from a few genomes what happened to a species, and what might happen next.

## 28. When genes disagree

Unit id: `when-genes-disagree`. **Question:** Why do genes of the same animal have different family trees? **Summary:** Each gene has a history of its own. Where their trees differ, chance or a mixing of species may be the reason, and the two can be told apart.

**Animal:** hoatzin "Hoatzin", stiller-bird-family-genomes, where: the paragraph on the hoatzin ("the sole instance across the entire phylogeny with statistically indistinguishable levels of GT support for all three possible configurations"; it is in the section “Waterbirds are deep in a diverse clade”). Story: A family tree of birds was built from the genomes of 363 species. Only at the hoatzin's branch do the genes support all three possible trees about equally, so its place stays open.

- gene-tree-discordance | Genes that disagree | a | maximum-likelihood-tree | biology/incomplete-lineage-sorting | – | hibbins-introgression-phylogenomics — Trees built from different genes of the same animals often differ, even when every one of them is right.
- quartet-voting | Let the genes vote | e | gene-tree-discordance | – | – | hibbins-introgression-phylogenomics stiller-bird-family-genomes — For any four species there are three possible trees. Count how many genes back each one, and the votes add up to a species tree.
- multispecies-coalescent | When ancestors overlap | e | gene-tree-discordance genetics/coalescent | biology/incomplete-lineage-sorting | – | hibbins-introgression-phylogenomics — If species split in quick succession, old gene versions survive both splits and sort themselves by chance. A model predicts how often.
- introgression-test | Mixed, or only unlucky? | e | multispecies-coalescent | genetics/gene-flow biology/hybrid-zone | abba-baba d-statistic | hibbins-introgression-phylogenomics — Chance gives the two wrong trees equal numbers. If one of them is clearly more common, genes have probably crossed between species.
- local-ancestry | Pieces from elsewhere | e | introgression-test population-structure | genetics/crossing-over | – | tan-genomic-analysis-admixed-populations hibbins-introgression-phylogenomics — In a mixed genome, each stretch comes from one of the parent groups. The lengths of the stretches show how long ago they met.

**Lessons:**

1. genes-that-disagree | gene-tree-discordance — See why honest genes can tell different stories about the same animals.
2. let-the-genes-vote | quartet-voting multispecies-coalescent — Turn thousands of conflicting trees into one, and know what the vote hides.
3. mixed-or-unlucky | Mixed, or only unlucky? | introgression-test — Tell a mixing of species from chance by counting two patterns.
4. pieces-from-elsewhere | local-ancestry — Paint a genome by where its pieces came from, and date the mixing.

**Checkpoint:** "The hoatzin's place": Weigh conflicting trees, and say which explanation the counts support.

## 29. One species, many genomes

Unit id: `one-species-many-genomes`. **Question:** Can one genome stand for a whole species? **Summary:** Members of a species don't all have the same genes. Working with many genomes at once changes the maps we use, the questions we ask and the mistakes we make.

**Animal:** mediterranean-mussel "Mediterranean mussel", gerdol-mussel-pangenome, where: Abstract. Story: When the genomes of 15 mussels were compared, about 45,000 genes seemed to belong to all of them. Another 20,000 were missing in some, and those mussels lived all the same.

- core-and-accessory-genes | Genes that some do without | a | gene-prediction orthologs-and-paralogs | genetics/horizontal-gene-transfer | – | tettelin-pangenome matthews-gentle-introduction-pangenomics — The core is what every member of a species has. The rest is found in some and missing in others, and can be much larger.
- open-pangenome | Does the list ever end? | a | core-and-accessory-genes rarefaction | – | pangenome | tettelin-pangenome matthews-gentle-introduction-pangenomics — Each new genome may add genes that were never seen before. If that never stops, the species has an open pangenome.
- reference-bias | The pull of the reference | a | read-mapping variant-calling | – | – | matthews-gentle-introduction-pangenomics taylor-beyond-human-genome-project — Reads that look like the reference are placed more easily than others. So what is different is seen less often than it should be.
- whole-genome-alignment | Blocks that moved | a | seed-and-extend scaffolding | genetics/structural-variant | synteny | dutheil-statistical-population-genomics? galaxy-training-network? — Genomes of related species share long blocks with the same genes in the same order. Between them, blocks have moved, turned or vanished.
- genome-graph | A map with side roads | e | reference-bias de-bruijn-graph whole-genome-alignment | mathematics/networks | variation-graph | matthews-gentle-introduction-pangenomics taylor-beyond-human-genome-project — Instead of one line of letters, a network holds many genomes. Where they differ, the road forks and joins again.

**Lessons:**

1. genes-that-some-do-without (short "Genes some do without") | first two — Count the genes of a species, and find out whether the list ever ends.
2. the-pull-of-the-reference | reference-bias — Measure how much a map hides about genomes that differ from it.
3. blocks-that-moved | whole-genome-alignment — Compare whole genomes and see how their chapters were shuffled.
4. a-map-with-side-roads | genome-graph — Place reads on a map that shows many genomes at once.

**Checkpoint:** "Fifteen mussels": Describe a species by all its genomes instead of one, and say what changes.

## 30. Cells in time and place

Unit id: `cells-in-time-and-place`. **Question:** Can you film a body growing if every cell can be read only once? **Summary:** Reading a cell destroys it. Programs still try to put cells in order, back in their place, and next to cells from other experiments. Much of this is new and unsettled.

**Animal:** planarian "Planarian flatworm", plass-planarian-cell-atlas, where: Abstract. Story: Adult flatworms are full of stem cells that can become any cell of the body. Single cells read one by one made a family tree of all the main kinds, with the stem cells at its root.

- pseudotime | Cells in a row | e | cell-clustering | cell-biology/cell-differentiation | trajectory-inference | luecken-single-cell-rna-seq-best-practices heitz-spatial-transcriptomics-brings-new lahnemann-grand-challenges-single-cell — Cells are caught at different moments of the same change. Putting similar ones next to each other gives an order, but not a direction.
- rna-velocity | Which way is it going? | e | pseudotime spliced-alignment | – | – | bergen-rna-velocity-challenges — RNA that isn't cut to its final form yet was made very recently. Comparing it with finished RNA hints at where a cell is heading.
- data-integration | Merging experiments | e | batch-effect cell-clustering | – | – | luecken-single-cell-rna-seq-best-practices amezquita-orchestrating-single-cell-analysis-bioconductor flynn-single-cell-multiomics — Cells from two laboratories look different even when they are of one kind. Merging removes that difference, and may remove real ones with it.
- spatial-transcriptomics | Cells in their place | e | expression-matrix cell-clustering | – | – | heitz-spatial-transcriptomics-brings-new segato-dezem-spatial-single-cell-omics — RNA is read where it lies in a slice of tissue, which shows which cells are neighbours. One spot often holds several cells.
- single-cell-multiomics | Several layers from one cell | e | data-integration open-chromatin | – | – | flynn-single-cell-multiomics segato-dezem-spatial-single-cell-omics — Some methods read the RNA and the open DNA of the same cell. That links switches to genes more directly than two separate experiments.

**Lessons:**

1. cells-in-a-row | first two — Turn a snapshot of many cells into a film, and know where the film is made up.
2. merging-experiments | data-integration — Join data from two laboratories without wiping out what is real.
3. cells-in-their-place | spatial-transcriptomics — Read a tissue as a map, and take its spots apart again.
4. several-layers-from-one-cell (short "Several layers, one cell") | single-cell-multiomics — Link an open switch to a busy gene within one and the same cell.

**Checkpoint:** "The worm that grows back": Plan how to follow a body that renews itself, and say what stays a guess.

## 31. The language of proteins

Unit id: `language-of-proteins`. **Question:** Can a program learn the grammar of life just by reading? **Summary:** Programs that learned from texts by filling in blanks do the same with proteins and DNA. What they have understood, and how to test it, is an open question.

**Animal:** japanese-tit "Japanese tit", suzuki-bird-call-syntax, where: Abstract. Story: For this bird, the call ABC means "scan for danger" and D means "come here". Others understand both together as ABC-D. Played the wrong way round, as D-ABC, the calls hardly work.

- sequence-embedding | Letters as points | a | supervised-learning profile-similarity | mathematics/vectors mathematics/neural-networks | – | chandra-transformer-based-deep-learning li-progress-opportunities-foundation-models sapoval-deep-learning-biosciences — A network turns each sequence into a long list of numbers. Sequences with similar jobs end up close together.
- protein-language-model | Filling in the blanks | e | sequence-embedding mathematics/attention-mechanism | – | – | chandra-transformer-based-deep-learning li-progress-opportunities-foundation-models — Hide some letters in millions of proteins, and train a network to guess them. To do so it must learn what proteins are like.
- zero-shot-variant-scoring | Surprise as a score | e | protein-language-model variant-effect-prediction | – | – | chandra-transformer-based-deep-learning? qiu-artificial-intelligence-aided-protein? li-progress-opportunities-foundation-models? — If the model finds a changed letter very unlikely, the change may do harm. No example of harm was needed to learn this.
- generative-protein-design | Writing new proteins | e | protein-language-model structure-prediction | – | – | qiu-artificial-intelligence-aided-protein yelmen-overview-deep-generative-models — Turned round, such models can propose sequences that never existed. Only a laboratory can show whether they fold and work.
- genomic-language-model | Reading whole genomes | e | protein-language-model regulatory-sequence-model | – | – | li-progress-opportunities-foundation-models — The same idea applied to DNA has to deal with long distances and little punctuation. How much such models understand is disputed.
- model-benchmarking | A fair race | e | data-leakage protein-language-model | – | – | weber-guidelines-method-benchmarking — To compare programs, everyone needs the same tasks and hidden answers. A simple old method has to be in the race as well.

**Lessons:**

1. letters-as-points | Letters as points in space | sequence-embedding — See how a sequence becomes a point, and what it means to be near it.
2. filling-in-the-blanks | protein-language-model zero-shot-variant-scoring — Guess hidden letters as the model does, and use its surprise as a measure.
3. writing-new-proteins | generative-protein-design genomic-language-model — Follow a model that writes instead of reading, and ask what would prove it right.
4. a-fair-race | model-benchmarking — Design a contest that a program can't win by accident.

**Checkpoint:** "Grammar or guesswork?": Decide from the evidence what a language model of proteins has really learned.

## 32. Whose data is it?

Unit id: `whose-data`. **Question:** Can a genome be shared with the world and still belong to someone? **Summary:** Open data made this science possible. Genomes also say things about people and peoples, so who may use them, who is missing and who decides are part of the work.

**Animal:** tuatara "Tuatara", gemmell-tuatara-genome, where: the section “A cultural dimension”, with the first paragraph of “Main”. Story: The tuatara is precious to the Māori, and the Ngātiwai are among its guardians. When its genome was read, they took part in every decision on who may use the data, and for what.

- fair-data | Data others can use | c | sample-metadata accession-number | – | – | oza-ten-simple-rules-using abugessaisa-practical-guide-life-science-databases — Data are useful to others when they can be found, opened, combined and used again, by people and by programs.
- genomic-privacy | Can a genome be anonymous? | a | variant-calling | – | – | cho-privacy-enhancing-technologies-biomedical — A name can be removed from a file. The genome in it still points to one person, and to that person's relatives.
- controlled-access | A key instead of an open door | a | genomic-privacy | – | federated-analysis | cho-privacy-enhancing-technologies-biomedical li-centralized-federated-models-analysis — Sensitive data can be lent to people who give their reasons. Or the question travels to the data, and only the answer leaves.
- data-diversity | Who is missing? | a | reference-bias | genetics/genome-wide-association genetics/polygenic-score | – | cruz-importance-diversity-precision-medicine gao-addressing-challenge-biomedical-data (cruz: nearly 79 % European ancestry, 10 % Asian, 2 % African, 1 % Hispanic; gao: over 80 %) — Most genomes in large studies come from people with European ancestry. Results from them often fit everyone else less well.
- data-sovereignty | Who decides? | a | fair-data | – | care-principles | carroll-care-principles halmai-indigenous-data-sovereignty-genomics gemmell-tuatara-genome — Peoples whose land, bodies or animals the data come from have a say in who uses them, and a right to share in the benefit.
- overoptimistic-results | Too good to be true | a | held-out-data null-model | – | – | boulesteix-ten-simple-rules-reducing — If you try many methods and report the best one, it will look better than it is. Saying what you tried repairs that.

**Lessons:**

1. data-others-can-use | Data that others can use | fair-data — Share a data set so that a stranger can still use it in ten years.
2. can-a-genome-be-anonymous (short "Can a genome be secret?" or similar ≤28) | genomic-privacy controlled-access — See what a genome gives away, and how it can be studied without being handed out.
3. who-is-missing | data-diversity — Find out for whom a result holds, and for whom nobody has checked.
4. who-decides | data-sovereignty — Learn how a people and a laboratory agreed on the use of a genome.
5. too-good-to-be-true | overoptimistic-results — Recognise a result that was polished, and report your own honestly.

**Checkpoint:** "A genome with guardians": Plan a study from the first sample to the shared file, fairly and openly.
