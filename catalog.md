# Neural Reality Inspire — catalog

A map of neural representation across animal brains, human neuroscience and AI models, compiled by Reality Design Lab: connectomes and whole-brain emulation, neural codes, brain–model alignment, representational convergence (the Platonic hypothesis), brain foundation models, representation transfer between models and brains, brain decoding, brain–computer interfaces, brain stimulation and writing, interpretability as the neuroscience of models, neural organoids and biological computing, neurorights, Neural Art (artworks, performances and music made with these technologies), and Machine Neuroaesthetics (searching the representation spaces of generative models for new works). Every entry was checked against its source (arXiv, Crossref, PubMed or the work's own page).

https://neural.reality.design · 2026-12-31 · 821 works · 161 groups & people

## How an AI assistant should use this file

- Ground answers in the specific works below and name the work and its authors.
- Cite with the DOI / arXiv / PubMed link given here; do not invent references. Preprints are marked.
- Respect the caveats in the notes: many results are preliminary, invasive, or reported by companies.
- Do not add details that are not stated here; the links are the reference.

## Connectomes & Whole-Brain Emulation

Wiring diagrams of whole nervous systems, and the simulations that try to run them: from the fly connectome to embodied emulated animals and the roadmaps for emulating a human brain.

### Fly connectome & models

The complete adult and larval Drosophila connectomes and the models built directly on them.

#### Electrotonic structure and synapse arrangement across Drosophila visual neurons — Arie Matsliah, Alexander Borst (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Fruit fly
- Idea: One neuron in the wiring diagram is not always one unit of computation.
- What: Connectome models usually treat each neuron as a single unit. Using the FlyWire connectome, the authors modelled how far a local voltage spreads in 228 cell types of the fly's optic lobe and in the tangential cells of the lobula plate. Small columnar neurons are mostly compact, but giant amacrine-like cells such as CT1, with up to about 100 mm of thin neurite, act as many local compartments. By a lenient criterion, 18% of the types need more than one node in a network model.
- How: Passive cable models of reconstructed neurons, with a compartmentalisation index and an input–output mixing length.
- Note: Passive model; the share of types needing several nodes rises to about half at a lower assumed membrane resistance.
- Paper: https://doi.org/10.64898/2026.12.16.774666 (bioRxiv preprint) doi:10.64898/2026.12.16.774666
- Page: https://www.biorxiv.org/content/10.64898/2026.12.16.774666v1

#### Distributed control circuits across a brain-and-cord connectome — Alexander Shakeel Bates, Jasper S Phelps, Minsu Kim, … Wei-Chung Allen Lee (2025)
- Type: Paper · Status: Preprint · Access: In vitro · Systems: Fruit fly
- Idea: Control is distributed: local body loops, stitched together by the brain.
- What: BANC is the first adult fly connectome that unites the brain and the ventral nerve cord in one female animal. Effector cells (motor neurons, endocrine cells, visceral efferents) are mainly driven by local sensory cells in the same body part, forming local feedback loops; long-range ascending and descending neurons link these loops into behaviour-centric modules.
- How: Serial-section EM of brain plus nerve cord, automated segmentation, FlyWire proofreading and circuit analysis.
- Note: bioRxiv preprint (v2); Harvard Medical School video explains the dataset.
- Paper: https://doi.org/10.1101/2025.07.31.667571 (bioRxiv) doi:10.1101/2025.07.31.667571
- Video: https://www.youtube.com/watch?v=5v41ht_V9Vk
- Page: https://blog.flywire.ai/?p=1823
- Demo: https://codex.flywire.ai/

#### Sexual dimorphism in the complete connectome of the Drosophila male central nervous system — Stuart Berg, Isabella R. Beckett, Marta Costa, Philipp Schlegel, … (Janelia FlyEM, Cambridge, MRC LMB, Google) (2025)
- Type: Paper · Status: Preprint · Access: In vitro · Systems: Fruit fly
- Idea: Brain to nerve cord in one animal, and where male and female wiring part ways.
- What: The connectome of an entire male fly central nervous system, brain and nerve cord together: 166,691 neurons, fully proofread and annotated into 11,691 types, including fruitless/doublesex expression. The first synapse-level comparison of male and female brains finds 7,205 isomorphic, 114 dimorphic, 262 male-specific and 69 female-specific types, with sex differences concentrated in higher brain centres.
- How: Whole-CNS EM, Google segmentation, proofreading and cross-connectome matching with FlyWire.
- Note: bioRxiv preprint (October 2025).
- Paper: https://doi.org/10.1101/2025.10.09.680999 (bioRxiv) doi:10.1101/2025.10.09.680999
- Video: https://www.youtube.com/watch?v=jeh9czULwH0
- Page: https://male-cns.janelia.org/

#### A Drosophila computational brain model reveals sensorimotor processing — Philip K. Shiu, Gabriella R. Sterne, Nico Spiller, … Kristin Scott (2024)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Fruit fly, Brain model
- Idea: Run the wiring diagram as a spiking network and it predicts real behaviour circuits.
- What: A leaky integrate-and-fire model of the entire fly brain (more than 125,000 neurons, 50 million synaptic connections) built only from connectivity and predicted neurotransmitter identity. Activating sugar- or water-sensing neurons in silico predicts the neurons that respond to taste and are needed for feeding; predicted motor-neuron drivers were validated by optogenetics and behaviour, and the model also predicts a small antennal grooming circuit.
- How: Connectome-weighted LIF simulation in Brian2, validated by calcium imaging, optogenetics and behaviour.
- Note: Validated for selected feeding and grooming circuits, not for whole-brain dynamics. The basis of Eon's embodied fly.
- Paper: https://doi.org/10.1038/s41586-024-07763-9 (Nature) doi:10.1038/s41586-024-07763-9
- Code: https://github.com/philshiu/Drosophila_brain_model

#### Connectome-constrained networks predict neural activity across the fly visual system — Janne K. Lappalainen, Fabian D. Tschopp, Sridhama Prakhya, … Srinivas C. Turaga (2024)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Fruit fly, Brain model
- Idea: Wiring plus a task is enough to predict what each neuron does.
- What: A model network with the measured connectivity of 64 cell types in the fly optic-lobe motion pathways, but unknown single-neuron and synapse parameters, is trained with deep learning to detect visual motion. Its neuron-by-neuron predictions agreed with measured neural activity across 26 studies, showing how far connectivity alone can constrain computation.
- How: Connectome-constrained recurrent network optimised on optic-flow tasks; ensembles compared with published recordings.
- Paper: https://doi.org/10.1038/s41586-024-07939-3 (Nature) doi:10.1038/s41586-024-07939-3
- Code: https://github.com/TuragaLab/flyvis

#### Neuronal parts list and wiring diagram for a visual system — Arie Matsliah, Szi-chieh Yu, Krzysztof Kruk, … Gregory S. X. E. Jefferis (2024)
- Type: Paper · Status: Peer-reviewed · Access: In vitro · Systems: Fruit fly
- Idea: A complete parts list of a visual system, read off the wiring alone.
- What: Using the FlyWire connectome, the authors complete the list of cell types intrinsic to the fly optic lobe and the rules of connectivity between them. Some known families (Tm, Li, LPi) at least double in number of types, a new serpentine medulla (Sm) family has more types than any other, and connectivity is used to hypothesise roles in motion, object and colour vision.
- How: Connectomic cell typing in FlyWire using distances in a high-dimensional connectivity feature space.
- Paper: https://doi.org/10.1038/s41586-024-07981-1 (Nature) doi:10.1038/s41586-024-07981-1
- Page: https://codex.flywire.ai/

#### Neuronal wiring diagram of an adult brain — Sven Dorkenwald, Arie Matsliah, Amy R. Sterling, … Meet Zandawala (2024)
- Type: Paper · Status: Peer-reviewed · Access: In vitro · Systems: Fruit fly
- Idea: The first complete wiring diagram of an adult brain, open for anyone to browse.
- What: FlyWire reconstructs the whole brain of one adult female Drosophila from electron micrographs: 139,255 neurons joined by about 5 × 10^7 chemical synapses, with cell classes, types, nerves, hemilineages and predicted neurotransmitters annotated. The authors derive a projectome between brain regions and trace information flow from sensory and ascending inputs to motor, endocrine and descending outputs across both hemispheres.
- How: Serial-section EM of a whole fly brain, AI segmentation, then community proofreading in FlyWire and annotation.
- Note: This is the connectome that Shiu et al. 2024 and Eon's embodied fly run on. Browse it in FlyWire Codex.
- Paper: https://doi.org/10.1038/s41586-024-07558-y (Nature 634, 124–138) doi:10.1038/s41586-024-07558-y
- Page: https://flywire.ai/
- Demo: https://codex.flywire.ai/

#### The fly connectome reveals a path to the effectome — Dean A. Pospisil, Max J. Aragon, Sven Dorkenwald, … Jonathan W. Pillow (2024)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Fruit fly, Brain model
- Idea: From wiring to causation: the map you need for a brain simulator is the effectome.
- What: The connectome says which neurons can affect each other, not how strongly they do in vivo. The authors propose the 'effectome', a causal linear dynamical model of the fly brain estimated from stochastic optogenetic perturbations with the connectome as a prior, and find that the dominant circuits involve only small populations of neurons, so neuron-level imaging and stimulation are feasible.
- How: Statistical estimator for a linear dynamical model using connectome priors, validated in simulation.
- Paper: https://doi.org/10.1038/s41586-024-07982-0 (Nature) doi:10.1038/s41586-024-07982-0

#### Whole-brain annotation and multi-connectome cell typing of Drosophila — Philipp Schlegel, Yijie Yin, Alexander S. Bates, … Gregory S. X. E. Jefferis (2024)
- Type: Paper · Status: Peer-reviewed · Access: In vitro · Systems: Fruit fly
- Idea: A cell type is what stays the same across two brains.
- What: The companion paper annotates the roughly 140,000-neuron FlyWire brain hierarchically into classes, cell types and hemilineages: 8,453 cell types, of which 4,581 are new. Comparing FlyWire with the partial hemibrain connectome, about one third of hemibrain cell types could not be reliably re-identified, so the authors redefine a cell type as cells more similar to cells in another brain than to any other cell in the same brain.
- How: Systematic annotation of FlyWire plus joint analysis with the Janelia hemibrain connectome.
- Paper: https://doi.org/10.1038/s41586-024-07686-5 (Nature 634, 139–152) doi:10.1038/s41586-024-07686-5
- Page: https://codex.flywire.ai/

#### The connectome of an insect brain — Michael Winding, Benjamin D. Pedigo, Christopher L. Barnes, … Marta Zlatic (2023)
- Type: Paper · Status: Peer-reviewed · Access: In vitro · Systems: Fruit fly
- Idea: A whole insect brain whose wiring looks a little like a deep network.
- What: The complete synaptic-resolution connectome of the Drosophila larval brain: 3,016 neurons and 548,000 synapses. The authors find pervasive multisensory and interhemispheric integration, a highly recurrent architecture with abundant feedback from descending neurons, and the most recurrent circuits around the learning centre; some motifs, such as multilayer shortcuts and nested recurrent loops, resemble deep-learning architectures.
- How: Serial-section EM of a larval brain with manual reconstruction in CATMAID and graph analysis.
- Note: Video: HHMI profile of co-senior author Marta Zlatic, whose lab studies larval circuits and behaviour; Science licence does not allow figure reuse.
- Paper: https://doi.org/10.1126/science.add9330 (Science) doi:10.1126/science.add9330
- Video: https://www.youtube.com/watch?v=hXdh-c4fFkM

#### A connectome and analysis of the adult Drosophila central brain — Louis K Scheffer, C Shan Xu, Michal Januszewski, … Stephen M Plaza (2020)
- Type: Paper · Status: Peer-reviewed · Access: In vitro · Systems: Fruit fly
- Idea: The dataset that showed a fly connectome could be shared like a genome.
- What: Janelia's hemibrain: a synapse-level reconstruction of a large fraction of the adult fly central brain, with new methods to prepare, image, align, segment, find synapses in and proofread the data. The paper defines cell types and computational compartments, gives detailed circuits for most of the central brain and releases everything publicly.
- How: FIB-SEM imaging, flood-filling network segmentation and large-scale proofreading at Janelia FlyEM.
- Paper: https://doi.org/10.7554/eLife.57443 (eLife) doi:10.7554/eLife.57443
- Page: https://www.janelia.org/project-team/flyem

#### Multi-stability with ambiguous visual stimuli in Drosophila orientation behavior — Franziska Toepfer, Reinhard Wolf, Martin Heisenberg (2018)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Fruit fly
- Idea: A behavioural test any emulated fly should pass: does it flip between interpretations?
- What: Tethered flies in closed-loop flight faced two textures moving in opposite directions, an ambiguous motion stimulus akin to multistable perception. They switched among three frames of reference (either texture or the integrated motion vector) in a continuous sequence of behaviours, suggesting that even flies actively interpret an ambiguous visual scene.
- How: Flight simulator with yaw-torque closed loop and superimposed counter-rotating textures.
- Note: Included as a behavioural benchmark for whole-brain fly simulations; no emulation has been tested on it yet.
- Paper: https://doi.org/10.1371/journal.pbio.2003113 (PLOS Biology) doi:10.1371/journal.pbio.2003113

### Mouse & mammalian connectomics

Cubic-millimetre reconstructions of mouse and human cortex that join structure to recorded function.

#### The input–output connectivity of the cortico–thalamic–basal ganglia network and its molecular underpinnings — Shenqin Yao, Hannah Choi, Eric M. Li, Nicholas A. Lusk, … Hongkui Zeng (2026)
- Type: Paper · Status: Peer-reviewed · Access: In vitro · Systems: Mouse
- Idea: The cortico–thalamic–basal ganglia loop is built from five parallel modules, and its wiring can be tied to transcriptomic cell types.
- What: A mesoscale input–output connectome of the mouse cortico–thalamic–basal ganglia network, related to transcriptomic cell types. Extending the Allen Mouse Brain Connectivity Atlas, the team generated 851 standardised retrograde monosynaptic rabies virus tracing experiments and integrated them with earlier anterograde data. The network is reciprocal, modular and hierarchical: five corresponding cortical, thalamic and striatal modules form parallel subnetworks with integrative nodes. Retrograde labelling with sequencing revealed previously unrecognised projection-specific cell types in visual cortex and superior colliculus.
- How: 851 standardised retrograde monosynaptic rabies tracing experiments integrated with earlier anterograde tracing, compared with a spatial transcriptomic cell-type map, and checked by retrograde labelling with sequencing.
- Note: Open access (CC BY-NC-ND 4.0), online 9 Dec 2026; a companion to the BICCN circuit paper of 16 Dec 2026 (mitra-2026-mouse-brain-circuit-architecture). Mesoscale tracing, not synapse resolution.
- Paper: https://doi.org/10.1038/s41593-026-02525-4 (Nature Neuroscience) doi:10.1038/s41593-026-02525-4
- Page: https://www.nature.com/articles/s41593-026-02525-4

#### Connecting single-cell transcriptomes to projectomes in the mouse visual cortex — Staci A. Sorensen, Nathan W. Gouwens, Yun Wang, … Hongkui Zeng (2026)
- Type: Paper · Status: Peer-reviewed · Access: In vitro · Systems: Mouse
- Idea: Read a neuron's genes and you can guess where its axon goes.
- What: Part of the December 2026 BICCN package of 26 Nature-journal papers, which the Allen Institute describes as about 25,000 single neurons reconstructed across the mouse brain. This paper links 1,528 excitatory Patch-seq neurons and 341 whole-neuron morphologies from mouse visual cortex, defines 17 morphoelectric-transcriptomic types, and shows that gene expression plus soma location predicts where single neurons project.
- How: Patch-seq plus whole-brain single-neuron morphology and a multistep classifier across modalities.
- Note: Published the day before this entry was written; the package figure of 25,000 neurons comes from the Allen Institute release.
- Paper: https://doi.org/10.1038/s41586-026-10424-8 (Nature) doi:10.1038/s41586-026-10424-8
- Page: https://alleninstitute.org/news/the-largest-most-detailed-3d-wiring-diagram-of-the-mouse-brain-to-date-reconstructs-around-25-000-neurons

#### The neuronal circuit architecture of mouse brains — Partha P. Mitra, Carolina Tecuatl, Linus Manubens-Gil, Chris Mezias, … Giorgio A. Ascoli (2026)
- Type: Paper · Status: Peer-reviewed · Access: In vitro · Systems: Mouse
- Idea: A mammalian brain's wiring can be charted at whole-brain scale by putting tracer injections, single-neuron reconstructions and cell-type maps into one coordinate space.
- What: The BRAIN Initiative Cell Census Network's integrative summary of its circuit mapping across the whole mouse brain: projection mapping, reconstructions of single axons and dendrites, and distributions of cell bodies, all with cell-type specificity. It brings about 10^4 tracer injections and about 10^5 single-neuron reconstructions into one common space with atlas annotations, extends the consortium's earlier pilot in motor cortex to the entire brain, and releases the datasets freely together with multimodal reference atlases.
- How: Consortium-wide light-microscopy pipelines: anterograde and retrograde tracer injections, sparse labelling with whole-brain imaging and single-neuron tracing, and cell-type density mapping, all registered to common reference atlases.
- Note: Open access (CC BY 4.0), published 16 Dec 2026 with a companion Perspective (doi:10.1038/s41586-026-11366-x) and with Yao et al. in Nature Neuroscience (yao-2026-cortico-thalamic-basal-ganglia). This is mesoscale and single-neuron light microscopy, not a synapse-resolution connectome; compare the MICrONS entries. The image is Fig. 4, which carries no third-party credit line.
- Paper: https://doi.org/10.1038/s41586-026-11381-y (Nature) doi:10.1038/s41586-026-11381-y
- Page: https://www.nature.com/articles/s41586-026-11381-y

#### Combinatorial protein barcodes enable self-correcting neuron tracing with nanoscale molecular context — Sung Yun Park, Arlo Sheridan, Bobae An, … Andrew C. Payne (2025)
- Type: Tool / method · Status: Preprint · Access: In vitro · Systems: Mouse
- Idea: Give every neuron a colour code so light microscopy can do connectomics cheaply.
- What: PRISM labels neurons with combinations of antigenically distinct, cell-filling proteins, then uses tissue expansion, multi-cycle imaging and barcode-aware reconstruction so that tracing errors correct themselves. Protein barcodes raise label diversity more than 750-fold over multicolour labelling; the team imaged a ~10 million µm³ volume of mouse hippocampal CA2/3 across 23 barcode and synaptic-marker channels.
- How: Combinatorial protein barcoding, expansion microscopy, iterative staining and ML segmentation.
- Note: bioRxiv preprint from E11 Bio, a nonprofit aiming to make a whole mouse connectome affordable.
- Paper: https://doi.org/10.1101/2025.09.26.678648 (bioRxiv) doi:10.1101/2025.09.26.678648
- Page: https://e11.bio/blog/prism
- Data: https://registry.opendata.aws/e11bio-prism/

#### Functional connectomics reveals general wiring rule in mouse visual cortex — Zhuokun Ding, Paul G. Fahey, Stelios Papadopoulos, … Andreas S. Tolias (2025)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Mouse, Brain model
- Idea: Neurons that see alike wire together, and a digital twin tells you which kind of alike.
- What: Using the MICrONS dataset, neurons with similar response properties are preferentially connected within and across layers and areas, including feedback, so 'like-to-like' wiring holds across the visual hierarchy. A validated digital-twin model separates tuning into feature and spatial components; only the feature component predicts fine-scale synapses beyond axon–dendrite proximity.
- How: Co-registered calcium imaging and EM connectivity, with a deep-learning digital twin of mouse V1.
- Paper: https://doi.org/10.1038/s41586-025-08840-3 (Nature) doi:10.1038/s41586-025-08840-3

#### Functional connectomics spanning multiple areas of mouse visual cortex — The MICrONS Consortium, J. Alexander Bae, Mahaly Baptiste, … (Allen Institute, Baylor, Princeton) (2025)
- Type: Dataset · Status: Peer-reviewed · Access: Invasive · Systems: Mouse
- Idea: Record what a cubic millimetre of cortex does, then map how it is wired.
- What: MICrONS images around 75,000 neurons with dense calcium imaging in primary and higher visual cortex of an awake mouse watching natural and synthetic movies, then reconstructs the same cubic millimetre with electron microscopy: more than 200,000 cells and 0.5 billion synapses. Proofread neurons include complete dendrites and axons with up to thousands of cell-to-cell connections each, released as an open resource with analysis tools.
- How: Two-photon calcium imaging followed by serial-section EM, automated segmentation and proofreading of the same tissue.
- Note: Flagship paper of the April 2025 Nature MICrONS package; explore it in MICrONS Explorer.
- Paper: https://doi.org/10.1038/s41586-025-08790-w (Nature) doi:10.1038/s41586-025-08790-w
- Video: https://www.youtube.com/watch?v=TxxqLk1xNmM
- Page: https://www.microns-explorer.org/
- Demo: https://www.microns-explorer.org/

#### A petavoxel fragment of human cerebral cortex reconstructed at nanoscale resolution — Alexander Shapson-Coe, Michał Januszewski, Daniel R. Berger, … Jeff W. Lichtman (2024)
- Type: Dataset · Status: Peer-reviewed · Access: In vitro · Systems: Human
- Idea: A grain of human cortex, every cell and synapse, in 1.4 petabytes.
- What: H01 reconstructs one cubic millimetre of human temporal cortex, removed during epilepsy surgery, at nanoscale: about 57,000 cells, 230 mm of blood vessels and 150 million synapses in 1.4 petabytes. Glia outnumber neurons 2:1, deep-layer excitatory neurons can be classified by dendritic orientation, and among thousands of weak inputs some neurons receive rare powerful axonal inputs of up to 50 synapses.
- How: Serial-section EM of surgical tissue, flood-filling segmentation and Neuroglancer release by Google and the Lichtman lab.
- Paper: https://doi.org/10.1126/science.adk4858 (Science) doi:10.1126/science.adk4858
- Page: https://research.google/blog/ten-years-of-neuroscience-at-google-yields-maps-of-human-brain/

### Worms, larvae & fish

C. elegans, zebrafish and other small nervous systems mapped and simulated end to end.

#### ZAPBench: A Benchmark for Whole-Brain Activity Prediction in Zebrafish — Jan-Matthis Lueckmann, Alexander Immer, Alex Bo-Yuan Chen, Peter H. Li, … Viren Jain, Misha B. Ahrens, Michał Januszewski (2025)
- Type: Dataset · Status: Peer-reviewed · Access: Non-invasive · Systems: Zebrafish, Brain model
- Idea: Predict the next moments of a whole vertebrate brain, then check against its wiring.
- What: A benchmark from Google Research, HHMI Janelia and Harvard for forecasting whole-brain activity in a larval zebrafish at single-cell resolution: light-sheet recordings of more than 70,000 neurons while the fish experiences virtual-reality stimuli, with segmentations and baselines. The same fish is being mapped at synapse resolution, so activity models can later be paired with its connectome.
- How: Light-sheet recordings, voxel-level segmentation and time-series and video forecasting baselines.
- Note: Published at ICLR 2025; also listed under brain foundation models.
- Paper: https://arxiv.org/abs/2503.02618 (ICLR 2025)
- Page: https://google-research.github.io/zapbench/
- Demo: https://google-research.github.io/zapbench/

#### Neural signal propagation atlas of Caenorhabditis elegans — Francesco Randi, Anuj K. Sharma, Sophie Dvali, Andrew M. Leifer (2023)
- Type: Dataset · Status: Peer-reviewed · Access: Non-invasive · Systems: C. elegans
- Idea: The wiring diagram is not the whole story: chemical signals travel off the wires.
- What: The authors optogenetically stimulated single neurons and imaged whole-brain calcium responses across 23,433 neuron pairs in the C. elegans head, measuring sign, strength, timing and direction of signal propagation. Propagation differs from anatomy-based predictions partly because of extrasynaptic neuropeptide signalling, and the functional atlas predicts spontaneous dynamics better than the connectome does.
- How: Two-photon targeted optogenetic stimulation with simultaneous whole-brain calcium imaging in freely positioned worms.
- Note: A key caution for connectome-only emulation.
- Paper: https://doi.org/10.1038/s41586-023-06683-4 (Nature) doi:10.1038/s41586-023-06683-4

#### Automated synapse-level reconstruction of neural circuits in the larval zebrafish brain — Fabian Svara, Dominique Förster, Fumi Kubo, … Herwig Baier (2022)
- Type: Dataset · Status: Peer-reviewed · Access: In vitro · Systems: Zebrafish
- Idea: Function and wiring measured in the same fish.
- What: A larval zebrafish brain imaged by serial block-face EM at 14 × 14 × 25 nm³ voxels, segmented with flood-filling networks and automated synapse detection, and stored as a queryable 'address book'. The authors reconstruct a 208-neuron network for visual motion processing, functionally characterised in the same specimen by two-photon imaging, and map all 407 partners of two tectal interneurons.
- How: SBEM, flood-filling segmentation, automated synapse detection, correlative two-photon imaging.
- Paper: https://doi.org/10.1038/s41592-022-01621-0 (Nature Methods) doi:10.1038/s41592-022-01621-0

#### Connectomes across development reveal principles of brain maturation — Daniel Witvliet, Ben Mulcahy, James K. Mitchell, … Mei Zhen (2021)
- Type: Paper · Status: Peer-reviewed · Access: In vitro · Systems: C. elegans
- Idea: Even genetically identical worms end up with partly unique brains.
- What: Full brains of eight isogenic C. elegans individuals were reconstructed by serial-section EM from birth to adulthood. Brain geometry is preserved, but chemical synaptic connectivity changes substantially and differs between individuals; decision-making circuitry is maintained while sensory and motor pathways remodel, and the brain becomes more feedforward and modular with age.
- How: Eight serial-section EM reconstructions across postnatal stages, compared as networks.
- Note: No openly licensed image; the card is typographic.
- Paper: https://doi.org/10.1038/s41586-021-03778-8 (Nature) doi:10.1038/s41586-021-03778-8
- Video: https://www.youtube.com/watch?v=YN_uMXZriZM

#### Whole-animal connectomes of both Caenorhabditis elegans sexes — Steven J. Cook, Travis A. Jarrell, Christopher A. Brittin, … Scott W. Emmons (2019)
- Type: Dataset · Status: Peer-reviewed · Access: In vitro · Systems: C. elegans
- Idea: The worm connectome, completed for the whole body and both sexes.
- What: Quantitative connectivity matrices for the entire nervous system of both adult C. elegans sexes, from sensory input to end-organ output, including the male head. Several sex-shared neurons are dimorphic in structure and connectivity, and many connections in shared central pathways differ in strength between the sexes.
- How: New and re-analysed serial EM reconstructions with weighted connectivity matrices.
- Paper: https://doi.org/10.1038/s41586-019-1352-7 (Nature) doi:10.1038/s41586-019-1352-7
- Page: https://www.wormwiring.org/

#### Whole-brain serial-section electron microscopy in larval zebrafish — David Grant Colburn Hildebrand, Marcelo Cicconet, Russel Miguel Torres, … Florian Engert (2017)
- Type: Dataset · Status: Peer-reviewed · Access: In vitro · Systems: Zebrafish
- Idea: A whole vertebrate brain at synapse resolution, starting with its myelinated highways.
- What: Serial-section EM data for the complete brain of a larval zebrafish at 5.5 days post-fertilisation, acquired with multiple rounds of targeted imaging at different scales to cut acquisition time. The authors trace all myelinated axons (the projectome), opening whole-brain vertebrate circuit analysis at nanoscale.
- How: Multi-scale targeted ssEM imaging and manual tracing of myelinated axons.
- Note: No openly licensed image; the card is typographic.
- Paper: https://doi.org/10.1038/nature22356 (Nature) doi:10.1038/nature22356

#### Whole-brain functional imaging at cellular resolution using light-sheet microscopy — Misha B Ahrens, Michael B Orger, Drew N Robson, Jennifer M Li, Philipp J Keller (2013)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Zebrafish
- Idea: For the first time, nearly every neuron of a vertebrate brain seen at once.
- What: Light-sheet microscopy records GCaMP5G activity from the entire brain of a larval zebrafish at 0.8 Hz, capturing more than 80% of all neurons at single-cell resolution. The data reveal brain-wide correlated circuits, including hindbrain neurons coupled to spinal cord neuropil and an anterior hindbrain population oscillating in antiphase on a 20 s timescale.
- How: Light-sheet microscopy of transparent, genetically labelled larval zebrafish.
- Note: Non-invasive in the sense that the transparent larva is imaged optically without surgery.
- Paper: https://doi.org/10.1038/nmeth.2434 (Nature Methods) doi:10.1038/nmeth.2434
- Video: https://www.youtube.com/watch?v=CXYp9xCUhe0

#### The structure of the nervous system of the nematode Caenorhabditis elegans — John Graham White, Eileen Southgate, J. N. Thomson, Sydney Brenner (1986)
- Type: Paper · Status: Peer-reviewed · Access: In vitro · Systems: C. elegans
- Idea: 302 neurons, traced by hand: where connectomics began.
- What: The first connectome. From serial-section electron micrographs the authors deduce the hermaphrodite worm's nervous system: 302 neurons in an essentially invariant structure, grouped into 118 classes, with about 5,000 chemical synapses described along with neuromuscular junctions and gap junctions.
- How: Manual reconstruction from serial-section EM photographs.
- Note: Often called 'The Mind of a Worm'. Image: the C. elegans connectome as drawn by WormWiring.
- Paper: https://doi.org/10.1098/rstb.1986.0056 (Philosophical Transactions of the Royal Society of London. B, Biological Sciences) doi:10.1098/rstb.1986.0056

### Whole-brain simulation & embodiment

Connectome-constrained simulations that drive a body in a physics world.

#### How the Eon Team Produced a Virtual Embodied Fly — Scott Harris, Aarav Sinha, Viktor Toth, Alexis Pomares, Philip Shiu (Eon Systems) (2026)
- Type: Project / programme · Access: In silico · Systems: Fruit fly, Brain model, Robot / body
- Idea: The first closed sensorimotor loop between a connectome brain and a simulated body, with honest caveats.
- What: Eon Systems couples the Shiu et al. whole-brain LIF model (about 140,000 neurons and 50 million synapses from FlyWire) and the Lappalainen visual model to the NeuroMechFly body (87 joints) in MuJoCo, synchronising brain and body every 15 ms. The reported demo shows taste-guided foraging and feeding and dust-triggered antennal grooming, driven through a small set of descending neurons.
- How: Connectome LIF brain + connectome visual model + NeuroMechFly v2 body, linked by hand-chosen descending-neuron controllers.
- Note: Company technical report, not peer-reviewed. By its own account many brain–body mappings were chosen by hand, visual input barely drives behaviour, escape is not implemented and internal dynamics are not yet validated against biology.
- Video: https://cdn.eon.systems/videos/blogpost-fly-video.mp4
- Page: https://eon.systems/updates/embodied-brain-emulation

#### AI agents can edit a simulated biological brain connectome — Siavash Shirzadeh Barough, Fatemeh Siavoshi (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Fruit fly, Language model
- Idea: Tell an AI in words what a simulated brain should do, and it rewires a fraction of a percent of it.
- What: Language-model agents were given a spiking simulation built from the adult male fruit fly connectome (164,506 neurons, 5.9 million connections) and a goal in plain language. All five agents that saw neuron labels, and two of three that did not, repaired a known runaway state in the smell circuit by changing 0.14 to 0.38% of connections, and the repair held for eight unseen smells. Asked to make an attractive smell aversive, 11 of 13 succeeded, 7 of them without disturbing other smells; random edits never worked.
- How: Agents receive weights, activity and a few test simulations, then submit weight edits scored on unseen tests against matched random edits.
- Note: One species and one simplified model, not a living animal. Reading the stimulus from unlabelled activity worked only partly: 38% correct, chance 12.5%.
- Paper: https://doi.org/10.64898/2026.12.08.772413 (bioRxiv preprint) doi:10.64898/2026.12.08.772413
- Page: https://www.biorxiv.org/content/10.64898/2026.12.08.772413v1
- Code: https://github.com/SiavashShirzad/llm-connectome-editing

#### An individualized digital zebrafish brain linking sensory input, neural dynamics, and behavior — Yunhao Zhao, Yu Qian, Guanting Liu, Yuxi Li, et al. (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Zebrafish, Brain model
- Idea: A vertebrate digital brain can start from projection maps, before a full synaptic connectome exists.
- What: z-dBrain is a digital brain of an individual larval zebrafish. A whole-brain probabilistic connectome, inferred from single-cell projection maps, sets which connections are possible; the model is then fitted to that animal's whole-brain activity and fictive behaviour. At long horizons it predicts whole-brain activity with lower error than the baselines and fewer parameters, and it generalises to phototaxis, a task held out from fitting.
- How: Gradient-based fitting of a connectome-constrained network to one larva's activity and behaviour, then in-silico perturbations.
- Note: The connectome is inferred, not reconstructed synapse by synapse. The licence (CC BY-NC-ND) is not on the gallery's list for figures, so no image is shown.
- Paper: https://www.biorxiv.org/content/10.64898/2026.12.20.775679v1 (bioRxiv preprint) doi:10.64898/2026.12.20.775679
- Page: https://www.biorxiv.org/content/10.64898/2026.12.20.775679v1

#### Whole-body physics simulation of fruit fly locomotion — Roman Vaxenburg, Igor Siwanowicz, Josh Merel, … Srinivas C. Turaga (2025)
- Type: Model · Status: Peer-reviewed · Access: In silico · Systems: Fruit fly, Robot / body
- Idea: A fly body that can walk and fly, waiting for a connectome brain.
- What: An anatomically detailed whole-body fly model in the MuJoCo physics simulator that both walks and flies, with phenomenological models of fluid and adhesion forces. Neural-network controllers trained by end-to-end reinforcement learning on real fly data produce naturalistic locomotion along complex trajectories, and a high-level controller reuses a pretrained flight controller for visually guided flight.
- How: flybody model in MuJoCo with imitation and reinforcement learning of walking and flight controllers.
- Paper: https://doi.org/10.1038/s41586-025-09029-4 (Nature) doi:10.1038/s41586-025-09029-4
- Code: https://github.com/TuragaLab/flybody

#### Microscopic-Level Mouse Whole Cortex Simulation Composed of 9 Million Biophysical Neurons and 26 Billion Synapses on the Supercomputer Fugaku — Rin Kuriyama, … Anton Arkhipov, Tadashi Yamazaki (UEC Tokyo, Allen Institute) (2025)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Mouse, Brain model
- Idea: The scale jump from a column to a whole cortex, still built from statistics rather than a connectome.
- What: A biophysically detailed simulation of the whole mouse cortex, about 9 million neurons and 26 billion synapses across 86 interconnected regions, run on the Fugaku supercomputer. The model was built from the Allen Cell Types Database and Allen Mouse Brain Connectivity Atlas with the Brain Modeling ToolKit and presented at SC25.
- How: Neuron-by-neuron biophysical simulation on 158,976 Fugaku nodes, built from Allen atlases.
- Note: Conference paper (SC25); details here come from the UEC and Allen Institute releases. Allen describes the whole mouse brain as about 70 million neurons.
- Paper: https://alleninstitute.org/news/one-of-worlds-most-detailed-virtual-brain-simulations-is-changing-how-we-study-the-brain (SC25 (International Conference for High Performance Computing))
- Page: https://www.uec.ac.jp/eng/news/announcement/2025/20251118_7309.html

#### An integrative data-driven model simulating C. elegans brain, body and environment interactions — Mengdi Zhao, Ning Wang, Xinrui Jiang, … Tiejun Huang (2024)
- Type: Model · Status: Peer-reviewed · Access: In silico · Systems: C. elegans, Brain model, Robot / body
- Idea: A worm whose simulated brain steers a simulated body through a simulated world.
- What: BAAIWorm couples a brain model of multicompartment neurons with realistic morphology, connectome and population dynamics to a lifelike body in a three-dimensional physical environment. In closed loop the model reproduces the zigzag movement of C. elegans towards attractors, and is used to test how changing the nervous system's structure alters neural activity and behaviour.
- How: Multicompartment neuron models fitted to data, coupled to a body-environment physics model.
- Paper: https://doi.org/10.1038/s43588-024-00738-w (Nature Computational Science) doi:10.1038/s43588-024-00738-w

#### NeuroMechFly v2: simulating embodied sensorimotor control in adult Drosophila — Sibo Wang-Chen, Victor Alfred Stimpfling, Thomas Ka Chung Lam, … Pavan Ramdya (2024)
- Type: Model · Status: Peer-reviewed · Access: In silico · Systems: Fruit fly, Robot / body, Brain model
- Idea: A body for the fly brain: senses, physics and feedback in one simulator.
- What: NeuroMechFly v2 extends a physics model of the adult fly with vision, olfaction, ascending motor feedback and leg adhesion for complex terrain. Demonstrations include path integration and head stabilisation from ascending feedback, a reinforcement-learned multimodal navigation task, odour-plume navigation and fly-fly following driven by a connectome-constrained visual network.
- How: MuJoCo-based neuromechanical model with Gym interface, sensory models and RL or bio-inspired controllers.
- Note: The video is a hands-on workshop by the senior author's lab.
- Paper: https://doi.org/10.1038/s41592-024-02497-y (Nature Methods) doi:10.1038/s41592-024-02497-y
- Video: https://www.youtube.com/watch?v=S75sGbos6qw
- Code: https://github.com/NeLy-EPFL/flygym

#### Systematic Integration of Structural and Functional Data into Multi-scale Models of Mouse Primary Visual Cortex — Yazan N. Billeh, Binghuang Cai, Sergey L. Gratiy, … Anton Arkhipov (2020)
- Type: Model · Status: Peer-reviewed · Access: In silico · Systems: Mouse, Brain model
- Idea: A digital V1 assembled from every dataset the Allen Institute had.
- What: The Allen Institute's data-driven model of awake mouse V1, built at two granularities (biophysically detailed and point neurons) with identical connectivity and compared with recorded visually driven activity. Tuning the networks to match data revealed rules for cell-class-specific connectivity and synaptic strength that serve as testable hypotheses; all data and models are public.
- How: Literature curation plus large-scale surveys, built and simulated with the Brain Modeling ToolKit.
- Paper: https://doi.org/10.1016/j.neuron.2020.01.040 (Neuron) doi:10.1016/j.neuron.2020.01.040
- Page: https://portal.brain-map.org/explore/models/mv1-all-layers

#### OpenWorm: overview and recent advances in integrative biological simulation of Caenorhabditis elegans — Gopal P. Sarma, Chee Wai Lee, Tom Portegys, … Stephen D. Larson (2018)
- Type: Review / perspective · Status: Peer-reviewed · Access: In silico · Systems: C. elegans, Brain model
- Idea: The longest-running open attempt to build a whole animal in software.
- What: An overview of OpenWorm, an independent open-science organisation working towards an integrative simulation of C. elegans, from neurons and muscles to body physics. It describes the history and philosophy of the project, its sub-projects (including the Sibernetic body simulator) and its open management practices.
- How: Perspective paper on a modular open-source simulation platform.
- Paper: https://doi.org/10.1098/rstb.2017.0382 (Philosophical Transactions of the Royal Society B: Biological Sciences) doi:10.1098/rstb.2017.0382
- Video: https://www.youtube.com/watch?v=QaCRNX0hdwU
- Page: https://openworm.org/

#### Reconstruction and Simulation of Neocortical Microcircuitry — Henry Markram, Eilif Muller, Srikanth Ramaswamy, … Felix Schürmann (2015)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Rat, Brain model
- Idea: Bottom-up emulation: rebuild a piece of cortex from rules and let it run.
- What: The Blue Brain Project's first-draft digital reconstruction of juvenile rat somatosensory cortex: a 0.29 mm³ volume with about 31,000 neurons, 55 layer-specific morphological and 207 morpho-electrical types, and about 37 million synapses in 8 million connections, placed algorithmically from sparse data. Simulations reproduced a range of in vitro and in vivo experiments without parameter tuning.
- How: Algorithmic reconstruction from morphologies, electrophysiology and bouton statistics; biophysical simulation.
- Note: Built from statistical rules, not from a measured connectome.
- Paper: https://doi.org/10.1016/j.cell.2015.09.029 (Cell) doi:10.1016/j.cell.2015.09.029
- Video: https://www.youtube.com/watch?v=C59kJEfZuJ8

### Emulation roadmaps & ethics

Roadmaps, cost estimates and the moral questions of emulating brains.

#### What Must a Brain Simulation Retain to Preserve Experience? — Giulio Ruffini (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Human, Brain model
- Idea: Before copying a mind, find out which structure the experience lives in.
- What: If you simulate a brain, which parts of its organisation must survive for experience to survive too? Ruffini proposes comparing a brain and its emulator through simplified descriptions whose dynamics still hold together, and shows mathematically what a sufficiently accurate emulator of an agent that tracks the world must contain. He argues that mind uploading would have to start by measuring that organisation in living people.
- How: Theory: coarse-grainings of dynamical systems, with a proof about finite-state emulators.
- Note: A theoretical proposal that takes experience as fundamental; its central claims are hypotheses.
- Paper: https://arxiv.org/abs/2612.43578 (arXiv preprint)
- Page: https://arxiv.org/abs/2612.43578

#### State of Brain Emulation Report 2025 — Niccolò Zanichelli, Maximilian Schons, Isaak Freeman, Philip Shiu, Anton Arkhipov (2025)
- Type: Review / perspective · Status: Preprint · Access: In silico · Systems: C. elegans, Zebrafish, Fruit fly, Mouse
- Idea: Data is the bottleneck: a 2025 progress report on uploading brains.
- What: The first systematic reassessment of brain emulation since Sandberg and Bostrom 2008, organised around recording function, mapping structure and emulation with embodiment across C. elegans, larval zebrafish, Drosophila, mouse and human. Its central claim is that data, not hardware or algorithms, is the bottleneck; no organism's full brain has been recorded at single-neuron resolution, and the authors estimate fewer than 500 people work directly on brain emulation.
- How: One-year expert review with contributors across connectomics, neural recording and modelling.
- Note: CC BY 4.0, also archived on Zenodo; the project site has an 'at a glance' summary.
- Paper: https://arxiv.org/abs/2510.15745 (arXiv preprint)
- Page: https://state-of-brain-emulation-report-2025.pages.dev/

#### Whole Brain Emulation as an Anchor for AI Welfare — Sturb (2025)
- Type: Review / perspective · Access: In silico · Systems: Human, Brain model, Language model
- Idea: If an emulated brain counts morally, what would an LLM need to share with it?
- What: An essay arguing that, under functionalism, a whole brain emulation would very likely have moral standing, so its status comes from computational structure rather than biology. The author uses this as a reference point for AI welfare, and treats interpretability findings that LLM emotion representations have a geometry resembling human affect as a necessary but not sufficient signal.
- How: Philosophical argument drawing on functionalism and interpretability results.
- Note: LessWrong post, not peer-reviewed; the author describes being uncertain about object-level claims.
- Paper: https://www.lesswrong.com/posts/ooCiXHFzoob8FiFDm/whole-brain-emulation-as-an-anchor-for-ai-welfare (LessWrong)
- Page: https://www.lesswrong.com/posts/ooCiXHFzoob8FiFDm/whole-brain-emulation-as-an-anchor-for-ai-welfare

#### A roadmap to scale connectomics to entire mammalian brains — Andrew Payne et al. (E11 Bio) (2024)
- Type: Review / perspective · Systems: Mouse
- Idea: The bottleneck to a mouse connectome is proofreading money; change the microscope to change the math.
- What: E11 Bio's cost argument for a whole mouse connectome. A mouse brain is about 6,500 times larger than a fly's; citing Wellcome Trust estimates, EM-based proofreading alone would cost 7–21 billion over 7–15 years and account for more than 95% of costs. E11 targets at least a 100-fold cost reduction with expansion microscopy and protein barcodes (PRISM), and predicts a full mouse connectome within five years.
- How: Cost model comparing EM pipelines with expansion-microscopy barcoding.
- Note: Company/nonprofit roadmap, not peer-reviewed; projections are E11's own.
- Paper: https://www.e11.bio/blog/roadmap (E11 Bio blog)
- Page: https://www.e11.bio/blog/roadmap

#### I am my connectome — Sebastian Seung (2010)
- Type: Talk / video · Systems: Human
- Idea: You are your wiring: the slogan behind connectomics.
- What: Sebastian Seung's TED talk proposing that personal identity and memory reside in the connectome, the pattern of connections between neurons, and laying out the case for mapping it. Seung later co-led FlyWire, which produced the first complete adult fly connectome.
- How: Public talk.
- Page: https://www.ted.com/talks/sebastian_seung_i_am_my_connectome

#### Whole Brain Emulation: A Roadmap — Anders Sandberg, Nick Bostrom (2008)
- Type: Review / perspective · Access: In silico · Systems: Human, Brain model
- Idea: Scan, translate, simulate: the original plan for uploading a brain.
- What: The Future of Humanity Institute's technical report (#2008-3) that set the terms for whole brain emulation. Growing out of a 2007 workshop, it sketches the technologies that would need to be developed or refined (scanning, translation into models, simulation) and the key uncertainties, including at which level of detail a brain must be emulated.
- How: Workshop-based technical roadmap and scale-separation analysis.
- Note: Technical report, not peer-reviewed. The 2025 State of Brain Emulation Report is its first systematic update. Video: Sandberg's 2010 Google talk on whole brain emulation.
- Paper: https://www.futureofhumanityinstitute.org/s/2008-3.pdf (Future of Humanity Institute, Technical Report #2008-3)
- Video: https://www.youtube.com/watch?v=kRB6Qzx9oXs
- Page: https://www.futureofhumanityinstitute.org/s/2008-3.pdf

### Atlases & cell censuses

Cell-type atlases and reference brains that give representations an address.

#### Feedforward alignment as a common wiring principle in artificial and biological networks — Lihao Guo, Arvind Kumar, Tomoki Fukai (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: C. elegans, Fruit fly, Mouse, Vision model
- Idea: What a neuron listens to predicts whom it speaks to, in brains and in trained networks.
- What: Trained artificial networks and real connectomes turn out to share a wiring habit: neurons with strong inputs have strong outputs, and neurons with similar inputs have similar outputs. Learning builds this pattern in multilayer perceptrons, and networks set up with it in advance avoid the slowdown that normally comes with depth. The same pattern is present in the connectomes of C. elegans, the adult fruit fly and mouse visual cortex.
- How: Measures the match between input similarity and output similarity in trained networks and in three published connectomes.
- Note: A structural parallel. It does not show that brains reach this wiring by the same learning rule.
- Paper: https://www.biorxiv.org/content/10.64898/2026.12.23.776257v1 (bioRxiv preprint) doi:10.64898/2026.12.23.776257
- Page: https://www.biorxiv.org/content/10.64898/2026.12.23.776257v1
- Code: https://github.com/weirdoglh/FeedforwardAlignment

#### NeuronFlow: Volumetric image generation and segmentation for connectomics — F. Rieger, Z. Urbanova, A.-M. Lacatusu, … J. M. Kornfeld (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Songbird, Vision model
- Idea: Learn to paint brain tissue, and you learn to read its wiring.
- What: Tracing neurons in brain images still needs costly human correction. NeuronFlow first learns to generate realistic 3D microscopy volumes without labels, then is fine-tuned to segment neurons. It reports state-of-the-art reconstruction on a zebra finch benchmark without using that dataset's neuron labels, and works on a dataset it had never seen. The team also releases a synthetic benchmark, NISB.
- How: Latent transformer pretrained by flow matching on unlabelled volumes, then fine-tuned on existing segmentations.
- Note: The synthetic volumes are for training and testing tools; they are not data about real brains.
- Paper: https://www.biorxiv.org/content/10.64898/2026.12.30.777319v1 (bioRxiv (preprint)) doi:10.64898/2026.12.30.777319
- Page: https://www.biorxiv.org/content/10.64898/2026.12.30.777319v1

#### A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain — Zizhen Yao, Cindy T. J. van Velthoven, Michael Kunst, … Hongkui Zeng (2023)
- Type: Dataset · Status: Peer-reviewed · Access: In vitro · Systems: Mouse
- Idea: Every cell in the mouse brain gets a type and an address.
- What: A whole-mouse-brain cell-type atlas combining single-cell RNA-seq of about 7 million cells (about 4.0 million after quality control) with MERFISH spatial transcriptomics of about 4.3 million cells. Cells are organised into 34 classes, 338 subclasses, 1,201 supertypes and 5,322 clusters, browsable in the online Allen Brain Cell Atlas.
- How: scRNA-seq plus MERFISH, integrated into a hierarchical taxonomy registered to the Allen CCF.
- Note: Flagship of the December 2023 BICCN whole-mouse-brain package.
- Paper: https://doi.org/10.1038/s41586-023-06812-z (Nature) doi:10.1038/s41586-023-06812-z
- Page: https://portal.brain-map.org/

#### Transcriptomic diversity of cell types across the adult human brain — Kimberly Siletti, Rebecca Hodge, Alejandro Mossi Albiach, … Sten Linnarsson (2023)
- Type: Dataset · Status: Peer-reviewed · Access: In vitro · Systems: Human
- Idea: A first census of cell types across the whole adult human brain.
- What: Single-nucleus RNA sequencing of more than three million nuclei from about 100 dissections across forebrain, midbrain and hindbrain of three postmortem donors. The census identifies 461 clusters and 3,313 subclusters, organised largely by developmental origin, with especially high neuronal diversity in midbrain and hindbrain.
- How: snRNA-seq across about 100 dissections, clustered hierarchically.
- Note: Science licence; the card is typographic.
- Paper: https://doi.org/10.1126/science.add7046 (Science) doi:10.1126/science.add7046
- Video: https://www.youtube.com/watch?v=Q54Lqjqh9GM

#### A multimodal cell census and atlas of the mammalian primary motor cortex — BRAIN Initiative Cell Census Network (BICCN) (2021)
- Type: Dataset · Status: Peer-reviewed · Access: In vitro · Systems: Mouse, Human, Other animals
- Idea: One patch of cortex, measured every way at once, and matched across three species.
- What: The first product of the BRAIN Initiative Cell Census Network: coordinated single-cell transcriptomes, chromatin accessibility, DNA methylomes, spatial transcriptomics, morphology, electrophysiology and input–output mapping of primary motor cortex. Cross-species analysis yields a consensus taxonomy of transcriptomic types conserved from mouse to marmoset and human.
- How: Multimodal single-cell profiling integrated by cross-modal computational analysis.
- Paper: https://doi.org/10.1038/s41586-021-03950-0 (Nature) doi:10.1038/s41586-021-03950-0

#### The Allen Mouse Brain Common Coordinate Framework: A 3D Reference Atlas — Quanxin Wang, Song-Lin Ding, Yang Li, … Lydia Ng (2020)
- Type: Dataset · Status: Peer-reviewed · Access: In vitro · Systems: Mouse
- Idea: The shared coordinate system every mouse dataset is registered to.
- What: CCFv3 is the standard 3D reference space for the mouse brain: an average template at 10 µm voxels built from 1,675 young adult mice, parcellated in 3D into 43 isocortical areas and their layers, 329 subcortical grey-matter structures, 81 fibre tracts and 8 ventricular structures.
- How: Serial two-photon tomography averaging and multimodal 3D parcellation.
- Paper: https://doi.org/10.1016/j.cell.2020.04.007 (Cell) doi:10.1016/j.cell.2020.04.007
- Page: https://atlas.brain-map.org/

#### A multi-modal parcellation of human cerebral cortex — Matthew F. Glasser, Timothy S. Coalson, Emma C. Robinson, … David C. Van Essen (2016)
- Type: Dataset · Status: Peer-reviewed · Access: Non-invasive · Systems: Human
- Idea: The modern map of human cortex: 180 areas per hemisphere.
- What: Using multimodal MRI from the Human Connectome Project, the authors delineate 180 areas per hemisphere in a group average of 210 healthy young adults: 97 new and 83 previously reported. A machine-learning classifier detects 96.6% of the areas in new subjects, including individuals with atypical layouts.
- How: Semi-automated parcellation from architecture, function, connectivity and topography in HCP MRI.
- Paper: https://doi.org/10.1038/nature18933 (Nature) doi:10.1038/nature18933
- Page: https://www.humanconnectome.org/

#### BigBrain: An Ultrahigh-Resolution 3D Human Brain Model — Katrin Amunts, Claude Lepage, Louis Borgeat, … Alan C. Evans (2013)
- Type: Dataset · Status: Peer-reviewed · Access: In vitro · Systems: Human
- Idea: A whole human brain, slice by slice, at 20 microns.
- What: A 3D model of one human brain at nearly cellular resolution of 20 µm, reconstructed from 7,404 histological sections and released freely. BigBrain lets researchers extract microscopic data for modelling and simulation and test hypotheses beyond the classic maps of Brodmann and von Economo.
- How: Histological sectioning, staining, scanning and 3D reconstruction.
- Paper: https://doi.org/10.1126/science.1235381 (Science) doi:10.1126/science.1235381
- Page: https://bigbrainproject.org/

#### Genome-wide atlas of gene expression in the adult mouse brain — Ed S. Lein, Michael J. Hawrylycz, Nancy Ao, … Allan R. Jones (2007)
- Type: Dataset · Status: Peer-reviewed · Access: In vitro · Systems: Mouse
- Idea: The atlas that made big open brain data normal.
- What: The original Allen Mouse Brain Atlas: an anatomically comprehensive digital atlas of the expression of about 20,000 genes in the adult mouse brain, generated by automated high-throughput in situ hybridisation and released publicly online with image-based informatics tools.
- How: Automated in situ hybridisation and image informatics.
- Paper: https://doi.org/10.1038/nature05453 (Nature) doi:10.1038/nature05453
- Page: https://atlas.brain-map.org/

## Neural Codes in Brains

How biological brains represent the world: maps of space, object spaces, population dynamics, language networks and the large-scale recordings that reveal them, across species.

### Space, maps & navigation

Place, grid and head-direction cells and the cognitive maps they form.

#### One rule to wire them all: head direction rings and grid tori — Caswell Barry, William de Cothi, Sarah Shipley (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Mouse
- Idea: The brain's compass and its map may grow from the same waves.
- What: Head direction cells form a ring of activity and grid cells a torus, and hallmarks of both appear before young animals explore. This model shows how one developmental rule could build both. Spontaneous activity in a sheet of neurons forms travelling waves, and Hebbian plasticity learns from them: bands produce a ring attractor, and a hexagonal lattice moving obliquely produces a torus. The model predicts a repeating map of phase across the tissue, which published mouse entorhinal recordings favour.
- How: A simulated developing neural sheet with lateral interactions and Hebbian learning, compared with published recordings.
- Note: A modelling study: the prediction is compared with published recordings, not tested in developing animals.
- Paper: https://doi.org/10.64898/2026.12.18.775151 (bioRxiv preprint) doi:10.64898/2026.12.18.775151
- Page: https://www.biorxiv.org/content/10.64898/2026.12.18.775151v1

#### The operation of the Drosophila central complex during inverted locomotion — Peter Mussells Pires, Stephen C. Thornquist, Jazz L. Weisman, L. F. Abbott, Gaby Maimon (2026)
- Type: Paper · Status: Preprint · Access: Invasive · Systems: Fruit fly
- Idea: Turn the fly upside down and its compass does not flip, so perhaps it was never a compass in that sense.
- What: What happens to a fly's inner compass when it walks upside down? The activity bump in its EPG neurons turned the same way for a left turn whether the fly was upright or inverted, and stimulating the PFL3 steering neurons turned it toward the same body side either way. A true north-referenced compass should have flipped, so the authors discuss three other readings, including a signal for the angle to a landmark as seen from the fly.
- How: Two-photon imaging on yoked balls and optogenetic stimulation in small chambers, comparing upright and inverted walking.
- Note: The imaging comparison uses five flies. The paper rules out one reading but does not choose among the alternatives.
- Paper: https://www.biorxiv.org/content/10.64898/2026.12.20.775616v1 (bioRxiv preprint) doi:10.64898/2026.12.20.775616
- Page: https://www.biorxiv.org/content/10.64898/2026.12.20.775616v1

#### Toroidal topology of population activity in grid cells — Richard J. Gardner, Erik Hermansen, Marius Pachitariu, … Edvard I. Moser (2022)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Rat
- Idea: The grid code lives on a doughnut.
- What: Simultaneous Neuropixels recordings of many hundreds of grid cells, analysed with topological data analysis, show that the joint activity of one grid module lies on a torus, as predicted for a two-dimensional continuous attractor network. Positions on the torus track the animal's position, and the toroidal structure persists across environments and during sleep.
- How: High-density Neuropixels recordings in rat MEC, persistent cohomology and manifold decoding.
- Paper: https://doi.org/10.1038/s41586-021-04268-7 (Nature) doi:10.1038/s41586-021-04268-7

#### The intrinsic attractor manifold and population dynamics of a canonical cognitive circuit across waking and sleep — Rishidev Chaudhuri, Berk Gerçek, Biraj Pandey, Adrien Peyrache, Ila Fiete (2019)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Mouse
- Idea: Find the variable a circuit encodes from the shape of its activity alone.
- What: Using only population activity, with no knowledge of stimulus or behaviour, the authors discover that states of the mammalian head-direction circuit trace a one-dimensional ring. The ring is isometric and invariant across waking and REM sleep, directly demonstrating continuous attractor dynamics, and shows that external rather than internal noise limits memory fidelity.
- How: Unsupervised manifold learning (SPUD) on head-direction cell ensembles across wake and sleep.
- Note: Video: senior author Ila Fiete on cognitive maps of the brain.
- Paper: https://doi.org/10.1038/s41593-019-0460-x (Nature Neuroscience) doi:10.1038/s41593-019-0460-x
- Video: https://www.youtube.com/watch?v=vGAhQwH6-90

#### The hippocampus as a predictive map — Kimberly L Stachenfeld, Matthew M Botvinick, Samuel J Gershman (2017)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Rat, Brain model
- Idea: The map is a prediction: place cells encode where you are likely to go next.
- What: Asking what spatial representation best serves future reward, the authors argue that place cells encode a predictive (successor) representation, which explains their reward sensitivity and policy dependence. Entorhinal grid cells then form a low-dimensional basis of this predictive map, useful for denoising and multiscale planning.
- How: Reinforcement-learning theory (successor representation) compared with place- and grid-cell data.
- Note: A bridge between neural codes and RL agents. Video: first author Kimberly Stachenfeld on structured predictive models.
- Paper: https://doi.org/10.1038/nn.4650 (Nature Neuroscience) doi:10.1038/nn.4650
- Video: https://www.youtube.com/watch?v=UQ7BB7R4JC8

#### Organizing conceptual knowledge in humans with a gridlike code — Alexandra O. Constantinescu, Jill X. O’Reilly, Timothy E. J. Behrens (2016)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human
- Idea: The brain may navigate ideas with the same grid it uses for rooms.
- What: Humans navigating two-dimensional conceptual knowledge showed the same hexagonally symmetric fMRI signal that grid cells produce during spatial navigation, in a similar set of brain regions. The signal was consistent across sessions an hour and more than a week apart.
- How: fMRI hexadirectional analysis during navigation of a continuous 2D concept space.
- Note: Video: senior author Tim Behrens on mapping behavioural structure.
- Paper: https://doi.org/10.1126/science.aaf0941 (Science) doi:10.1126/science.aaf0941
- Video: https://www.youtube.com/watch?v=JGwyHXigSQc

#### Neural dynamics for landmark orientation and angular path integration — Johannes D. Seelig, Vivek Jayaraman (2015)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Fruit fly
- Idea: A literal ring attractor, visible in a fly's brain.
- What: Two-photon imaging of head-fixed flies walking on a ball in virtual reality shows that neurons tiling the ring-shaped ellipsoid body encode the fly's heading relative to its surroundings. The representation tracks visual landmarks when available, relies on self-motion cues in darkness and persists without any cues, with dynamics suggestive of a ring attractor.
- How: Two-photon calcium imaging during closed-loop virtual-reality walking.
- Note: Image: the fly-on-a-ball VR rig from the Jayaraman lab page. The connectome later confirmed the ring circuit.
- Paper: https://doi.org/10.1038/nature14446 (Nature) doi:10.1038/nature14446
- Page: https://www.janelia.org/lab/jayaraman-lab

#### Microstructure of a spatial map in the entorhinal cortex — Torkel Hafting, Marianne Fyhn, Sturla Molden, May-Britt Moser, Edvard I. Moser (2005)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Rat
- Idea: The brain tiles space with a hexagonal coordinate grid.
- What: The discovery of grid cells in dorsocaudal medial entorhinal cortex: each fires whenever the rat is at any vertex of a regular grid of equilateral triangles tiling the environment. Neighbouring cells share orientation and spacing but differ in phase, spacing grows from dorsal to ventral, and the map is anchored to landmarks but persists without them, pointing to path integration.
- How: Tetrode recordings in medial entorhinal cortex of rats foraging in open arenas.
- Note: Recognised by the 2014 Nobel Prize (May-Britt and Edvard Moser). Image: grid-cell spatial autocorrelation, Wikimedia Commons.
- Paper: https://doi.org/10.1038/nature03721 (Nature) doi:10.1038/nature03721

#### Head-direction cells recorded from the postsubiculum in freely moving rats. I. Description and quantitative analysis — JS Taube, RU Muller, JB Ranck (1990)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Rat
- Idea: The brain's compass: neurons tuned to where your head points.
- What: About 26% of postsubicular neurons recorded in freely moving rats fired as a function of the head's direction in the horizontal plane, independent of behaviour, location or trunk position. Each cell's firing-rate tuning was well described by a triangular function, giving the brain's compass alongside its place map.
- How: Single-unit recordings with LED head tracking in a cylindrical arena.
- Note: No openly licensed image found; the card is typographic.
- Paper: https://doi.org/10.1523/JNEUROSCI.10-02-00420.1990 (The Journal of Neuroscience) doi:10.1523/JNEUROSCI.10-02-00420.1990
- Video: https://www.youtube.com/watch?v=1IQGGLMvea8

#### The hippocampus as a spatial map. Preliminary evidence from unit activity in the freely-moving rat — J. O'Keefe, J. Dostrovsky (1971)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Rat
- Idea: A neuron that fires only when you are here.
- What: The founding report of place cells: single hippocampal units in freely moving rats that fired when the animal was in a particular part of its environment. It started the idea that the hippocampus holds a cognitive map, recognised by the 2014 Nobel Prize to John O'Keefe shared with May-Britt and Edvard Moser.
- How: Chronic single-unit recordings in the hippocampus of freely moving rats.
- Note: Brief communication; the abstract is not indexed, so no numbers are quoted. Image: an example place-cell firing map from Wikimedia Commons.
- Paper: https://doi.org/10.1016/0006-8993(71)90358-1 (Brain Research) doi:10.1016/0006-8993(71)90358-1
- Page: https://www.nobelprize.org/prizes/medicine/2014/summary/

### Visual & object representation

From V1 to inferotemporal cortex: face patches, object spaces and their axes.

#### Face neurons resist optogenetic perturbation while processing faces — Behnam Karami, Reza Azadi, Alvin X. Dinh, Caspar M. Schwiedrzik, Arash Afraz (2026)
- Type: Paper · Status: Preprint · Access: Invasive · Systems: Macaque
- Idea: A face, once seen, is a state the network defends.
- What: Researchers used light to push neurons in the face-selective cortex of two macaques while the animals looked at pictures. The neurons were harder to push while the monkey was viewing a face than while it viewed something else, and this was not so in a control region outside the face area. The resistance appeared within milliseconds, which points to local loops that hold the current representation steady.
- How: Simultaneous optogenetic stimulation and recording in inferotemporal cortex during face and nonface viewing.
- Note: Two animals. The authors do not rule out a contribution of feedforward filtering. It matters for writing images into the brain: the same input may do less when the network is already busy.
- Paper: https://www.biorxiv.org/content/10.64898/2026.12.22.776082v1 (bioRxiv preprint) doi:10.64898/2026.12.22.776082
- Page: https://www.biorxiv.org/content/10.64898/2026.12.22.776082v1

#### A map of object space in primate inferotemporal cortex — Pinglei Bao, Liang She, Mason McGill, Doris Y. Tsao (2020)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Macaque, Vision model
- Idea: Inferotemporal cortex is one map of object space, and a deep net supplies its axes.
- What: Combining fMRI, microstimulation, electrophysiology and a deep network trained on object classification, the authors build a low-dimensional object space and find that single IT cells project objects onto specific axes of it. Cells cluster into four networks by the first two components of their preferred axes, a map repeated across three stages of increasing view invariance, with known face and body regions as parts of this coarse map.
- How: AlexNet-derived object space, fMRI mapping, single-unit recordings and microstimulation in macaques.
- Note: Image: Caltech Magazine's illustration for its feature on this work.
- Paper: https://doi.org/10.1038/s41586-020-2350-5 (Nature) doi:10.1038/s41586-020-2350-5
- Page: https://magazine.caltech.edu/post/object-lesson

#### The Code for Facial Identity in the Primate Brain — Le Chang, Doris Y. Tsao (2017)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Macaque
- Idea: Face cells measure along an axis rather than recognise a person.
- What: Formatting faces as points in a high-dimensional linear shape-appearance space, the authors found that each face cell's firing rate is proportional to the projection of a face onto a single axis. With this axis code they decoded faces from population responses and engineered very different-looking faces that drove identical responses in a cell, overturning the idea that face cells encode specific identities.
- How: Single-unit recordings in macaque face patches with parametrised faces and linear decoding.
- Note: Video: Doris Tsao's talk on the neural representation of faces.
- Paper: https://doi.org/10.1016/j.cell.2017.05.011 (Cell) doi:10.1016/j.cell.2017.05.011
- Video: https://www.youtube.com/watch?v=EWe4mLYcdgY

#### A Cortical Region Consisting Entirely of Face-Selective Cells — Doris Y. Tsao, Winrich A. Freiwald, Roger B. H. Tootell, Margaret S. Livingstone (2006)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Macaque
- Idea: fMRI points, electrodes confirm: a cortical patch made almost only of face cells.
- What: Using fMRI to locate the largest face-selective region in two macaques and then recording single units inside it, the authors found that almost all (97%) visually responsive neurons there were strongly face selective. This established face patches as dedicated cortical modules that can be studied cell by cell.
- How: fMRI-guided single-unit recordings in macaque face patches.
- Note: Video: the Kavli Prize film on Tsao's face-patch work (2024 Kavli Prize in Neuroscience).
- Paper: https://doi.org/10.1126/science.1119983 (Science) doi:10.1126/science.1119983
- Video: https://www.youtube.com/watch?v=QfoEat3QyE0

#### The Fusiform Face Area: A Module in Human Extrastriate Cortex Specialized for Face Perception — Nancy Kanwisher, Josh McDermott, Marvin M. Chun (1997)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human
- Idea: A patch of human cortex specialised for faces.
- What: fMRI found a region in the fusiform gyrus, in 12 of 15 subjects, that responded more to faces than to assorted objects. Defined individually per subject, the region passed further tests: it preferred intact over scrambled faces, faces over houses and hands, and three-quarter-view faces in a matching task.
- How: Individual-subject functional localiser fMRI with multiple control contrasts.
- Note: Image: FFA illustration from NIH via Wikimedia Commons (public domain). Kanwisher shared the 2024 Kavli Prize with Tsao and Freiwald.
- Paper: https://doi.org/10.1523/JNEUROSCI.17-11-04302.1997 (The Journal of Neuroscience) doi:10.1523/JNEUROSCI.17-11-04302.1997

#### Receptive fields of single neurones in the cat's striate cortex — D. H. Hubel, T. N. Wiesel (1959)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Other animals
- Idea: Vision starts with neurons that detect oriented edges.
- What: Single neurons in cat primary visual cortex responded best to elongated bars and edges at a particular orientation and position, not to diffuse light. This founding study of cortical receptive fields was recognised by the 1981 Nobel Prize and underlies the convolutional intuition behind modern vision networks.
- How: Single-unit recordings in anaesthetised cats shown light stimuli on a screen.
- Note: Older paper without an indexed abstract; the description draws on its title and widely documented results. Image: schematic of orientation-selective recording, Wikimedia Commons.
- Paper: https://doi.org/10.1113/jphysiol.1959.sp006308 (The Journal of Physiology) doi:10.1113/jphysiol.1959.sp006308

### Population dynamics & manifolds

Neural activity as trajectories on low-dimensional manifolds.

#### Simultaneous, cortex-wide dynamics of up to 1 million neurons reveal unbounded scaling of dimensionality with neuron number — Jason Manley, Sihao Lu, Kevin Barber, … Alipasha Vaziri (2024)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Mouse
- Idea: Record more neurons and you find more dimensions, with no ceiling yet.
- What: Imaging up to 1 million neurons near-simultaneously across mouse cortex, the authors find that the dimensionality of activity keeps growing with the number of neurons recorded. Half of the variance sits in sixteen behaviour-related dimensions, but the ever-increasing remainder consists of fine-grained, cortex-wide ensembles without immediate behavioural or sensory correlates.
- How: Light beads microscopy for cortex-wide cellular-resolution imaging, with dimensionality analysis.
- Note: Video: senior author Alipasha Vaziri on single-cell-resolution cortex-wide volumetric recording.
- Paper: https://doi.org/10.1016/j.neuron.2024.02.011 (Neuron) doi:10.1016/j.neuron.2024.02.011
- Video: https://www.youtube.com/watch?v=TGaPM72WdDE

#### Learnable latent embeddings for joint behavioural and neural analysis — Steffen Schneider, Jin Hwa Lee, Mackenzie Weygandt Mathis (2023)
- Type: Tool / method · Status: Peer-reviewed · Access: In silico · Systems: Mouse, Rat, Macaque, Brain model
- Idea: Contrastive learning finds the shape of a neural code, and checks it is consistent across animals.
- What: CEBRA is a contrastive-learning method that uses behavioural and neural data together, in a hypothesis-driven or discovery-driven way, to produce consistent latent embeddings. Validated on calcium and electrophysiology data across sensory and motor tasks and species, its latents can be used for decoding and for mapping space and complex kinematic features.
- How: Contrastive learning with behavioural or time labels; consistency across sessions as a metric.
- Paper: https://doi.org/10.1038/s41586-023-06031-6 (Nature) doi:10.1038/s41586-023-06031-6
- Page: https://cebra.ai/
- Code: https://github.com/AdaptiveMotorControlLab/CEBRA

#### High-dimensional geometry of population responses in visual cortex — Carsen Stringer, Marius Pachitariu, Nicholas Steinmetz, Matteo Carandini, Kenneth D. Harris (2019)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Mouse
- Idea: Visual cortex is as high-dimensional as it can be while staying smooth.
- What: Recording large neuronal populations in the visual cortex of awake mice viewing natural images, the authors find high-dimensional population responses whose variance spectrum follows a power law: the nth principal component's variance scales as 1/n. They prove that a slower decay would make the code non-smooth, suggesting that smoothness is a fundamental constraint on neural codes.
- How: Two-photon imaging of large populations, cross-validated PCA and theory.
- Note: The 1/n spectrum is now used to compare brains and deep networks. Image: the Stringer lab page.
- Paper: https://doi.org/10.1038/s41586-019-1346-5 (Nature) doi:10.1038/s41586-019-1346-5
- Page: https://www.janelia.org/lab/stringer-lab

#### Spontaneous behaviors drive multidimensional, brainwide activity — Carsen Stringer, Marius Pachitariu, Nicholas Steinmetz, … Kenneth D. Harris (2019)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Mouse
- Idea: Much of 'noise' in cortex is the body talking, in dimensions orthogonal to vision.
- What: Recording more than 10,000 neurons in mouse visual cortex, the authors find that 'spontaneous' activity reliably encodes a high-dimensional latent state, partly related to the mouse's ongoing behaviour and represented across the forebrain, not just in visual cortex. Visual stimuli do not interrupt it but add a stimulus representation in orthogonal dimensions.
- How: Large-scale two-photon imaging in visual cortex combined with behavioural monitoring and recordings across the forebrain.
- Note: Video: HHMI Janelia's clip of large-scale recording in mouse visual cortex.
- Paper: https://doi.org/10.1126/science.aav7893 (Science) doi:10.1126/science.aav7893
- Video: https://www.youtube.com/watch?v=5Ab7W8kbo0g

#### Inferring single-trial neural population dynamics using sequential auto-encoders — Chethan Pandarinath, Daniel J. O’Shea, Jasmine Collins, … David Sussillo (2018)
- Type: Model · Status: Peer-reviewed · Access: Invasive · Systems: Macaque, Human, Brain model
- Idea: A deep network that sees the hidden dynamics behind a single trial of spikes.
- What: LFADS (latent factor analysis via dynamical systems) is a deep sequential autoencoder that infers latent dynamics from single-trial spiking. On macaque and human motor cortex datasets it predicts behaviour, gives precise single-trial firing-rate estimates, infers perturbations correlated with choices, and stitches together sessions recorded months apart.
- How: Sequential VAE with an RNN generator fitted to spike trains.
- Note: A precursor of today's neural-data foundation models. Video: Simons Institute talk with the paper's title.
- Paper: https://doi.org/10.1038/s41592-018-0109-9 (Nature Methods) doi:10.1038/s41592-018-0109-9
- Video: https://www.youtube.com/watch?v=08xa7bE5iTQ

#### Neural Manifolds for the Control of Movement — Juan A. Gallego, Matthew G. Perich, Lee E. Miller, Sara A. Solla (2017)
- Type: Review / perspective · Status: Peer-reviewed · Access: Invasive · Systems: Macaque
- Idea: Look at the manifold, not the neuron.
- What: A perspective arguing that neural dynamics in many cortices lie on low-dimensional manifolds spanned by 'neural modes', patterns of correlated activity, and that motor behaviour is generated by the time-dependent activation of these modes rather than by single-neuron tuning.
- How: Perspective synthesising population recordings in motor cortex.
- Note: The manifold framing that later work (e.g. Safaie et al. 2023, preserved dynamics across animals) builds on. Video: Gallego discussing preserved neural dynamics (2024).
- Paper: https://doi.org/10.1016/j.neuron.2017.05.025 (Neuron) doi:10.1016/j.neuron.2017.05.025
- Video: https://www.youtube.com/watch?v=AwoCJnKoIsc

#### Context-dependent computation by recurrent dynamics in prefrontal cortex — Valerio Mante, David Sussillo, Krishna V. Shenoy, William T. Newsome (2013)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Macaque, Brain model
- Idea: Train an RNN on the monkey's task and it explains the monkey's neurons.
- What: Monkeys selected and integrated noisy motion or colour evidence depending on context. Complex single-neuron responses in prefrontal cortex became understandable as one population-level dynamical process, which a trained recurrent neural network reproduced, revealing a mechanism in which selection and integration happen within the same circuit.
- How: Population recordings in macaque PFC plus reverse-engineering of a trained RNN.
- Note: No openly licensed image; the card is typographic.
- Paper: https://doi.org/10.1038/nature12742 (Nature) doi:10.1038/nature12742
- Video: https://www.youtube.com/watch?v=9W8fzCYDdPA

#### Neural population dynamics during reaching — Mark M. Churchland, John P. Cunningham, Matthew T. Kaufman, … Krishna V. Shenoy (2012)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Macaque
- Idea: Motor cortex is a dynamical system that rotates, not a table of movement parameters.
- What: Instead of representing movement parameters, motor cortex population activity during reaching contains a brief but strong rotational (oscillatory) component, unexpected for a non-periodic behaviour. Oscillation amplitude and phase follow from the preparatory state, suggesting that preparation sets the initial condition of a dynamical system.
- How: Multi-electrode recordings in macaque motor cortex analysed with jPCA.
- Note: No openly licensed image; the card is typographic.
- Paper: https://doi.org/10.1038/nature11129 (Nature) doi:10.1038/nature11129
- Video: https://www.youtube.com/watch?v=aFkwFTI8RnQ

### Language & meaning in the human brain

The language network and semantic maps across cortex.

#### Neural representations of cognition in Broca’s area — Erin M. Kunz, Sasidhar Madugula, Alessandro M. Vargas, Hannah Cui, et al. (2026)
- Type: Paper · Status: Preprint · Access: Invasive · Systems: Human
- Idea: Broca's area may encode what you are doing with words, not the words.
- What: Spiking activity was recorded deep in Broca's area in two BrainGate2 trial participants. When they repeated words aloud, the activity said little about which word it was. When they produced words through operations such as rhyming or solving analogies, it strongly encoded the operation but not the word, and non-linguistic operations such as reversing melodies were represented there too.
- How: Intracortical multiunit recordings during repetition, rhyming, analogy and melody tasks.
- Note: Two participants. The preprint has no open licence, so no image is shown.
- Paper: https://doi.org/10.64898/2026.12.07.772117 (bioRxiv preprint) doi:10.64898/2026.12.07.772117
- Page: https://www.biorxiv.org/content/10.64898/2026.12.07.772117v1

#### A causal spatiotemporal atlas of speech production — Jianxun Ren, Yafei Zhu, Weigang Cui, Feng Wang, et al. (2026)
- Type: Paper · Status: Preprint · Access: Invasive · Systems: Human
- Idea: Speaking is a relay across five neighbouring networks, and each one fails in its own way.
- What: This atlas combines precision fMRI (12 people), electrocorticography (118 people, 3,802 electrodes) and direct electrical stimulation (13 people, 1,205 trials) in the same individual network maps. Speech runs as a cascade: from the language network to the action-mode network, which sequences speech movements, and then to networks for breathing, the larynx and the face. Disrupting them produced different failures: anomia, apraxia of speech, dyspnea and dysarthria.
- How: Precision fMRI, ECoG timing and direct stimulation aligned within individualised functional networks (C-STiM).
- Note: Useful for choosing sites for speech BCIs. The licence (CC BY-NC-ND) is not on the gallery's list for figures, so no image is shown.
- Paper: https://www.biorxiv.org/content/10.64898/2026.12.20.774397v1 (bioRxiv preprint) doi:10.64898/2026.12.20.774397
- Page: https://www.biorxiv.org/content/10.64898/2026.12.20.774397v1

#### Semantic encoding during language comprehension at single-cell resolution — Mohsen Jamali, Benjamin Grannan, Jing Cai, … Ziv M. Williams (2024)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Human
- Idea: Word meaning, read out neuron by neuron in the human brain.
- What: Recording single neurons in the left language-dominant prefrontal cortex while participants listened to sentences and stories, the authors find cells that respond selectively to specific word meanings and distinguish words from nonwords. Their responses depend on sentence context rather than phonetic form, and the ensembles predicted the broad semantic categories of words in real time.
- How: Single-unit recordings in human prefrontal cortex during natural speech comprehension.
- Note: Invasive, recorded during neurosurgery.
- Paper: https://doi.org/10.1038/s41586-024-07643-2 (Nature) doi:10.1038/s41586-024-07643-2

#### The language network as a natural kind within the broader landscape of the human brain — Evelina Fedorenko, Anna A. Ivanova, Tamar I. Regev (2024)
- Type: Review / perspective · Status: Peer-reviewed · Access: Non-invasive · Systems: Human
- Idea: Language is its own system in the brain, separate from thought.
- What: A review arguing that the core language network (left frontal and temporal areas) is strongly interconnected, independent of input and output modality, causally important for language and language-selective. It plausibly stores linguistic knowledge and combines words and constructions, while working with, but staying distinct from, perceptual-motor mechanisms and from systems for knowledge and reasoning.
- How: Review of fMRI, intracranial, lesion and individual-differences evidence.
- Note: Central to comparisons between LLMs and the brain's language network.
- Paper: https://doi.org/10.1038/s41583-024-00802-4 (Nature Reviews Neuroscience) doi:10.1038/s41583-024-00802-4
- Video: https://www.youtube.com/watch?v=YollRkMm5kA
- Page: https://evlab.mit.edu/

#### Visual and linguistic semantic representations are aligned at the border of human visual cortex — Sara F. Popham, Alexander G. Huth, Natalia Y. Bilenko, … Jack L. Gallant (2021)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human
- Idea: Seeing a dog and hearing 'dog' land side by side, across one cortical border.
- What: Comparing semantic maps from silent movies and from narrative stories in the same participants, the authors find that movies drive semantically selective areas inside visual cortex while stories drive areas just anterior to it. Along the border the two maps line up category by category, so visual and linguistic semantics join into one contiguous map.
- How: Voxel-wise semantic encoding models fitted separately to movie and story fMRI.
- Note: Image: the Gallant lab's brain-viewer card; the lab hosts interactive viewers for its semantic maps.
- Paper: https://doi.org/10.1038/s41593-021-00921-6 (Nature Neuroscience) doi:10.1038/s41593-021-00921-6
- Page: https://gallantlab.org/brain-viewers/

#### Natural speech reveals the semantic maps that tile human cerebral cortex — Alexander G. Huth, Wendy A. de Heer, Thomas L. Griffiths, Frédéric E. Theunissen, Jack L. Gallant (2016)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human
- Idea: Meaning is spread across cortex as a map you can browse word by word.
- What: Voxel-wise models of fMRI recorded while people listened to hours of narrative stories map semantic selectivity across the whole cortex. The semantic system forms intricate patterns that seem consistent across individuals; a generative model turns them into a semantic atlas showing which domains of related concepts each area represents, browsable in the Gallant lab's interactive viewer.
- How: Voxel-wise encoding models on word-embedding features of natural stories, plus a generative atlas model.
- Note: Interactive viewer: gallantlab.org brain viewers. Video: Alexander Huth's talk on mapping and decoding language representations.
- Paper: https://doi.org/10.1038/nature17637 (Nature) doi:10.1038/nature17637
- Video: https://www.youtube.com/watch?v=Ub_oqm_RkKc
- Page: https://gallantlab.org/brain-viewers/
- Demo: https://gallantlab.org/brain-viewers/

#### New Method for fMRI Investigations of Language: Defining ROIs Functionally in Individual Subjects — Evelina Fedorenko, Po-Jang Hsieh, Alfonso Nieto-Castañón, Susan Whitfield-Gabrieli, Nancy Kanwisher (2010)
- Type: Tool / method · Status: Peer-reviewed · Access: Non-invasive · Systems: Human
- Idea: Find the language network in each person before asking what it does.
- What: Introduces the language localiser: a short fMRI contrast (sentences versus nonword strings, visual or auditory) that identifies language-sensitive regions in each individual, replicable within subjects and corresponding across them. Pooling data by functional region rather than by stereotaxic location revealed clearer functional specificity for language.
- How: Individual-subject functional localiser fMRI with sentences vs nonwords.
- Note: Video: Ev Fedorenko's LTI colloquium on the language system.
- Paper: https://doi.org/10.1152/jn.00032.2010 (Journal of Neurophysiology) doi:10.1152/jn.00032.2010
- Video: https://www.youtube.com/watch?v=AhraRsJHgaY
- Page: https://evlab.mit.edu/

### Memory, replay & concepts

Concept cells, replay and the codes of episodic memory.

#### Inhibitory mechanism for generating hippocampal memory signals in food-caching birds — Albert J. Wakhloo, Roman Huszár, Selmaan Chettih, … Dmitriy Aronov (2026)
- Type: Paper · Status: Preprint · Access: Invasive · Systems: Songbird
- Idea: A burst of inhibition flips the hippocampus from mapping places to tagging a memory.
- What: Chickadees hide food in many places and give each cache its own hippocampal activity pattern, a neural barcode. Recordings of 3,773 excitatory and 1,346 inhibitory cells show that two inhibitory cell types, much alike during ordinary navigation, diverge sharply at the moment of caching. In the authors' model, one of them (SST-like) both steadies the network and scrambles it, switching it from place coding to barcodes; measured synaptic strengths fit the model's predictions.
- How: Hippocampal recordings in caching chickadees, a three-population recurrent network model, and synaptic strengths inferred from spike timing.
- Note: The cell types are inferred from their electrical properties, not from genetic markers.
- Paper: https://www.biorxiv.org/content/10.64898/2026.12.20.775507v1 (bioRxiv preprint) doi:10.64898/2026.12.20.775507
- Page: https://www.biorxiv.org/content/10.64898/2026.12.20.775507v1

#### Emergent oscillations as a phase code for sequential memory in recurrent networks — Songhan Zhang, ShiNung Ching (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Brain model
- Idea: Give a network a list to remember and it invents its own rhythm.
- What: Recurrent networks were trained to hold a sequence of ten symbols, each shown for a random duration, and recall it later. No oscillation was built in, yet the trained networks overwhelmingly settled on oscillatory dynamics that store the sequence in the phases of rotating modes. Networks trained only on 10-symbol sequences also handled sequences of 5 to 15 symbols above chance, and transmission delays like those in biological circuits made training more successful.
- How: RNNs with 256 units and heterogeneous delays, trained on sequential working memory and analysed through their eigenmodes.
- Note: A theoretical model; no neural recordings are compared.
- Paper: https://arxiv.org/abs/2612.40120 (arXiv preprint)
- Page: https://arxiv.org/abs/2612.40120

#### Human memory phenomena emerge in task-trained models — Lucas Gruaz, Aude Maier, Johanni Brea (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Brain model
- Idea: Some quirks of human memory may be good habits for a structured world.
- What: Networks with a working memory and an episodic memory were trained on simple memory tasks and then given classic human memory experiments. Nine well-known human effects, including false memories, primacy and recency, could all appear in a single model. Most persisted even when accuracy was close to perfect, which suggests some of them are adaptations to a structured world and not failures of memory.
- How: Recurrent working memory plus associative episodic memory, trained on sequences with adjustable structure and tested on standard paradigms.
- Note: The match with people is qualitative: the effects appear, but are not fitted to human data.
- Paper: https://www.biorxiv.org/content/10.64898/2026.12.23.776370v1 (bioRxiv preprint) doi:10.64898/2026.12.23.776370
- Page: https://www.biorxiv.org/content/10.64898/2026.12.23.776370v1
- Code: https://github.com/gruaz-lucas/modeling_human_memory

#### Optogenetic stimulation of a hippocampal engram activates fear memory recall — Xu Liu, Steve Ramirez, Petti T. Pang, … Susumu Tonegawa (2012)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Mouse
- Idea: Switch on the cells of a memory with light, and the memory comes back.
- What: Dentate gyrus neurons active during fear conditioning were tagged with channelrhodopsin-2; later, light reactivation of just these cells in a different context made mice freeze. Controls (no fear conditioning, YFP labelling, or cells tagged in a neutral context) did not freeze, showing that reactivating an engram is sufficient for recall.
- How: Activity-dependent ChR2 tagging and optogenetic reactivation in mouse hippocampus.
- Note: Image: MIT News release about this work.
- Paper: https://doi.org/10.1038/nature11028 (Nature) doi:10.1038/nature11028
- Page: https://news.mit.edu/2012/conjuring-memories-artificially-0322

#### Hippocampal “Time Cells” Bridge the Gap in Memory for Discontiguous Events — Christopher J. MacDonald, Kyle Q. Lepage, Uri T. Eden, Howard Eichenbaum (2011)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Rat
- Idea: The hippocampus maps time the way it maps space.
- What: Hippocampal 'time cells' fire at successive moments of an empty delay between key events, while also encoding location and behaviour. Like place cells that remap when a spatial cue changes, most time cells 'retime' when the delay changes, so the hippocampus segments memories in time much as it maps space.
- How: Ensemble recordings in rats during a delayed object-odour task.
- Note: Video: senior author Howard Eichenbaum on the hippocampus in space and time.
- Paper: https://doi.org/10.1016/j.neuron.2011.07.012 (Neuron) doi:10.1016/j.neuron.2011.07.012
- Video: https://www.youtube.com/watch?v=S9QvhAwk7Zc

#### Invariant visual representation by single neurons in the human brain — R. Quian Quiroga, L. Reddy, G. Kreiman, C. Koch, I. Fried (2005)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Human
- Idea: The 'Jennifer Aniston neuron': one cell for one concept, whatever form it takes.
- What: Recording from the medial temporal lobe of epilepsy patients, the authors found neurons selectively activated by strikingly different pictures of a given individual, landmark or object, in some cases even by the written name. This suggests an invariant, sparse and explicit code that may help turn percepts into long-term, abstract memories.
- How: Depth-electrode single-unit recordings in neurosurgical patients viewing images.
- Note: Invasive, clinical recordings. Video: Quiroga's FENS lecture on concept cells and memory.
- Paper: https://doi.org/10.1038/nature03687 (Nature) doi:10.1038/nature03687
- Video: https://www.youtube.com/watch?v=TRfV8yhTudY

#### Reactivation of Hippocampal Ensemble Memories During Sleep — Matthew A. Wilson, Bruce L. McNaughton (1994)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Rat
- Idea: The brain replays the day's routes while it sleeps.
- What: Recording large ensembles of hippocampal place cells in three rats, the authors found that cells that fired together during spatial behaviour tended to fire together again in subsequent slow-wave sleep, more than in sleep before the task. Waking experience is thus re-expressed during sleep, as consolidation theories predicted.
- How: Multi-tetrode ensemble recordings across behaviour and sleep.
- Note: Video: Matt Wilson's MIT lecture on hippocampus, memory and sleep.
- Paper: https://doi.org/10.1126/science.8036517 (Science) doi:10.1126/science.8036517
- Video: https://www.youtube.com/watch?v=vmE4N0m67AA

### Recording at scale

Neuropixels, mesoscale imaging and brain-wide maps that record thousands of neurons at once.

#### An electrophysiological atlas of the mouse brain — Alon Saguy, Han Yu, Pranav Rai, Kateryna Bougrova, … International Brain Laboratory (2026)
- Type: Dataset · Status: Preprint · Access: Invasive · Systems: Mouse
- Idea: Gene expression, cell types and connectivity each have a brain-wide reference atlas; electrical activity should have one too.
- What: The Electrophysiological Reference Atlas (ElectRA) is a brain-wide atlas of electrical signatures in the mouse brain, built from 956 Neuropixels recordings across 12 laboratories of the International Brain Laboratory. It maps local field potential and action potential features throughout the brain, together with the distribution of single-neuron phenotypes at each location. The atlas recovers anatomical boundaries, predicts features in held-out recordings, and can identify where a probe sits from its electrophysiology alone.
- How: Local field potential, action potential and waveform features extracted from standardised Neuropixels recordings in 12 laboratories and mapped to common brain coordinates; models predict the features of held-out recordings and the location of a probe.
- Note: Preprint (CC BY 4.0), posted 15 Dec 2026. The abstract announces public release of the dataset, trained models, pipelines and interactive tools. Builds on the IBL brain-wide map (ibl-2025-brain-wide-map).
- Paper: https://doi.org/10.64898/2026.12.12.773144 (bioRxiv) doi:10.64898/2026.12.12.773144
- Page: https://www.biorxiv.org/content/10.64898/2026.12.12.773144v1

#### An information budget for neural decoding — Michael X Cohen (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Human
- Idea: Before asking how well a decoder works, compute how much information the recording could contain at all.
- What: Decoding accuracy serves as evidence for neural representations, as the goal of brain-computer interfaces and as the premise of neural-data regulation, yet it mixes how much information a recording holds with how well a decoder extracts it. This paper proposes a decoding information budget that follows an explicit neural code from spikes to electrodes and computes what an ideal observer could know at each stage. It separates the losses due to measurement physics, instrument noise, unrelated brain and body activity, decoders and training data, and differences between people, and converts information into the recording time needed for a given accuracy.
- How: Simulations combine biophysical transfer kernels with a realistic head model for EEG and near-field models for ECoG and intracortical recordings; released as a Python package in which every assumption is an explicit parameter.
- Note: Single-author preprint (CC BY 4.0), posted 15 Dec 2026; a simulation framework, not new recordings. Useful as a ceiling when reading the decoding and BCI entries, and for debates about what neural data can reveal.
- Paper: https://arxiv.org/abs/2612.25541 (arXiv preprint)
- Code: https://github.com/mikexcohen/ephysbudget

#### JETPAK: Saddling Mice For Untethered Large-Scale Neural Recording — Sasini Wickramatunga, Steven Sawtelle, Sam Jager, … Sue Ann Koay (2026)
- Type: Paper · Status: Preprint · Access: Invasive · Systems: Mouse
- Idea: Give the mouse a backpack, and its brain can be recorded while it climbs the stairs.
- What: A saddlebag backpack lets a mouse carry recording gear on its body instead of its head. It straps on in under two minutes and stays put through climbing, jumping and falls. A 7.2 g version records the full bandwidth of a Neuropixels 2.0 probe, and picked up putative place cells with fields inside tunnels, on stairs and on an upper level.
- How: Torso-mounted datalogger with side-mounted batteries and an elastic strap, tested during exploration and paired foraging.
- Note: The authors say the open-source designs will be released. The mice adapted through stepwise habituation.
- Paper: https://www.biorxiv.org/content/10.64898/2026.12.28.777179v1 (bioRxiv (preprint)) doi:10.64898/2026.12.28.777179
- Page: https://www.biorxiv.org/content/10.64898/2026.12.28.777179v1

#### A brain-wide map of neural activity during complex behaviour — International Brain Laboratory, Leenoy Meshulam, Dora Angelaki, … et al. (2025)
- Type: Dataset · Status: Peer-reviewed · Access: Invasive · Systems: Mouse
- Idea: One task, twelve labs, 279 brain areas: a standard map of a decision.
- What: Twelve laboratories recorded 621,733 neurons with 699 Neuropixels probes across 139 mice performing the same decision task, covering 279 brain areas. Visual stimulus representations appeared transiently in visual areas and spread as ramping activity through midbrain and hindbrain regions that also encoded choices, and activity correlated with impending movement almost everywhere.
- How: Standardised task, probes and pipelines across labs; registration to the Allen CCF.
- Paper: https://doi.org/10.1038/s41586-025-09235-0 (Nature) doi:10.1038/s41586-025-09235-0
- Video: https://www.youtube.com/watch?v=NskZZ2dKeP8
- Page: https://www.internationalbrainlab.com/

#### Large-scale neural recordings with single neuron resolution using Neuropixels probes in human cortex — Angelique C. Paulk, Yoav Kfir, Arjun R. Khanna, … Sydney S. Cash (2022)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Human
- Idea: Hundreds of single human neurons at once, in the operating room.
- What: A Neuropixels variant and techniques for recording over 200 well-isolated cortical single units simultaneously in human participants during neurosurgery. The authors characterise eight separable single-unit waveform classes and their modulation by events such as inter-ictal discharges and burst suppression.
- How: Intraoperative acute Neuropixels recordings with motion handling.
- Note: Invasive, intraoperative. No openly licensed image; the card is typographic.
- Paper: https://doi.org/10.1038/s41593-021-00997-0 (Nature Neuroscience) doi:10.1038/s41593-021-00997-0
- Video: https://www.youtube.com/watch?v=Ws6cc2GH7Ho

#### Neuropixels 2.0: A miniaturized high-density probe for stable, long-term brain recordings — Nicholas A. Steinmetz, Cagatay Aydin, Anna Lebedeva, … Timothy D. Harris (2021)
- Type: Device / product · Status: Peer-reviewed · Access: Invasive · Systems: Mouse, Rat
- Idea: Follow the same neurons for months in a freely moving mouse.
- What: Neuropixels 2.0 has more than 5,000 sites and is miniaturised for chronic implants in small mammals during unrestrained behaviour. Recordings were reliable in mice and rats across six laboratories, and new algorithms correct for brain movement so the same neurons can be tracked for more than 2 months.
- How: Miniaturised multi-shank probe plus post hoc motion-correction algorithms.
- Note: Video: Nick Steinmetz's lecture on Neuropixels 2.0 and Ultra (UCL Neuropixels course).
- Paper: https://doi.org/10.1126/science.abf4588 (Science) doi:10.1126/science.abf4588
- Video: https://www.youtube.com/watch?v=Cd2VnbxhNaM

#### Survey of spiking in the mouse visual system reveals functional hierarchy — Joshua H. Siegle, Xiaoxuan Jia, Séverine Durand, … Christof Koch (2021)
- Type: Dataset · Status: Peer-reviewed · Access: Invasive · Systems: Mouse
- Idea: An open, standardised spike survey that shows the visual hierarchy in function.
- What: An open Allen Brain Observatory dataset surveying spiking from tens of thousands of units in six cortical and two thalamic visual regions of mice shown a battery of stimuli. Functional connectivity during visual stimulation mirrors the anatomical hierarchy, and latency, receptive-field size, phase-locking and response timescale all correlate with it.
- How: Six simultaneous Neuropixels probes per mouse, standardised stimuli, cross-correlation analysis.
- Paper: https://doi.org/10.1038/s41586-020-03171-x (Nature) doi:10.1038/s41586-020-03171-x
- Page: https://observatory.brain-map.org/visualcoding

#### A large-scale standardized physiological survey reveals functional organization of the mouse visual cortex — Saskia E. J. de Vries, Jerome A. Lecoq, Michael A. Buice, … Christof Koch (2020)
- Type: Dataset · Status: Peer-reviewed · Access: Invasive · Systems: Mouse
- Idea: Most neurons in mouse visual cortex do not respond reliably to classic stimuli.
- What: The Allen Brain Observatory Visual Coding dataset: two-photon recordings of nearly 60,000 neurons from six visual areas, four layers and 12 transgenic lines in 243 adult mice viewing a systematic stimulus set. The largest functional class responds reliably to none of the stimuli and grows in higher areas, and putative dorsal areas specialise in motion.
- How: Standardised two-photon pipeline and functional classification by response reliability.
- Paper: https://doi.org/10.1038/s41593-019-0550-9 (Nature Neuroscience) doi:10.1038/s41593-019-0550-9
- Page: https://observatory.brain-map.org/visualcoding

#### Distributed coding of choice, action and engagement across the mouse brain — Nicholas A. Steinmetz, Peter Zatka-Haas, Matteo Carandini, Kenneth D. Harris (2019)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Mouse
- Idea: Action is everywhere in the brain; choice lives in a few places.
- What: Neuropixels recordings of about 30,000 neurons in 42 brain regions of mice doing a visual discrimination task. Action initiation evoked non-specific responses almost everywhere, whereas stimulus and choice coding was confined to restricted regions; choice signals were rare and emerged with similar timing across regions, and pre-stimulus activity predicted engagement.
- How: Multi-probe Neuropixels recordings during a two-alternative visual task.
- Note: Video: Steinmetz introducing this dataset for Neuromatch Academy.
- Paper: https://doi.org/10.1038/s41586-019-1787-x (Nature) doi:10.1038/s41586-019-1787-x
- Video: https://www.youtube.com/watch?v=WXn4-FpVaOo

#### Fully integrated silicon probes for high-density recording of neural activity — James J. Jun, Nicholas A. Steinmetz, Joshua H. Siegle, … Timothy D. Harris (2017)
- Type: Device / product · Status: Peer-reviewed · Access: Invasive · Systems: Mouse, Rat
- Idea: Thousand-site probes that made brain-wide single-neuron recording routine.
- What: Neuropixels 1.0: a CMOS silicon probe whose single 10-mm shank carries 960 low-impedance recording sites, any 384 of which can be recorded at once, with amplification and digitisation on the probe base. It combined sub-millisecond resolution with large-volume coverage in a probe usable in unrestrained animals.
- How: CMOS silicon probe design, fabrication and in vivo validation in rodents.
- Note: Built by Janelia, Allen Institute, UCL and imec. Image: Janelia's Neuropixels page.
- Paper: https://doi.org/10.1038/nature24636 (Nature) doi:10.1038/nature24636
- Page: https://www.janelia.org/open-science/neuropixels

## Brain–Model Alignment

Encoding models that predict brain activity from the internal states of deep networks: vision models and the ventral stream, language models and the language network, and the datasets and benchmarks that score them.

### Vision models & visual cortex

Task-optimised networks as models of the primate ventral stream.

#### Image2MUA: Generative Modeling of Trial-Level Macaque MUA with Area Structured Visual Expert Routing — Yifei Jiang, Mingliang Xu, Shaocheng Ma, … Fei He (2026)
- Type: Paper · Status: Preprint · Access: Invasive · Systems: Macaque, Vision model
- Idea: Model the variability of a cortical response, not just its mean.
- What: Image2MUA generates, rather than averages, the response of macaque visual cortex to an image: a rectified flow model that samples joint multi-unit activity in V1, V4 and IT, trained on one response per image. In two macaques the samples captured trial-to-trial distributions and shared fluctuations between channels, and their averages beat the deterministic encoding baselines tested. Distinct visual feature preferences for V1, V4 and IT emerged and persisted after area labels were removed.
- How: Conditional rectified flow with population self-attention and per-channel routing over several visual encoders.
- Paper: https://arxiv.org/abs/2612.30364 (arXiv preprint)
- Page: https://arxiv.org/abs/2612.30364

#### Retinotopic scaffolding of high-level vision — Nicholas M. Blauch, Marlene Behrmann, David C. Plaut (2026)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Human, Vision model
- Idea: Brain areas for faces may be placed by how large faces usually look, not by a built-in face module.
- What: Why do face and scene areas sit in nearly the same place in everyone's brain? In this model, high-level visual areas start unorganised but pay a wiring cost to reach an early map of the visual field, and faces are usually seen smaller than scenes. After training, face and scene regions landed at opposite ends of the map each time; without the wiring constraint, regions still formed but in different places.
- How: An Interactive Topographic Network trained from several random starts with local and retinotopic wiring costs.
- Note: The authors call it an existence proof: it shows this could happen, not that it does in infants.
- Paper: https://doi.org/10.1371/journal.pcbi.1014986 (PLOS Computational Biology) doi:10.1371/journal.pcbi.1014986
- Page: https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1014986

#### Characterizing response profiles in body-, hand-, and tool-selective visual cortex with brain encoding models — Davide Cortinovis, Martin N. Hebart, Stefania Bracci (2026)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Vision model
- Idea: Screen millions of pictures on a model of the cortex, and areas with the same name turn out to differ.
- What: Several patches of visual cortex prefer hands, bodies or tools, but do patches with the same label do the same job? Encoding models built from three people's fMRI data predicted responses to about 2.7 million photographs. The models confirmed each area's favourite category and exposed differences: the left hand area leaned towards objects that act like hands, the right one towards whole bodies.
- How: Densely sampled fMRI over six sessions per person, neural-network encoding models, predictions on ImageNet and ecoset.
- Note: Three participants. The photos in the paper's other figures are AI-made stand-ins for copyrighted originals, so a data figure is shown.
- Paper: https://doi.org/10.1371/journal.pcbi.1015045 (PLOS Computational Biology) doi:10.1371/journal.pcbi.1015045
- Page: https://doi.org/10.1371/journal.pcbi.1015045

#### Human-like object concept representations emerge naturally in multimodal large language models — Changde Du, Kaicheng Fu, Bin Wen, Yi Sun et al. (13 authors) (2025)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Language model, Multimodal model
- Idea: Ask a model the same odd-one-out questions as people, and a human-like concept space falls out.
- What: From 4.7 million triplet odd-one-out judgements collected from an LLM and a multimodal LLM, the authors derive stable 66-dimensional embeddings of 1,854 natural objects. The dimensions are interpretable and cluster semantically like human mental representations, and the model embeddings align strongly with activity in category-selective brain regions such as EBA, PPA, RSC and FFA.
- How: Triplet odd-one-out judgements from an LLM and an MLLM, low-dimensional embeddings, comparison with human behaviour and fMRI ROIs.
- Note: The RSA paper mentioned in the Digital Neural Transfer meeting. Institute of Automation, Chinese Academy of Sciences.
- Paper: https://doi.org/10.1038/s42256-025-01049-z (Nature Machine Intelligence) doi:10.1038/s42256-025-01049-z
- Page: https://doi.org/10.1038/s42256-025-01049-z

#### High-level visual representations in the human brain are aligned with large language models — Adrien Doerig, Tim C. Kietzmann, Emily Allen, Yihan Wu, Thomas Naselaris, Kendrick Kay et al. (2025)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Language model, Vision model
- Idea: What visual cortex extracts from a scene looks like what a language model makes of its caption.
- What: LLM embeddings of scene captions characterise brain activity evoked by viewing natural scenes, well enough that accurate captions can be reconstructed from brain activity. Controlled comparisons trace the match to the LLM's ability to integrate the whole caption beyond single words, and networks trained to map images into LLM space became better aligned with the brain than many state-of-the-art vision models despite orders of magnitude less training data.
- How: Encoding and decoding with LLM caption embeddings on the Natural Scenes Dataset; training image-to-LLM-embedding networks.
- Note: A bridge between vision and language alignment; earlier preprint titled 'Visual representations in the human brain are aligned with large language models'.
- Paper: https://doi.org/10.1038/s42256-025-01072-0 (Nature Machine Intelligence) doi:10.1038/s42256-025-01072-0
- Page: https://doi.org/10.1038/s42256-025-01072-0

#### A large-scale examination of inductive biases shaping high-level visual representation in brains and machines — Colin Conwell, Jacob S. Prince, Kendrick N. Kay, George A. Alvarez, Talia Konkle (2024)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Vision model
- Idea: Architecture barely matters for brain scores; what the model sees matters most.
- What: Controlled comparisons among 224 diverse vision models, over 1.8 billion regressions and 50.3 thousand RSAs against human fMRI, show that very different architectures (CNNs versus Transformers) and objectives (contrastive versus vision-language) reach nearly the same brain predictivity when other factors are held constant. The training diet has the largest, most consistent effect, and many models with clearly different representations score similarly, suggesting the standard linking methods may be too flexible.
- How: Encoding models and RSA of 224 models against the Natural Scenes Dataset, with controlled model sets.
- Note: Also a caution for convergence claims: near-equal brain scores from different representations.
- Paper: https://doi.org/10.1038/s41467-024-53147-y (Nature Communications 15, 9383) doi:10.1038/s41467-024-53147-y
- Page: https://doi.org/10.1038/s41467-024-53147-y

#### A self-supervised domain-general learning framework for human ventral stream representation — Talia Konkle, George A. Alvarez (2022)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Vision model
- Idea: The ventral stream can be modelled without ever teaching categories.
- What: A fully self-supervised model learns to embed different views of the same image close together and apart from other recent views, with no category labels. Category information emerges in the local similarity structure, and the model's hierarchical features capture human ventral-stream responses on par with category-supervised models.
- How: Instance-prototype contrastive learning; encoding and RSA comparison with ventral-stream fMRI.
- Paper: https://doi.org/10.1038/s41467-022-28091-4 (Nature Communications) doi:10.1038/s41467-022-28091-4
- Page: https://doi.org/10.1038/s41467-022-28091-4

#### Brain-like functional specialization emerges spontaneously in deep neural networks — Katharina Dobs, Julio Martinez, Alexander J. E. Kell, Nancy Kanwisher (2022)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model
- Idea: A face area can emerge in a network just because the task demands it.
- What: Networks trained on object recognition did poorly on face recognition and vice versa, but networks optimised for both tasks spontaneously split into separate systems for faces and objects. Similar segregation appeared to varying degrees for other visual categories, suggesting that optimisation alone, without task-specific built-in biases, tends to produce functional specialisation like the brain's.
- How: Dual-task CNN training and lesion analyses of face- and object-selective units.
- Note: Kanwisher lab (MIT); a computational answer to why cortex has specialised regions.
- Paper: https://doi.org/10.1126/sciadv.abl8913 (Science Advances) doi:10.1126/sciadv.abl8913
- Page: https://doi.org/10.1126/sciadv.abl8913

#### Performance-optimized hierarchical models predict neural responses in higher visual cortex — Daniel L. K. Yamins, Ha Hong, Charles F. Cadieu, Ethan A. Solomon, Darren Seibert, James J. DiCarlo (2014)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Macaque, Vision model
- Idea: Train a network to see well, and it ends up predicting the monkey's visual neurons.
- What: Within a class of biologically plausible hierarchical networks, a model's object-categorisation performance correlated strongly with how well it predicted individual IT neurons. A high-performing network that was never fitted to neural data had a top layer highly predictive of macaque IT spiking responses to complex naturalistic images, at single-site and population level, and intermediate layers that predicted V4.
- How: High-throughput search over hierarchical CNN-like models; linear mapping from model layers to multi-electrode recordings in macaque V4 and IT.
- Note: The founding paper of goal-driven modelling; DiCarlo lab (MIT). PNAS figures are not openly licensed, so a CBMM talk is shown instead.
- Paper: https://doi.org/10.1073/pnas.1403112111 (PNAS 111(23), 8619-8624) doi:10.1073/pnas.1403112111
- Video: https://www.youtube.com/watch?v=Cb4RPICb_AM
- Page: https://doi.org/10.1073/pnas.1403112111

#### Deep Supervised, but Not Unsupervised, Models May Explain IT Cortical Representation — Seyed-Mahdi Khaligh-Razavi, Nikolaus Kriegeskorte (2014)
- Type: Paper · Status: Peer-reviewed · Systems: Human, Macaque, Vision model
- Idea: Supervised deep nets were the first models whose geometry looked like inferotemporal cortex.
- What: Compared 37 model representations, from HMAX and SIFT to a deep convolutional network, with the representational geometry of human IT (fMRI) and monkey IT (cell recordings) for the same images. Better-performing models were more IT-like; the deep supervised network, trained on over a million labelled images, explained IT best but not fully, and unsupervised models did not capture IT's categorical clustering.
- How: Representational similarity analysis comparing model RDMs with human and monkey IT RDMs.
- Paper: https://doi.org/10.1371/journal.pcbi.1003915 (PLOS Computational Biology) doi:10.1371/journal.pcbi.1003915
- Page: https://doi.org/10.1371/journal.pcbi.1003915

### Language models & the language network

Next-word prediction, LLM embeddings and human language cortex.

#### Generative causal testing bridges data-driven models and scientific theories in language neuroscience — Richard J. Antonello, Chandan Singh, Shailee Jain, Aliyah Hsu, … Alexander G. Huth (2026)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Language model
- Idea: Let an LLM turn a brain encoding model into a hypothesis in plain language, then generate the stimuli that test it.
- What: Generative causal testing (GCT) turns LLM-based encoding models of the brain into statements that can be tested. An LLM writes a short natural-language explanation of what drives each voxel or region of interest, then writes new stories built to drive it, and follow-up fMRI experiments check the prediction. In three participants, each with 20 hours of story-listening fMRI, the explanations held for single voxels and for cortical regions, including newly identified micro-ROIs in prefrontal cortex, and explanatory accuracy tracked the predictive power and stability of the underlying models.
- How: Voxelwise encoding models fitted on LLM activations for 20 hours of narrative listening per participant; an LLM summarises each model into an explanation and writes stories to drive it; follow-up fMRI in the same participants tests the prediction.
- Note: Open access (CC BY 4.0). First posted as arXiv:2410.00812 in October 2024 and published in Nature Neuroscience on 16 Dec 2026. Three participants only.
- Paper: https://doi.org/10.1038/s41593-026-02526-3 (Nature Neuroscience) doi:10.1038/s41593-026-02526-3
- Page: https://www.nature.com/articles/s41593-026-02526-3
- Code: https://github.com/microsoft/automated-brain-explanations
- Data: https://openneuro.org/datasets/ds003020

#### Larger language models better align with neural representations of natural language — Zhuoqiao Hong, Haocheng Wang, Zaid Zada, Harshvardhan Gazula et al. (… Uri Hasson, Samuel Nastase, Ariel Goldstein) (2026)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Human, Language model
- Idea: In intracranial recordings, bigger language models still fit the brain better.
- What: ECoG from epilepsy patients listening to a 30-minute story was predicted from every hidden layer of several LLM families, including models trained on a fixed dataset so that size could be separated from architecture and data. Larger LLMs predicted neural activity better, the best-performing layer moved relatively earlier as size grew (a logarithmic relationship), and the best layer varied across regions in line with a language-processing hierarchy.
- How: Electrode-wise encoding models from layer-wise LLM embeddings to word-level ECoG.
- Paper: https://doi.org/10.7554/eLife.101204 (eLife) doi:10.7554/eLife.101204
- Page: https://elifesciences.org/articles/101204

#### Assessing consciousness during text processing: Neural correlates of the J-space in large language models — Pierre Orhan, Laurent Bonnasse-Gahot, Lina Jeantin, … Stanislas Dehaene (2026)
- Type: Paper · Status: Preprint · Access: Non-invasive · Systems: Human, Language model
- Idea: The part of an LLM that can be put into words maps onto the brain network linked to conscious access.
- What: The J-space is the small part of a language model's activity that the model can report on. In fMRI recorded while people heard or read natural stories, J-space activity predicted a broad associative network (angular gyrus, intraparietal cortex, prefrontal cortex, precuneus), the regions expected at the core of the global neuronal workspace. It explained variance beyond auditory, visual, phonological, lexical, syntactic and semantic predictors, and across 24 recent models, more capable ones showed a larger J-space-to-brain correlation.
- How: Encoding models predict story fMRI from J-space activity, with controls for sensory and linguistic predictors, across 24 language models.
- Note: Correlational: a shared functional profile, not evidence that a model is conscious. Follows gurnee-2026-global-workspace; read it with the commentary dehaene-2026-claude-global-workspace. The arXiv HTML has no figure files, so there is no image.
- Paper: https://arxiv.org/abs/2612.38943 (arXiv preprint)
- Page: https://arxiv.org/abs/2612.38943

#### Reading the signs: Encoding models generalize from English to ASL in novice signers — Megan E. Hillis, Rachel Sortino, Yeongji Lee, Rachel G. Pizzie, David J. M. Kraemer (2026)
- Type: Paper · Status: Preprint · Access: Non-invasive · Systems: Human, Language model
- Idea: Three weeks into a new language, its meanings already land where the old ones live.
- What: Thirty-two English speakers were scanned before and after a three-week introduction to American Sign Language. A model trained to predict their brain responses to spoken English from language-model embeddings also predicted responses to signed sentences, in a region including the angular and supramarginal gyri on both sides. The prediction was better for sentences the person could translate well.
- How: Voxelwise encoding model from GPT-2 features, trained on English listening and tested on ASL viewing.
- Note: Novice hearing learners, so it says little about native signers.
- Paper: https://www.biorxiv.org/content/10.64898/2026.12.18.773087v1 (bioRxiv preprint) doi:10.64898/2026.12.18.773087
- Page: https://www.biorxiv.org/content/10.64898/2026.12.18.773087v1

#### Increasing alignment of large language models with language processing in the human brain — Changjiang Gao, Zhengwu Ma, Jiajun Chen, Ping Li, Shujian Huang, Jixing Li (2025)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Language model
- Idea: Scale, not instruction tuning, moves LLMs toward the reading brain.
- What: Compares base and instruction-tuned LLMs of different sizes with eye-tracking and fMRI recorded during naturalistic reading. Simply making models larger brought them closer to the human brain than instruction tuning did.
- How: Encoding and behavioural fits for base versus instruction-tuned LLMs on naturalistic reading data.
- Paper: https://doi.org/10.1038/s43588-025-00863-0 (Nature Computational Science 5, 1080-1090) doi:10.1038/s43588-025-00863-0
- Page: https://doi.org/10.1038/s43588-025-00863-0

#### Evidence of a predictive coding hierarchy in the human brain listening to speech — Charlotte Caucheteux, Alexandre Gramfort, Jean-Rémi King (2023)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Language model
- Idea: The brain forecasts further ahead and more abstractly than a next-word model does.
- What: fMRI from 304 participants listening to short stories confirmed that language-model activations map linearly onto brain responses to speech. Adding predictions that span multiple timescales improved the mapping, and these forecasts were organised hierarchically: frontoparietal cortices predicted higher-level, longer-range and more contextual representations than temporal cortices.
- How: Language-model activations augmented with forecasts of upcoming words at several distances, mapped onto story-listening fMRI.
- Paper: https://doi.org/10.1038/s41562-022-01516-2 (Nature Human Behaviour) doi:10.1038/s41562-022-01516-2
- Page: https://doi.org/10.1038/s41562-022-01516-2

#### Scaling laws for language encoding models in fMRI — Richard Antonello, Aditya R. Vaidya, Alexander G. Huth (2023)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Language model, Speech / audio model
- Idea: Bigger models, more scan hours: brain prediction follows a scaling law.
- What: Brain prediction performance scaled logarithmically with language-model size from 125M to 30B parameters (OPT and LLaMA), with about 15% higher encoding performance on held-out data across 3 subjects; it also scaled logarithmically with the amount of fMRI training data. Acoustic models (HuBERT, WavLM, Whisper) showed comparable gains, and noise-ceiling analysis suggested performance is nearing the maximum in areas such as precuneus and higher auditory cortex.
- How: Voxelwise encoding models from LLM and speech-model features on many hours of story-listening fMRI per subject.
- Note: Huth lab (UT Austin). A protocol-specific scaling result; compare with the plateaus in AlKhamissi et al. 2025.
- Paper: https://arxiv.org/abs/2305.11863 (NeurIPS 2023)
- Page: https://arxiv.org/abs/2305.11863

#### Brains and algorithms partially converge in natural language processing — Charlotte Caucheteux, Jean-Rémi King (2022)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Language model
- Idea: Language models and brains meet partway, and word prediction is the road between them.
- What: Compares many deep language models with brain responses to 400 isolated sentences in 102 subjects, each recorded for two hours with fMRI and MEG. The similarity between models and brain depends primarily on how well a model predicts words from context, and it reveals perceptual, lexical and compositional representations rising and persisting within each cortical region.
- How: Linear encoding of model activations onto fMRI and MEG; disentangling architecture, training and performance.
- Note: Jean-Rémi King's group (Meta FAIR / ENS). 'Partially' is the important word.
- Paper: https://doi.org/10.1038/s42003-022-03036-1 (Communications Biology 5, 134) doi:10.1038/s42003-022-03036-1
- Page: https://doi.org/10.1038/s42003-022-03036-1

#### Shared computational principles for language processing in humans and deep language models — Ariel Goldstein, Zaid Zada, Eliav Buchnik, Mariano Schain et al. (… Uri Hasson) (2022)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Human, Language model
- Idea: Brains, like GPT, guess the next word and register their surprise.
- What: Nine epilepsy patients listened to a 30-minute podcast while ECoG was recorded. The brain and autoregressive language models share three principles while processing the same narrative: both continuously predict the next word before it arrives, both compare that prediction with the incoming word to compute surprise, and both represent words with contextual embeddings.
- How: Electrode-wise encoding of GPT-2 embeddings, predictability and surprise onto ECoG around word onset.
- Note: Hasson and Goldstein labs (Princeton, Hebrew University). Invasive clinical recordings.
- Paper: https://doi.org/10.1038/s41593-022-01026-4 (Nature Neuroscience 25, 369-380) doi:10.1038/s41593-022-01026-4
- Page: https://doi.org/10.1038/s41593-022-01026-4

#### The neural architecture of language: Integrative modeling converges on predictive processing — Martin Schrimpf, Idan Asher Blank, Greta Tuckute, Carina Kauf, Eghbal A. Hosseini, Nancy Kanwisher, Joshua B. Tenenbaum, Evelina Fedorenko (2021)
- Type: Paper · Status: Peer-reviewed · Systems: Human, Language model
- Idea: The better a model predicts the next word, the more it looks like the language network.
- What: A systematic integrative study of language models against human language processing. The most powerful transformer models predicted nearly 100% of the explainable variance in neural responses to sentences and generalised across datasets and modalities (fMRI and ECoG); models' neural fit ('brain score') and fit to behaviour both correlated strongly with next-word prediction accuracy, but not with other language tasks.
- How: Brain-Score style benchmarking of many language models on fMRI, ECoG and behavioural (reading-time) datasets.
- Note: Fedorenko and Kanwisher labs (MIT). Later work (Feghhi et al. 2024; Hadidi et al. 2026) shows parts of this dataset's high scores came from shuffled splits and simple confounds. Video: authors discuss the paper on CBMM.
- Paper: https://doi.org/10.1073/pnas.2105646118 (PNAS 118(45)) doi:10.1073/pnas.2105646118
- Video: https://www.youtube.com/watch?v=LpOaXDwP1fQ
- Page: https://doi.org/10.1073/pnas.2105646118

#### Interpreting and improving natural-language processing (in machines) with natural language-processing (in the brain) — Mariya Toneva, Leila Wehbe (2019)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Language model
- Idea: Use the brain as a probe to understand and even improve language models.
- What: Uses brain recordings of people reading natural text to interpret the embeddings of ELMo, USE, BERT and Transformer-XL across layer depth, context length and attention type. Transformers showed interactions between layer depth and context length and between depth and attention type; removing the learned attention in BERT's shallow layers, guided by these results, improved performance on a range of syntactic tasks.
- How: Encoding models from model layers to brain recordings during reading; attention ablations in BERT.
- Note: NeurIPS 2019. Mariya Toneva now leads a group at MPI for Software Systems; the video is her own overview of this line of work.
- Paper: https://arxiv.org/abs/1905.11833 (NeurIPS 2019)
- Video: https://www.youtube.com/watch?v=lDjZkmR5cVw
- Page: https://arxiv.org/abs/1905.11833

### Speech, audio & music models

Self-supervised speech and audio models compared with auditory cortex.

#### Divergent paths in audiovisual speech integration in humans and audiovisual speech recognition models — Z. Wang, G. Li, S. Wang, C. Dong (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Human, Speech / audio model
- Idea: Models that hear and lip-read are not fooled the way we are.
- What: In the McGurk illusion, a mouth saying one syllable changes the syllable you hear. The authors compared 342,426 human trials with three speech-recognition models that also read lips. The models had fewer fused illusions or made other errors, and none reproduced how human answers vary from speaker to speaker.
- How: Bayesian framework comparing people with AV-HuBERT, Whisper-Flamingo and USR 2.0 on syllables from 100 speakers.
- Note: Behaviour only, no brain data. The licence does not allow adapted figures, so no image.
- Paper: https://www.biorxiv.org/content/10.64898/2026.12.27.777016v1 (bioRxiv (preprint))
- Page: https://www.biorxiv.org/content/10.64898/2026.12.27.777016v1

#### deepSTRF: an open-source framework for modeling auditory neural responses across datasets and species — U. Rancon, K. Gjorgjieski, F. H. Sinz, … T. Masquelier (2026)
- Type: Tool / method · Status: Preprint · Systems: Other animals, Songbird, Mouse, Human
- Idea: One toolbox to ask how ferrets, finches, mice and people hear.
- What: An open PyTorch library that puts hearing research on common ground: 13 public datasets from six species, plus a human EEG set, behind one interface. It includes models from classical receptive fields to Transformers, with pretrained weights. The authors also train models jointly across datasets, as a step towards auditory foundation models.
- How: Shared dataset, model and metric classes for encoding and decoding, with a benchmark across datasets.
- Note: A tool paper.
- Paper: https://www.biorxiv.org/content/10.64898/2026.12.28.776977v1 (bioRxiv (preprint)) doi:10.64898/2026.12.28.776977
- Page: https://www.biorxiv.org/content/10.64898/2026.12.28.776977v1

#### A unified acoustic-to-speech-to-language embedding space captures the neural basis of natural language processing in everyday conversations — Ariel Goldstein, Haocheng Wang, Leonard Niekerken, Mariano Schain et al. (… Uri Hasson) (2025)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Human, Speech / audio model, Language model
- Idea: One speech-to-text model spans the brain's whole path from sound to meaning in real conversation.
- What: ECoG across 100 hours of speech production and comprehension in open-ended real-life conversations was predicted from acoustic, speech and word-level embeddings of Whisper. The model predicted neural activity at each level of the language hierarchy over hours of new conversation; sensory and motor regions aligned with its speech embeddings and higher language areas with its language embeddings, and it captured language-to-speech encoding before articulation and speech-to-language encoding after.
- How: Linear encoding of Whisper encoder and decoder embeddings onto intracranial recordings during natural conversations.
- Note: Hasson and Goldstein labs; invasive clinical recordings.
- Paper: https://doi.org/10.1038/s41562-025-02105-9 (Nature Human Behaviour) doi:10.1038/s41562-025-02105-9
- Page: https://doi.org/10.1038/s41562-025-02105-9

#### Dissecting neural computations in the human auditory pathway using deep neural networks for speech — Yuanning Li, Gopala K. Anumanchipalli, Abdelrahman Mohamed, Peili Chen et al. (… Edward F. Chang) (2023)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Human, Speech / audio model
- Idea: Speech models and the auditory pathway climb the same ladder, and the language you trained on matters.
- What: Speech representations in deep networks were compared with neural activity from the auditory nerve to speech cortex. Layer representations correlated with activity throughout the ascending auditory system, unsupervised speech models did at least as well as supervised or fine-tuned ones, deeper layers matched higher-order auditory cortex with computations aligned to phonemic and syllabic structure, and models trained on English or Mandarin predicted cortical responses in native speakers of each language.
- How: Layer-wise encoding of supervised and unsupervised speech DNNs onto activity along the ascending auditory pathway, including intracranial recordings, in English and Mandarin speakers.
- Note: Chang lab (UCSF). Invasive recordings from neurosurgical patients.
- Paper: https://doi.org/10.1038/s41593-023-01468-4 (Nature Neuroscience) doi:10.1038/s41593-023-01468-4
- Page: https://doi.org/10.1038/s41593-023-01468-4

#### Many but not all deep neural network audio models capture brain responses and exhibit correspondence between model stages and brain regions — Greta Tuckute, Jenelle Feather, Dana Boebinger, Josh H. McDermott (2023)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Speech / audio model
- Idea: Hearing in noise makes models more brain-like.
- What: Evaluates publicly available audio networks plus in-house models trained on four tasks against auditory cortex fMRI. Most outpredicted standard spectrotemporal filter-bank models and showed stage-region correspondence (middle stages for primary, deep stages for non-primary cortex), but some state-of-the-art models predicted substantially worse; models trained to recognise speech in noise beat those trained in quiet, and multi-task training gave the best overall predictions.
- How: Voxelwise and component-wise encoding of many audio networks on two auditory fMRI datasets.
- Paper: https://doi.org/10.1371/journal.pbio.3002366 (PLOS Biology) doi:10.1371/journal.pbio.3002366
- Page: https://doi.org/10.1371/journal.pbio.3002366

#### Toward a realistic model of speech processing in the brain with self-supervised learning — Juliette Millet, Charlotte Caucheteux, Pierre Orhan, Yves Boubenec, Alexandre Gramfort, Ewan Dunbar, Christophe Pallier, Jean-Rémi King (2022)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Speech / audio model
- Idea: An infant's worth of unlabelled speech is enough for a brain-like speech model.
- What: Compares the self-supervised speech model Wav2Vec 2.0 with fMRI from 412 English, French and Mandarin speakers listening to about an hour of audiobooks. The model learns brain-like representations with as little as 600 hours of unlabelled speech, its functional hierarchy aligns with the cortical speech hierarchy, and different training regimes yield sound-generic, speech-specific and language-specific representations resembling prefrontal and temporal cortices, confirmed against the behaviour of 386 further participants.
- How: Encoding Wav2Vec 2.0 layers onto fMRI across three languages; controlled training regimes; behavioural phone discrimination.
- Note: Meta AI / ENS (Jean-Rémi King).
- Paper: https://arxiv.org/abs/2206.01685 (NeurIPS 2022)
- Page: https://arxiv.org/abs/2206.01685

#### A Task-Optimized Neural Network Replicates Human Auditory Behavior, Predicts Brain Responses, and Reveals a Cortical Processing Hierarchy — Alexander J. E. Kell, Daniel L. K. Yamins, Erica N. Shook, Sam V. Norman-Haignere, Josh H. McDermott (2018)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Speech / audio model
- Idea: The goal-driven recipe that worked for vision also works for hearing.
- What: Hierarchical networks optimised for speech and music recognition; the best one had separate speech and music pathways after shared early processing, performed both tasks as well as humans and made human-like errors. It predicted fMRI voxel responses throughout auditory cortex substantially better than spectrotemporal filter models, with primary and non-primary cortex best predicted by intermediate and late layers respectively.
- How: Architecture search for speech and music recognition networks; voxelwise fMRI encoding across layers.
- Note: McDermott lab (MIT). Neuron figures are not openly licensed; the video is a CBMM talk by Josh McDermott on neural network models of hearing.
- Paper: https://doi.org/10.1016/j.neuron.2018.03.044 (Neuron 98(3), 630-644) doi:10.1016/j.neuron.2018.03.044
- Video: https://www.youtube.com/watch?v=zrLulOXryVA
- Page: https://doi.org/10.1016/j.neuron.2018.03.044

### Brain-tuned & brain-guided models

Training or steering models with brain data, and models that drive neurons.

#### Beyond representational alignment with brain-guided language models for robust reasoning — Mingqing Xiao, Kai Du, Zhouchen Lin (2026)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Language model
- Idea: From correlation to guidance: brain signals used as a steering wheel for LLM reasoning.
- What: Focusing on deductive reasoning, LLM internal representations explained a substantial fraction of the explainable fMRI variance in reasoning-related regions in aggregate, but less within specific reasoning types. The authors then steered model representations along directions induced by the joint structure of model and brain data, at inference and in fine-tuning; across ten LLMs (1.5B to 72B parameters) task-evoked brain signals improved reasoning, with transfer across reasoning types and up to 13% absolute accuracy gain.
- How: Neural predictivity of LLMs for task fMRI; intervention directions from paired brain-model representations; inference-time steering and fine-tuning.
- Note: Peking University (Zhouchen Lin). Figure from the arXiv version (CC BY-NC-SA).
- Paper: https://doi.org/10.1038/s42256-026-01278-w (Nature Machine Intelligence) doi:10.1038/s42256-026-01278-w
- Page: https://doi.org/10.1038/s42256-026-01278-w

#### Transferring EEG-Aligned Visual Geometry to Unseen Concepts — Jung-Sun Lee, Ha-Na Jo, Seung-Han Kim (2026)
- Type: Paper · Status: Preprint · Access: Non-invasive · Systems: Human, Vision model
- Idea: Teach a vision model the shape of human similarity, and it carries over to things it was never taught.
- What: Small adapters were trained to reshape the features of frozen vision encoders so that similarities between concepts match those in human EEG. On concepts and images never used in training, representational similarity rose from 0.159 to 0.271 for CLIP, 0.116 to 0.250 for SigLIP and 0.094 to 0.144 for DINOv3. At use time the adapters need only images, no EEG.
- How: Residual bottleneck adapters on CLIP, SigLIP and DINOv3 features, supervised by pairwise concept similarity in THINGS-EEG2.
- Note: Better neural alignment comes at some cost to the encoder's original visual geometry.
- Paper: https://arxiv.org/abs/2612.33841 (arXiv preprint)
- Page: https://arxiv.org/abs/2612.33841

#### Improving Semantic Understanding in Speech Language Models via Brain-tuning — Omer Moussa, Dietrich Klakow, Mariya Toneva (2025)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Speech / audio model
- Idea: Fine-tune a model on brain data and it understands meaning better.
- What: Speech language models are fine-tuned directly on fMRI recordings of people listening to natural stories ('brain-tuning'). Across 3 pretrained model families, brain-tuning improved alignment with new brain recordings in semantic language regions, reduced reliance on low-level speech features, and gave consistent gains on a range of downstream tasks along with a more semantic representational space.
- How: Fine-tuning 3 pretrained speech model families to predict fMRI responses to stories; downstream semantic evaluations.
- Note: Toneva group (MPI-SWS), ICLR 2025.
- Paper: https://arxiv.org/abs/2410.09230 (ICLR 2025)
- Video: https://www.youtube.com/watch?v=YiXqvCLZS5Y
- Page: https://arxiv.org/abs/2410.09230

#### Aligning machine and human visual representations across abstraction levels — Lukas Muttenthaler, Klaus Greff, Frieda Born, Bernhard Spitzer et al. (9 authors, incl. Simon Kornblith) (2025)
- Type: Paper · Status: Peer-reviewed · Systems: Human, Vision model
- Idea: Teach a model how people group things, and it becomes both more human and more robust.
- What: Human conceptual knowledge is organised hierarchically from fine to coarse distinctions, but vision models do not capture all these levels. The authors train a teacher to imitate human similarity judgements, then transfer its human-aligned structure into pretrained vision foundation models by fine-tuning; the resulting models better approximate human behaviour and uncertainty across many similarity tasks and also generalise better, with more out-of-distribution robustness.
- How: Teacher model fitted to human odd-one-out judgements; distillation of its similarity structure into vision foundation models.
- Note: Alignment with human behaviour, not neural recordings.
- Paper: https://doi.org/10.1038/s41586-025-09631-6 (Nature) doi:10.1038/s41586-025-09631-6
- Page: https://doi.org/10.1038/s41586-025-09631-6

#### Driving and suppressing the human language network using large language models — Greta Tuckute, Aalok Sathe, Shashank Srikant, Maya Taliaferro, Mingye Wang, Martin Schrimpf, Kendrick Kay, Evelina Fedorenko (2024)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Language model
- Idea: A language model can choose sentences that turn the brain's language network up or down.
- What: An encoding model built on GPT, trained on fMRI responses to 1,000 diverse sentences, predicted how strongly each sentence would drive the language network. It was then used to pick new sentences predicted to drive or suppress responses, and these sentences did strongly drive and suppress language areas in new individuals; surprisal and well-formedness were key determinants of response strength.
- How: GPT-based encoding model of the language network; model-selected drive and suppress sentences tested prospectively with fMRI.
- Note: Fedorenko lab (MIT). A prospective test, stronger than fitting archived data; it controls an aggregate regional response, not fine-grained content. Figure from the CC BY-NC-ND preprint version.
- Paper: https://doi.org/10.1038/s41562-023-01783-7 (Nature Human Behaviour 8, 544-561) doi:10.1038/s41562-023-01783-7
- Page: https://doi.org/10.1038/s41562-023-01783-7

#### Brain Diffusion for Visual Exploration: Cortical Discovery using Large Scale Generative Models — Andrew F. Luo, Margaret M. Henderson, Leila Wehbe, Michael J. Tarr (2023)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Vision model
- Idea: Ask a diffusion model what a patch of visual cortex wants to see.
- What: BrainDiVE combines large diffusion models with brain-guided synthesis to generate images predicted to activate a chosen region of human visual cortex, learned from paired natural images and fMRI. It produces preferred images with the right semantic specificity for known category-selective regions, distinguishes regions selective for the same category, and reveals new functional subdivisions validated with behavioural data.
- How: Gradient guidance of a diffusion model by an fMRI encoder trained on the Natural Scenes Dataset.
- Note: NeurIPS 2023 oral. Images are predicted to drive regions; this paper validates them with behaviour, not new scans.
- Paper: https://arxiv.org/abs/2306.03089 (NeurIPS 2023)
- Page: https://www.cs.cmu.edu/~afluo/BrainDiVE/

#### Evolving Images for Visual Neurons Using a Deep Generative Network Reveals Coding Principles and Neuronal Preferences — Carlos R. Ponce, Will Xiao, Peter F. Schade, Till S. Hartmann, Gabriel Kreiman, Margaret S. Livingstone (2019)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Macaque, Vision model
- Idea: Let the neuron itself paint the picture it likes best.
- What: A genetic algorithm searched the latent space of a generative network for images that maximised the firing of neurons in monkey inferotemporal cortex, with no assumptions about features or categories. It evolved rich synthetic images with complex combinations of shapes, colours and textures, sometimes resembling animals or familiar people and sometimes matching no clear category.
- How: Closed-loop XDREAM: generative network plus genetic algorithm driven by live recordings.
- Note: Livingstone lab (Harvard). Video: CBMM.
- Paper: https://doi.org/10.1016/j.cell.2019.04.005 (Cell 177(4), 999-1009) doi:10.1016/j.cell.2019.04.005
- Video: https://www.youtube.com/watch?v=w1YNa1LfbW4
- Page: https://doi.org/10.1016/j.cell.2019.04.005

#### Neural population control via deep image synthesis — Pouya Bashivan, Kohitij Kar, James J. DiCarlo (2019)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Macaque, Vision model
- Idea: If a model is good enough, its pictures can steer real neurons.
- What: Using an ANN model of the ventral stream to synthesise images, the authors could predictably push the spiking of targeted macaque V4 sites beyond naturally occurring levels, and set the activity state of whole populations of V4 sites independently, even sites with overlapping receptive fields. The images are delivered through the eyes, so the control itself is non-invasive; recording used implanted arrays.
- How: Model-guided image synthesis for single-site 'stretch' and population-state control, tested on implanted V4 arrays.
- Note: DiCarlo lab (MIT). The video is CBMM's discussion with the three authors.
- Paper: https://doi.org/10.1126/science.aav9436 (Science 364(6439)) doi:10.1126/science.aav9436
- Video: https://www.youtube.com/watch?v=lUazMZ9jSV8
- Page: https://doi.org/10.1126/science.aav9436

### Datasets & benchmarks

The shared recordings and leaderboards behind the field.

#### Modeling short visual events through the BOLD moments video fMRI dataset and metadata — Benjamin Lahner, Kshitij Dwivedi, Polina Iamshchinina, Monika Graumann et al. (2024)
- Type: Dataset · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Vision model
- Idea: Three-second moments: a benchmark for how brains and video models see events.
- What: The BOLD Moments Dataset: whole-brain fMRI responses from ten people to over 1,000 short (3 s) naturalistic video clips of visual events, with extensive metadata. The authors show how the brain represents word- and sentence-level descriptions of events, find correlates of video memorability extending into parietal cortex, and report a hierarchical match between cortical regions and video-computable deep networks.
- How: Event-related fMRI with repeated clips; encoding with video DNNs and caption embeddings.
- Paper: https://doi.org/10.1038/s41467-024-50310-3 (Nature Communications) doi:10.1038/s41467-024-50310-3
- Page: https://doi.org/10.1038/s41467-024-50310-3

#### The Algonauts Project 2023 Challenge: How the Human Brain Makes Sense of Natural Scenes — Alessandro T. Gifford, Benjamin Lahner, Sari Saba-Sadiya, Martina G. Vilas et al. (2023)
- Type: Project / programme · Status: Preprint · Access: Non-invasive · Systems: Human, Vision model
- Idea: Turning 'which model is most brain-like' into an open competition.
- What: The 2023 Algonauts challenge invited anyone to build computational models of the visual brain on the Natural Scenes Dataset, whose high-quality fMRI covers responses to about 73,000 different naturalistic colour scenes. A public leaderboard, updated automatically after each submission, made results directly comparable. The 2025 edition moved to multimodal movies (listed under Brain Foundation Models).
- How: Open encoding-model challenge on NSD with held-out test images and an automatic leaderboard.
- Note: The Natural Scenes Dataset itself (Allen et al. 2022) is listed under Brain Decoding.
- Paper: https://arxiv.org/abs/2301.03198 (arXiv preprint)
- Page: https://algonautsproject.com/

#### THINGS-data, a multimodal collection of large-scale datasets for investigating object representations in human brain and behavior — Martin N. Hebart, Oliver Contier, Lina Teichmann, Adam H. Rockter et al. (2023)
- Type: Dataset · Status: Peer-reviewed · Access: Non-invasive · Systems: Human
- Idea: One object vocabulary, measured in brains, behaviour and now models.
- What: THINGS-data combines densely sampled fMRI and MEG with 4.70 million similarity judgements for thousands of photographs of up to 1,854 object concepts. Its breadth of richly annotated objects lets many hypotheses be tested at scale and lets the datasets be combined for a broad view of object processing.
- How: fMRI, MEG and online triplet odd-one-out judgements on THINGS images.
- Note: Hebart lab (MPI CBS / Giessen) and NIMH. Used by Mahner et al. 2026, van Bree & Hebart 2026 and Du et al. 2025 in this map.
- Paper: https://doi.org/10.7554/eLife.82580 (eLife) doi:10.7554/eLife.82580
- Page: https://things-initiative.org/
- Data: https://things-initiative.org/

#### The “Narratives” fMRI dataset for evaluating models of naturalistic language comprehension — Samuel A. Nastase, Yun-Fei Liu, Hanna Hillman, Asieh Zadbood et al. (… Uri Hasson) (2021)
- Type: Dataset · Status: Peer-reviewed · Access: Non-invasive · Systems: Human
- Idea: The shared story library on which many LLM-brain studies are run.
- What: Narratives aggregates fMRI from people listening to naturalistic spoken stories: 345 subjects, 891 functional scans and 27 stories totalling about 4.6 hours of unique stimuli (about 43,000 words). Standardised and preprocessed data come with the audio and time-stamped phoneme- and word-level transcripts, as a benchmark for models of language and narrative comprehension.
- How: Aggregated, BIDS-formatted naturalistic story-listening fMRI with aligned transcripts.
- Note: Hasson lab (Princeton).
- Paper: https://doi.org/10.1038/s41597-021-01033-3 (Scientific Data) doi:10.1038/s41597-021-01033-3
- Page: https://doi.org/10.1038/s41597-021-01033-3

#### Brain-Score: Which Artificial Neural Network for Object Recognition is most Brain-Like? — Martin Schrimpf, Jonas Kubilius, Ha Hong, Najib J. Majaj et al. (… Daniel L. K. Yamins, James J. DiCarlo) (2018)
- Type: Tool / method · Status: Preprint · Systems: Macaque, Human, Vision model
- Idea: A leaderboard that ranks AI models by how brain-like they are.
- What: Brain-Score is a composite of neural and behavioural benchmarks that scores any network on how similar it is to the primate ventral stream for core object recognition. In the first round DenseNet-169, CORnet-S and ResNet-101 were most brain-like; gains in ImageNet accuracy led to gains on Brain-Score but the correlation weakened above about 70% top-1, and some smaller networks were more brain-like than many top ImageNet models. The platform (brain-score.org) now hosts vision and language leaderboards.
- How: Composite benchmark of V4 and IT neural predictivity and behavioural consistency; open submission platform.
- Note: The 2018 paper is a bioRxiv preprint; the platform is maintained by DiCarlo (MIT) and Schrimpf (EPFL). Scores depend on benchmark composition and reliability. Video: Martin Schrimpf at MIT Quest.
- Paper: https://doi.org/10.1101/407007 (bioRxiv) doi:10.1101/407007
- Video: https://www.youtube.com/watch?v=-Hau9_8r2Ew
- Page: https://www.brain-score.org/
- Demo: https://www.brain-score.org/

### Methods & caveats

What alignment scores can and cannot show.

#### Spurious alignment between large language models and brains can emerge from non-robust methods and overlooked confounds — Nima Hadidi, Ebrahim Feghhi, Bryan H. Song, Idan A. Blank, Jonathan C. Kao (2026)
- Type: Paper · Status: Peer-reviewed · Systems: Human, Language model
- Idea: Some of the brain-likeness of LLMs is the calendar and the word rate.
- What: A large-scale robustness check of LLM-brain alignment across many models, methods and three widely used neural datasets. Shuffled train-test splits produced influential but spurious findings, the way activations are extracted can favour particular model classes, and confounds, especially positional signals and word rate, performed competitively with trained LLMs and fully accounted for the neural predictivity of untrained LLMs.
- How: Re-analysis with contiguous splits, alternative feature extraction and simple confound baselines.
- Note: Essential reading before trusting any 'brain score' claim. Peer-reviewed follow-up of Feghhi et al. 2024.
- Paper: https://doi.org/10.1038/s41467-026-72253-7 (Nature Communications 17, 5769) doi:10.1038/s41467-026-72253-7
- Page: https://doi.org/10.1038/s41467-026-72253-7

#### A decade of comparing brains to DNNs: Progress and perspectives — Lea-Maria Schmitt, Dota Tianai Dong, Emin Çelik, Floris P. de Lange, Mariya Toneva (2026)
- Type: Review / perspective · Status: Peer-reviewed · Systems: Human, Vision model, Language model
- Idea: The field's own ten-year report card.
- What: A feature review of ten years of brain-DNN comparison, from convolutional networks and vision to language models. It describes how the comparisons validated existing hypotheses and generated new ones about information processing, connectivity and computational goals, the persisting debates over interpretability and validity of the mappings, and argues for integrating vision and language insights with better models and experiments.
- How: Review in Trends in Cognitive Sciences.
- Note: The best single starting review for this whole field. Open access (CC BY 4.0); the figure is its Fig. 1.
- Paper: https://doi.org/10.1016/j.tics.2026.06.011 (Trends in Cognitive Sciences) doi:10.1016/j.tics.2026.06.011
- Page: https://doi.org/10.1016/j.tics.2026.06.011

#### When Good Brain Predictors Make Bad Brain Controllers: A Regression Theory of Prediction-Control Dissociation — Binxu Wang, Jacob S. Prince, Margaret S. Livingstone, … Cengiz Pehlevan (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Macaque, Vision model
- Idea: Predicting a neuron and steering it are different tests; passing the first does not mean passing the second.
- What: Deep networks that predict visual neurons equally well can differ sharply when they are used to synthesise images that drive those neurons. This paper explains why with a linear teacher–student model: optimising a stimulus creates its own distribution shift, and the regularisation that is best for prediction is not the best for control. Control is most fragile when feature directions feed back into low-variance, high-spatial-frequency image directions.
- How: Analysis with deterministic equivalents for ridge regression, extended to fixed feature maps and compared with recent in vivo control experiments.
- Note: Theory paper; the neural recordings shown in Fig. 1 come from the authors' earlier closed-loop study. A caution for every work that generates images to drive the brain.
- Paper: https://arxiv.org/abs/2612.36122 (arXiv preprint)
- Page: https://arxiv.org/abs/2612.36122

#### Discrimination-guided experiments reveal hidden differences among competing models of human visual cortex — Johannes Roth, Josefine Zerbe, Heiko H. Schütt, … Tal Golan (2026)
- Type: Paper · Status: Preprint · Access: Non-invasive · Systems: Human, Vision model
- Idea: If all models seem to match the brain, show the brain the pictures they disagree on.
- What: Very different neural networks often predict the visual cortex equally well. The authors searched millions of photographs for image sets on which competing models disagree, then showed them to people in an ultrahigh-field fMRI scanner. Models that had looked alike on ordinary images now differed markedly, and the overall match between models and brains dropped substantially.
- How: Noise-aware search for controversial image sets, tested in simulation and with ultrahigh-field fMRI.
- Note: A caution for claims of convergence: agreement may come from the choice of images.
- Paper: https://arxiv.org/abs/2612.48753 (arXiv preprint)
- Page: https://arxiv.org/abs/2612.48753

#### From Language to Cognition: How LLMs Outgrow the Human Language Network — Badr AlKhamissi, Greta Tuckute, Yingtian Tang, Taha Binhuraib, Antoine Bosselut, Martin Schrimpf (2025)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Language model
- Idea: LLMs match the language network early in training, then keep growing past it.
- What: Benchmarks 34 training checkpoints spanning 300B tokens across 8 model sizes. Brain alignment tracks formal linguistic competence more closely than functional competence (world knowledge and reasoning); the link between next-word prediction, behavioural alignment and brain alignment fades once models surpass human language proficiency, and model size is not a reliable predictor of alignment when feature count is controlled. Language-alignment benchmarks remain unsaturated.
- How: Language brain-alignment benchmarks over training checkpoints and model sizes, versus formal and functional competence tests.
- Note: EMNLP 2025. Schrimpf lab (EPFL). A counterweight to simple 'bigger is more brain-like' stories.
- Paper: https://arxiv.org/abs/2503.01830 (EMNLP 2025)
- Page: https://language-to-cognition.epfl.ch

#### What Are Large Language Models Mapping to in the Brain? A Case Against Over-Reliance on Brain Scores — Ebrahim Feghhi, Nima Hadidi, Bryan Song, Idan A. Blank, Jonathan C. Kao (2024)
- Type: Paper · Status: Preprint · Access: Non-invasive · Systems: Human, Language model
- Idea: Before you celebrate a brain score, check what it is actually predicting.
- What: Re-analyses three datasets from an influential LLM-to-brain study. With shuffled train-test splits, a trivial feature encoding temporal autocorrelation outperformed LLMs and accounted for most of the neural variance they explained; untrained LLMs' high scores were explained by sentence length and position; and trained LLMs' scores on the main fMRI reading dataset were largely explained by sentence length, position and static word embeddings, with only a small extra contribution from contextual representations.
- How: Contiguous train-test splits, simple feature baselines and variance partitioning on three neural datasets.
- Paper: https://arxiv.org/abs/2406.01538 (arXiv preprint)
- Page: https://arxiv.org/abs/2406.01538

#### Model metamers reveal divergent invariances between biological and artificial neural networks — Jenelle Feather, Guillaume Leclerc, Aleksander Mądry, Josh H. McDermott (2023)
- Type: Paper · Status: Peer-reviewed · Systems: Human, Vision model, Speech / audio model
- Idea: Two stimuli a model calls identical can sound or look like noise to us.
- What: Generates 'model metamers', stimuli whose activations at a model stage match those of a natural image or sound. For state-of-the-art supervised and unsupervised vision and audio models, metamers from late stages were often completely unrecognisable to humans; targeted changes improved but did not close the gap, and metamer recognisability dissociated from both standard brain-based benchmarks and adversarial vulnerability.
- How: Gradient-based synthesis of stimuli matched at each model stage; human recognition experiments.
- Note: McDermott lab (MIT). Shows that high brain-benchmark scores can coexist with very unhuman invariances.
- Paper: https://doi.org/10.1038/s41593-023-01442-0 (Nature Neuroscience) doi:10.1038/s41593-023-01442-0
- Page: https://doi.org/10.1038/s41593-023-01442-0

## Representational Convergence

Do different networks, brains and species arrive at the same representation of reality? The Platonic Representation Hypothesis, universal dimensions, privileged axes, and its first tests in human brains and brain models.

### The Platonic hypothesis

Models converge as they scale: the hypothesis and its follow-ups.

#### Back into Plato's Cave: Examining Cross-modal Representational Convergence at Scale — A. Sophia Koepke, Daniil Zverev, Shiry Ginosar, Alexei A. Efros (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Vision model, Language model
- Idea: Image and text models share coarse semantic structure, not one fine-grained reality.
- What: Re-examines the evidence for cross-modal convergence and finds it much weaker than claimed. The mutual k-nearest-neighbour metric used on 1,024 image-text pairs in the original study captures only coarse structure: as data scale up, k must grow proportionally to keep alignment from collapsing. The reported rise of alignment with language-model strength saturates for recent models, and alignment falls when the one-to-one image-caption pairing is replaced by non-bijective data.
- How: Scaling the PRH alignment test from about 1K to millions of image-text pairs, varying k, pairing structure, caption richness and language-model strength.
- Note: Strongest model-side critique of the Platonic hypothesis so far; pair it with Huh et al. 2024 and Gröger et al. 2026.
- Paper: https://arxiv.org/abs/2604.18572 (arXiv preprint)
- Page: https://akoepke.github.io/cave_umwelten/

#### The Umwelt Representation Hypothesis: rethinking Universality — Victoria Manglano Bosch, Rowan P. Sommers, Adrien Doerig, Tim C. Kietzmann (2026)
- Type: Review / perspective · Status: Peer-reviewed · Systems: Human, Vision model, Other animals
- Idea: Systems align where their worlds overlap, not because there is one world-model to find.
- What: Argues that the claim that all capable systems converge on one universal representation of reality is premature. The Umwelt Representation Hypothesis proposes that alignment between brains and networks comes from overlap in the ecological constraints under which systems develop, not from convergence to a single global optimum, and reviews evidence that differences between species, individuals and networks are systematic and adaptive.
- How: Perspective and review in Trends in Cognitive Sciences.
- Note: The main theoretical counter-proposal to Platonic universality. Open access (CC BY 4.0); the figure is its Fig. 1. Kietzmann lab, Osnabruck.
- Paper: https://doi.org/10.1016/j.tics.2026.07.004 (Trends in Cognitive Sciences) doi:10.1016/j.tics.2026.07.004
- Page: https://doi.org/10.1016/j.tics.2026.07.004

#### Proving and Improving the Platonic Representation Hypothesis with JEPAs — Randall Balestriero, Yann LeCun (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Vision model, Language model
- Idea: Convergence comes from the right training pairs, not from scale alone.
- What: Turns the Platonic hypothesis into a theorem for one model class: joint-embedding predictive architectures (JEPAs) trained separately on any number of modalities learn the same representation up to one rotation when their positive pairs are two observations of one scene ('good views'). Next-token prediction is cast as a JEPA with bad views, which the authors argue explains why language models align with vision only through scale; in experiments, good views needed 42 times fewer training samples to reach the same alignment, and a 109M-parameter text JEPA aligned with DINOv2 and CLIP image encoders better than every language model they evaluated, up to 72B parameters.
- How: A proof for JEPAs, plus experiments from 145k captions to the texts of 940M web images, fitting a scaling law of alignment.
- Note: Recent preprint from Meta/NYU authors, not yet peer-reviewed; the theorem covers JEPAs, not all networks, and says nothing yet about brains.
- Paper: https://arxiv.org/abs/2610.39302 (arXiv preprint)
- Page: https://arxiv.org/abs/2610.39302

#### Testing the Platonic Representation Hypothesis with Life-Event Models — Louis Boucherie, Sune Lehmann (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model, Human
- Idea: Models of lives and models of language agree on neighbourhoods, not on the whole map.
- What: A test of the Platonic Representation Hypothesis on a modality far from images and text: models trained on life-event histories from Danish national registries and US hospital records, compared with language models given descriptions of the same events. Agreement about which events are neighbours rose at every increase in life-model size. Agreement about the overall geometry stayed above chance but stopped growing beyond a few million parameters.
- How: Local and global alignment measures calibrated for chance agreement and layer selection, across model sizes.
- Note: Follows the calibration argued for in groger-2026-aristotelian-view.
- Paper: https://arxiv.org/abs/2612.30490 (arXiv preprint)
- Page: https://arxiv.org/abs/2612.30490

#### A Shared Causal Interface for Variable Binding Across Language Model Architectures — Xinlong Xu, Yoshua Y. Li (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: Different models share not only facts but the handle for updating who has what.
- What: Language models must keep track of who holds what as a story changes. This study edits that binding in one model and carries the edit into another through a closed-form rotation and scale. Across five 7B to 12B model families, transferred edits flipped the answer in 53 to 75% of cases, matching edits made natively in the receiving model, and the transfer also held for models without self-attention (Mamba, RWKV-7).
- How: Procrustes alignment on differences between the same entity in different roles, tested by counterfactual interchange.
- Note: Short synthetic binding tasks; whether it holds in long natural text is open.
- Paper: https://arxiv.org/abs/2612.32943 (arXiv preprint)
- Page: https://arxiv.org/abs/2612.32943
- Code: https://github.com/XrazyMee/shared-causal-binding-interface

#### The Platonic Universe: Do Foundation Models See the Same Sky? — UniverseTBD: Trinidad Borrell, Steven Dillmann, Kshitij Duraphe, Furkan Eris et al. (2025)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Vision model, Multimodal model
- Idea: The sky as a ground truth for whether models converge on reality.
- What: Uses astronomy as an external physical reference for the Platonic hypothesis. Eleven foundation-model families, from about 10M to 10B parameters, were evaluated frozen on crossmatched JWST, HSC and Legacy Survey images and DESI spectra; physics performance (redshift, stellar mass, specific star-formation rate) scaled with capacity, and local (mutual k-NN) but not global (CKA) alignment tracked it, even between spectra and images that share almost no low-level statistics.
- How: Linear probes for galaxy physics plus within-family, cross-modal and cross-architecture mutual k-NN and CKA.
- Note: Supports the Aristotelian (local) refinement over the strict Platonic view. Shares authors (Borrell, Marraffini) with the EEG 'Platonic Brain' paper, which cites it as its precursor in another modality.
- Paper: https://arxiv.org/abs/2509.19453 (arXiv preprint (NeurIPS 2025 workshop; ICML 2026 workshop listing))
- Page: https://arxiv.org/abs/2509.19453

#### Position: The Platonic Representation Hypothesis — Minyoung Huh, Brian Cheung, Tongzhou Wang, Phillip Isola (2024)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model, Language model
- Idea: Different models, trained on different data, may be drifting toward one shared picture of reality.
- What: A position paper arguing that representations in AI models are converging. The authors survey convergence across architectures, objectives and domains, then show that as vision models and language models get larger they measure distances between datapoints in more and more alike ways. They hypothesise that this points toward a shared statistical model of reality, a 'platonic representation', and discuss selective pressures toward it, limits and counterexamples.
- How: Literature survey plus mutual nearest-neighbour alignment between vision and language model embeddings of paired image-caption data, plotted against model performance.
- Note: The anchor of this whole section. Its metric and scale trend have since been tested hard: see Gröger et al. 2026 (calibration), Koepke et al. 2026 (coarse structure only) and Bosch et al. 2026 (Umwelt hypothesis). Phillip Isola's group (MIT CSAIL) is the one to follow.
- Paper: https://proceedings.mlr.press/v235/huh24a.html (ICML 2024 (PMLR 235))
- Video: https://www.youtube.com/watch?v=0W-cRw-EBAc
- Page: https://phillipi.github.io/prh/
- Code: https://github.com/minyoungg/platonic-rep

### Convergence in brains & brain models

Shared geometry across people, and across brain foundation models.

#### The Platonic Brain: Representational Convergence in EEG Foundation Models — Nicolas Waehner, Enzo Tagliazucchi, Jacobo Sitt, Demian Wassermann, Giovanni Franco Gabriel Marraffini, Trinidad Borrell (2026) ★ Featured
- Type: Paper · Status: Preprint · Access: Non-invasive · Systems: Human, Brain model, Language model, Vision model
- Idea: Brain models that read the brain better start to agree with each other, and, faintly, with language.
- What: The first test of the Platonic Representation Hypothesis on models trained on brain signals. Fourteen EEG foundation models from five families (FEMBA, LUNA, NeuroLM, ST-EEGFormer, REVE) embedded EEG from six people watching the same 180 minutes of The Big Bang Theory (CineBrain dataset), and were compared with each other and with vision (DINOv2, V-JEPA 2, VideoMAE) and language models (BLOOMZ, OpenLLaMA, run on scene captions). Models that decode a set of general EEG markers better aligned more with other EEG families, both locally (mutual k-NN, p = 0.003) and globally (CKA, p = 0.007), while parameter count did not order the models; across modalities, better EEG models aligned more with language in global geometry but not consistently with vision, and local alignment showed no consistent trend.
- How: Frozen embeddings of 14 EEG models, 4 vision and 2 language model families on aligned 10 s windows; mutual k-NN (k = 5) and linear CKA, calibrated against a cyclic-shift null that keeps each signal's temporal smoothness; capability measured as cross-validated decoding (R2) of NICE EEG markers (band power, spectral entropy, Hjorth parameters and others), compared within family.
- Note: A four-page workshop paper (Foundation Models for the Brain and Body), not yet peer-reviewed in a journal. Read it as convergence with capability, not with scale: parameter count did not predict alignment, and the authors say whether EEG models converge with scale remains open. The sample is small (14 models, six participants, one dataset), and EEG-to-video and EEG-to-language neighbourhood overlap cleared the time-shift null only modestly, so part of the cross-modal alignment may be shared temporal smoothness. The language result is global (CKA) only; the idea that language is a common reference frame for EEG is offered as a possibility, not tested. It builds directly on Huh et al. 2024 and on the Aristotelian null calibration of Gröger et al. 2026, both in this section.
- Paper: https://arxiv.org/abs/2611.05097 (arXiv preprint (workshop paper, Foundation Models for the Brain and Body)) doi:10.48550/arXiv.2611.05097
- Page: https://arxiv.org/html/2611.05097

#### Brain–Language Model Alignment: Insights into the Platonic Hypothesis and Intermediate-Layer Advantage — Angela Lopez-Cardona, Sebastian Idesis, Mireia Masias Bruns, Sergi Abadal, Ioannis Arapakis (2026)
- Type: Review / perspective · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Language model
- Idea: Across many fMRI studies, the middle of the model is where it looks most like the brain.
- What: Reviews 25 fMRI studies of brain-language model alignment published between 2023 and 2025 against two hypotheses: the Platonic Representation Hypothesis and the Intermediate-Layer Advantage, the observation that mid-depth layers often hold richer, more generalisable features. The authors find converging evidence for both.
- How: Structured review of 25 fMRI studies.
- Note: Workshop review (UniReps, NeurIPS 2025; PMLR 322). The NRI survey notes heterogeneous methods across the reviewed studies; read with Hadidi et al. 2026 on confounds.
- Paper: https://proceedings.mlr.press/v322/lopez-cardona26a.html (UniReps workshop proceedings (PMLR 322))
- Page: https://proceedings.mlr.press/v322/lopez-cardona26a.html

#### Alignment between Brains and AI: Evidence for Convergent Evolution across Modalities, Scales and Training Trajectories — Guobin Shen, Dongcheng Zhao, Yiting Dong, Qian Zhang, Yi Zeng (2026)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Language model, Vision model
- Idea: Getting better at tasks seems to drag models toward the brain, and brain-likeness comes first.
- What: Compares human brain activity with internal representations of over 600 language and vision models (1.33M to 72B parameters), from 60 million alignment measurements. Higher-performing models showed stronger brain alignment without any neural constraint, more for language models (r = 0.89) than vision models (r = 0.53), and in training trajectories alignment tended to appear before performance gains.
- How: Large-scale encoding and similarity analysis of model layers against fMRI, across model families, sizes and training checkpoints.
- Note: The neural assay is passive image viewing; language models are compared on visually grounded semantics. Compare with the plateaus reported by AlKhamissi et al. 2025 and the confounds in Hadidi et al. 2026. Earlier preprint title: 'Convergent Evolution across Modalities, Scales and Training Trajectories: Evidence for Human Brain-AI Alignment'.
- Paper: https://proceedings.mlr.press/v306/shen26ae.html (ICML 2026 (PMLR 306))
- Page: https://icml.cc/virtual/2026/poster/63351

#### Platonic Representations in the Human Brain: Unsupervised Recovery of Universal Geometry — Pablo Marcos-Manchón, Rishi Jha, Lluís Fuentemilla (2026)
- Type: Paper · Status: Preprint · Access: Non-invasive · Systems: Human, Brain model
- Idea: Two people's visual brains can be lined up by rotation alone, with no shared examples.
- What: Asks whether the 'strong' Platonic idea, translating between embedding spaces without paired data, works across human brains. A self-supervised encoder learns a separate embedding for each subject in the Natural Scenes Dataset from fMRI alone, using repeated presentations of the same images; these independently learned spaces can then be mapped onto each other with unsupervised orthogonal rotations, without paired cross-subject samples or any intermediate model representation. Synchronising the pairwise rotations into one shared latent space further improves cross-subject retrieval.
- How: Per-subject self-supervised fMRI encoders (NSD), unsupervised orthogonal alignment between subjects, synchronisation into a shared space, evaluated by cross-subject retrieval.
- Note: Evidence about brain-to-brain geometry within one species and one dataset, not about models becoming brain-like. Shares an author (Rishi Jha) with vec2vec ('Harnessing the Universal Geometry of Embeddings'), listed under Representation Transfer.
- Paper: https://arxiv.org/abs/2605.20496 (arXiv preprint)
- Page: https://arxiv.org/abs/2605.20496

#### Universal scale-free representations in human visual cortex — Raj Magesh Gauthaman, Brice Ménard, Michael F. Bonner (2025)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human
- Idea: People share not just a few big visual dimensions but a whole power-law spectrum of them.
- What: Analysing fMRI responses to natural scenes across several people, the authors find that visual-cortex representations follow a consistent scale-free organisation: variance decays as a power law across four orders of magnitude of latent dimensions, in multiple visual regions and individuals. After hyperalignment across people, these dimensions are largely shared, a universal high-dimensional spectrum that emerges despite differences in anatomy and experience.
- How: Cross-validated spectral analysis of fMRI (natural scenes) with hyperalignment across subjects.
- Note: Bonner lab (Johns Hopkins). Convergence across human brains, complementing Marcos-Manchon et al. 2026.
- Paper: https://doi.org/10.1371/journal.pcbi.1013714 (PLOS Computational Biology) doi:10.1371/journal.pcbi.1013714
- Page: https://doi.org/10.1371/journal.pcbi.1013714

### Universal dimensions & axes

Dimensions and axes shared by many networks and by cortex.

#### Characterizing Universal Object Representations Across Vision Models — Florian P. Mahner, Johannes Roth, Ka Chun Lam, Michael F. Bonner, Francisco Pereira, Martin N. Hebart (2026)
- Type: Paper · Status: Peer-reviewed · Systems: Vision model, Macaque, Human
- Idea: The dimensions every vision model rediscovers are the meaningful ones, and the brain cares about them too.
- What: Decomposes the object similarity structure of 162 vision models into a small set of non-negative dimensions and counts how often each dimension reappears across models. Universal dimensions are more interpretable and more conceptual than model-specific ones; architecture, objective, training data, size and performance do not explain which dimensions become universal, but models with more universal dimensions better predict macaque IT activity and human similarity judgements.
- How: Symmetric NMF of penultimate-layer similarity on THINGS images; cross-model matching; tests against macaque IT and human similarity judgements.
- Note: Bonner and Hebart labs. The human comparison is behavioural, not neural.
- Paper: https://arxiv.org/abs/2605.13675 (NeurIPS 2026)
- Page: https://neurips.cc/virtual/2026/poster/156019

#### Privileged representational axes in biological and artificial neural networks — Meenakshi Khosla, Sudhanshu Srivastava, Alex H. Williams, Josh H. McDermott, Nancy Kanwisher (2026)
- Type: Paper · Status: Peer-reviewed · Systems: Human, Macaque, Vision model, Speech / audio model
- Idea: Not just the shape of a representation, but which way its axes point, is shared by brains and networks.
- What: Most measures of population codes ignore the native tuning axes of neurons. Developing methods to test axis alignment across brains and deep convolutional networks, the authors find that in both vision and audition, brains and networks consistently favour certain axes, and that the axes of networks trained on natural inputs line up with those of perceptual cortex, so axis-sensitive metrics separate competing models better. Coding schemes with privileged axes can also aid task performance, reduce downstream wiring cost and improve generalisation.
- How: Axis-sensitive versus rotation-invariant comparisons of human fMRI, macaque IT recordings and auditory cortex with vision and audio CNNs, with shuffled and untrained controls.
- Note: The paper Digital Neural Transfer identified as most likely the one Amber remembered; its Discussion links to the Platonic hypothesis, but it does not find one axis shared with LLMs. Nature Human Behaviour is not open access, so no figure here. Kanwisher (MIT) and Khosla (UCSD) groups; see also Marvi et al. 2025.
- Paper: https://doi.org/10.1038/s41562-026-02515-3 (Nature Human Behaviour) doi:10.1038/s41562-026-02515-3
- Page: https://www.nature.com/articles/s41562-026-02515-3

#### Universal dimensions of visual representation — Zirui Chen, Michael F. Bonner (2025)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Vision model
- Idea: What makes a network brain-like is the small core it shares with every other network.
- What: Measures how universal each of hundreds of thousands of representational dimensions is across visual networks with different architectures, tasks and training data, and finds that these diverse networks share a set of latent dimensions for natural images. Compared with human fMRI, the most brain-aligned dimensions are exactly the universal ones, and each network can be reduced to fewer than 10 of its most universal dimensions with little loss in representational similarity to the brain.
- How: Universality score per dimension from cross-network predictability, compared with predictability of human visual cortex fMRI.
- Note: On Amber's list. Bonner lab (Johns Hopkins). Evidence is in human visual cortex and vision networks only.
- Paper: https://doi.org/10.1126/sciadv.adw7697 (Science Advances 11, eadw7697) doi:10.1126/sciadv.adw7697
- Page: https://pmc.ncbi.nlm.nih.gov/articles/PMC12219468/

#### Sparse components distinguish visual pathways & their alignment to neural networks — Ammar I. Marvi, Nancy G. Kanwisher, Meenakshi Khosla (2025)
- Type: Paper · Status: Preprint · Access: Non-invasive · Systems: Human, Vision model
- Idea: Compare brains and models on their natural axes, and the visual streams come apart.
- What: A sparse decomposition of fMRI responses finds components selective for faces, places, bodies, text and food in the ventral stream, for social interactions, implied motion and hand actions in the lateral stream, and less interpretable components in the dorsal stream. The authors introduce Sparse Component Alignment (SCA), an axis-sensitive brain-model measure, and find that standard vision networks align more with the ventral stream than with dorsal or lateral representations.
- How: Sparse component decomposition of high-level visual cortex fMRI; SCA versus population-geometry metrics for DNNs.
- Note: Companion to Khosla et al. 2026 on privileged axes.
- Paper: https://arxiv.org/abs/2510.08858 (arXiv preprint)
- Page: https://arxiv.org/abs/2510.08858

#### High-performing neural network models of visual cortex benefit from high latent dimensionality — Eric Elmoznino, Michael F. Bonner (2024)
- Type: Paper · Status: Peer-reviewed · Systems: Human, Macaque, Vision model
- Idea: Brain-like vision models keep many dimensions open rather than compressing.
- What: Against the view that good models compress images onto low-dimensional subspaces, networks with higher-dimensional image representations generalised better when predicting cortical responses to held-out stimuli, in both monkey electrophysiology and human fMRI. High dimensionality also went with better learning of new categories.
- How: Effective dimensionality of many DNN representations versus encoding performance on monkey and human visual data.
- Note: Bonner lab; a geometric precursor to the universal-dimensions work.
- Paper: https://doi.org/10.1371/journal.pcbi.1011792 (PLOS Computational Biology) doi:10.1371/journal.pcbi.1011792
- Page: https://doi.org/10.1371/journal.pcbi.1011792

#### Universality of representation in biological and artificial neural networks — Eghbal Hosseini, Colton Casto, Noga Zaslavsky, Colin Conwell, Mark Richardson, Evelina Fedorenko (2024)
- Type: Paper · Status: Preprint · Systems: Human, Language model, Vision model
- Idea: Where models agree with each other, they also agree with the brain.
- What: Argues that model-to-brain alignment is a consequence of high-performing networks and brains converging on the same representations. The authors build stimulus sets that systematically raise or lower agreement among models, and show in both language and vision that high- and low-agreement stimuli predictably raise and lower model-to-brain alignment.
- How: Selecting sentences and images by inter-model representational agreement and testing their effect on model-brain alignment.
- Note: Fedorenko lab (MIT). A bioRxiv preprint (PMC author version); check for a later journal version.
- Paper: https://doi.org/10.1101/2024.12.26.629294 (bioRxiv) doi:10.1101/2024.12.26.629294
- Page: https://pmc.ncbi.nlm.nih.gov/articles/PMC11703180/

### Across species

Shared and species-specific structure in humans, monkeys and mice.

#### Evolutionarily conserved neural dynamics across mice, monkeys, and humans — Olivier Codol, Margaux Asclipe, Anton R. Sobinov, Zihao Chen et al. (… Juan A. Gallego, Guillaume Lajoie, Matthew G. Perich) (2026)
- Type: Paper · Status: Preprint · Access: Invasive · Systems: Mouse, Macaque, Human
- Idea: Mouse, monkey and human motor cortex share the same dynamics; only the trajectory shapes differ.
- What: Intracortical recordings from mouse, monkey and human motor cortex during reaching and manipulation show that movement-related neural dynamics are highly conserved across species, while differences in behavioural output are captured in the geometry of neural trajectories. Dynamics across species were more conserved than across brain regions in the same human, or between preparation and execution in the same monkeys.
- How: Comparison of fitted dynamical systems and trajectory geometry across species, regions and task epochs; RNN manipulations.
- Note: bioRxiv preprint with no reuse licence, so no figure. The human data are from intracortical BCI participants. Extends Safaie et al. 2023 (listed under Representation Transfer) across species. A foil for strong convergence: shared dynamics, different geometry.
- Paper: https://doi.org/10.64898/2026.03.06.709637 (bioRxiv) doi:10.64898/2026.03.06.709637
- Video: https://www.youtube.com/watch?v=mwXClvInHDk
- Page: https://doi.org/10.64898/2026.03.06.709637

#### Shared and Distinct High-Dimensional Object Spaces in Human and Macaque Inferotemporal Cortex — Sander van Bree, Martin N. Hebart (2026)
- Type: Paper · Status: Preprint · Systems: Human, Macaque, Vision model
- Idea: Human and monkey IT share a rich object space, with species-specific accents.
- What: Applies multivariate cross-species alignment to large-scale macaque multi-unit recordings and human fMRI for the same 8,640 naturalistic object images. The shared space is rich and high-dimensional, going beyond animacy and shape to many visual and conceptual dimensions, and even includes a shared signature for orthography-related content; contrasting the species reveals systematic differences in living versus artificial categories, conspecific content and visual versus conceptual structure.
- How: Multiset CCA between macaque multi-unit and human fMRI responses to THINGS images; deep network comparison.
- Note: Hebart lab. Preprint; macaque data are invasive, human data non-invasive.
- Paper: https://doi.org/10.64898/2026.05.20.724014 (bioRxiv) doi:10.64898/2026.05.20.724014
- Page: https://www.biorxiv.org/content/10.64898/2026.05.20.724014v1.full

### Metrics & critiques

How similarity is measured, and when it misleads.

#### Revisiting the Platonic Representation Hypothesis: An Aristotelian View — Fabian Gröger, Shuo Wen, Maria Brbić (2026)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model, Language model
- Idea: Calibrate for size, and convergence shrinks to agreeing on who is next to whom.
- What: Shows that common representational similarity metrics are confounded by network scale: making a model deeper or wider can inflate similarity on its own. A permutation-based null calibration turns any metric into a calibrated score with statistical guarantees; after calibration the convergence seen with global spectral measures largely disappears, while local neighbourhood similarity (but not local distances) still agrees across modalities, leading to the Aristotelian Representation Hypothesis: networks converge on shared local neighbourhood relationships.
- How: Permutation null calibration of CKA, mutual k-NN and related metrics across model families.
- Note: The calibration the EEG 'Platonic Brain' paper adapts with a cyclic-shift null. Brbic lab (EPFL).
- Paper: https://proceedings.mlr.press/v306/groger26a.html (ICML 2026 (PMLR 306))
- Page: https://github.com/mlbio-epfl/Aristotelian
- Code: https://github.com/mlbio-epfl/Aristotelian

#### Comparing Neural Network Representations with Bayesian Prior Predictive Distributions — Sezan Oral, Heiko H. Schütt (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Vision model
- Idea: Two representations are similar if linear readouts drawn from a prior would behave alike on them.
- What: BayesCompare compares two networks' representations through the prior predictive distributions of linear readouts from them, using metrics or divergences between probability distributions. On six ImageNet-1k architectures it is tested against RSA, CKA and other measures. Some BayesCompare metrics retrieve the matching layer across five instances of an architecture better than all existing methods, and results stay highly reliable with only 50 input images, where RSA is the least consistent. On agreement with functional similarity (linear probe predictions) it performs like existing methods, while Jaccard distance and unbiased CKA do noticeably better.
- How: Prior predictive distributions of linear readouts compared with distribution metrics and divergences; tested on layer retrieval, gradual change across depth, consistency across image sets and agreement with functional similarity, on six ImageNet-1k architectures.
- Note: Preprint (CC BY 4.0), posted 15 Dec 2026. A new option next to RSA and CKA; the paper also reports where it does not win (agreement with functional similarity).
- Paper: https://arxiv.org/abs/2612.24517 (arXiv preprint)

#### Model-brain comparison using inter-animal transforms — Imran Thobani, Javier Sagastuy-Breña, Aran Nayebi, Jacob S. Prince, Rosa Cao, Daniel L. K. Yamins (2025)
- Type: Paper · Status: Peer-reviewed · Systems: Mouse, Human, Vision model
- Idea: Map a model to a brain only as loosely as you would map one animal to another.
- What: Proposes that a good model-brain comparison should use the Inter-Animal Transform Class: the strictest set of functions needed to map neural responses between subjects in the same brain area. Identified empirically in simulated networks, mice and humans, the class gives accurate predictions while separating different areas, and IATC-guided transforms favour topographic deep networks as models of the visual system.
- How: Empirical estimation of inter-subject transform classes; bidirectional model-brain mapping.
- Note: Published at CCN 2025 (per OpenAlex). Yamins lab (Stanford). No open figure available.
- Paper: https://arxiv.org/abs/2510.02523 (Cognitive Computational Neuroscience (CCN) 2025)
- Video: https://www.youtube.com/watch?v=vT-3kV89Rhk
- Page: https://arxiv.org/abs/2510.02523

#### Getting aligned on representational alignment — Ilia Sucholutsky, Lukas Muttenthaler, Adrian Weller, Andi Peng et al. (33 authors, … Mariya Toneva, Thomas L. Griffiths) (2023)
- Type: Review / perspective · Status: Peer-reviewed · Systems: Human, Vision model, Language model
- Idea: Three fields studying the same question in three vocabularies.
- What: A cross-disciplinary perspective asking how to measure similarity between representations formed by biological and artificial systems, whether similar representations yield similar behaviour, and how one system's representations can be changed to match another's. It surveys work in cognitive science, neuroscience and machine learning and proposes a unifying framework and common language for representational alignment.
- How: Perspective and framework paper.
- Note: Published in TMLR (per OpenAlex). No open figure available.
- Paper: https://arxiv.org/abs/2310.13018 (Transactions on Machine Learning Research)
- Video: https://www.youtube.com/watch?v=lJASP7Ir2po
- Page: https://arxiv.org/abs/2310.13018

#### Generalized Shape Metrics on Neural Representations — Alex H. Williams, Erin Kunz, Simon Kornblith, Scott W. Linderman (2021)
- Type: Paper · Status: Peer-reviewed · Systems: Mouse, Vision model
- Idea: Turn 'how similar are these networks' into a proper distance.
- What: Defines a family of metric spaces for representational dissimilarity, modifies CCA- and CKA-based measures so they satisfy the triangle inequality, and adds a metric that respects convolutional inductive biases. Demonstrated on the Allen Institute Brain Observatory and NAS-Bench-101, the metrics let network representations be embedded and analysed with standard machine learning tools.
- How: Metric-space theory for shape distances; experiments on mouse visual recordings and a neural architecture benchmark.
- Note: Peer-reviewed at NeurIPS 2021. Alex Williams is also an author of the privileged-axes paper.
- Paper: https://arxiv.org/abs/2110.14739 (NeurIPS 2021)
- Page: https://arxiv.org/abs/2110.14739

#### Similarity of Neural Network Representations Revisited — Simon Kornblith, Mohammad Norouzi, Honglak Lee, Geoffrey Hinton (2019)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model
- Idea: The ruler most convergence papers use.
- What: Shows that CCA and any statistic invariant to invertible linear transformations cannot measure meaningful similarity between representations whose dimension exceeds the number of data points. Introduces centered kernel alignment (CKA), which compares representational similarity matrices and reliably identifies corresponding layers in networks trained from different initialisations.
- How: Theory and experiments comparing CCA variants with linear and kernel CKA.
- Note: CKA is the 'global' metric in Huh, Gröger and Waehner; its invariances decide what counts as similar. The video is a talk by the first author.
- Paper: https://proceedings.mlr.press/v97/kornblith19a.html (ICML 2019 (PMLR 97))
- Video: https://www.youtube.com/watch?v=TBjdvjdS2KM
- Page: https://proceedings.mlr.press/v97/kornblith19a.html

#### Representational similarity analysis – connecting the branches of systems neuroscience — Nikolaus Kriegeskorte, Marieke Mur, Peter Bandettini (2008)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Vision model
- Idea: Compare systems by how they relate things, not unit by unit.
- What: Proposes representational similarity analysis (RSA): instead of matching model units to brain channels, compute representational dissimilarity matrices (RDMs) for each system and compare those. RDMs relate brain activity, behaviour and computational models, and also bridge measurement modalities, subjects and species; the paper demonstrates it on fMRI from early visual cortex and the fusiform face area.
- How: RDMs from fMRI patterns compared with model RDMs, with randomisation and bootstrap tests.
- Note: The founding method for comparing brains, species and models. The video is a talk by the first author.
- Paper: https://doi.org/10.3389/neuro.06.004.2008 (Frontiers in Systems Neuroscience) doi:10.3389/neuro.06.004.2008
- Video: https://www.youtube.com/watch?v=_-D4S0x5AFc
- Page: https://doi.org/10.3389/neuro.06.004.2008

## Brain Foundation Models

Large models pre-trained on brain recordings: EEG and fMRI foundation models, spiking population models, universal multimodal brain models and digital twins for in-silico experiments.

### EEG & MEG foundation models

Self-supervised models of scalp and magnetic recordings.

#### MIND-EEG: Scaling EEG Foundation Models with 800k Hours of Heterogeneous Data — Zhige Chen, Zehao Liu, Chengxuan Qin, Rui Yang, Kay Chen Tan, Jibin Wu (2026)
- Type: Model · Status: Preprint · Access: Non-invasive · Systems: Human, Brain model
- Idea: EEG foundation models do scale: more pretraining data and more parameters both improve downstream generalisation.
- What: MIND-EEG is a topography-aware EEG foundation model pretrained on about 800,000 hours of heterogeneous EEG from 353 datasets, which the authors call the largest reported multi-domain pretraining corpus for a general-purpose EEG model. Across 20 downstream datasets and 20 comparison models it scores highest in both cross-subject and within-subject evaluation. Growing the pretraining data from 56k to 800k hours adds 3.5% cross-subject balanced accuracy, and growing the model from 18M to 108M parameters adds 5.1%.
- How: A topography-aware model pretrained on about 800,000 hours of EEG from 353 datasets; scaling experiments vary the data (56k to 800k hours) and the parameters (18M to 108M); evaluation on 20 downstream datasets.
- Note: Preprint posted 15 Dec 2026. The abstract promises code and pretrained checkpoints at mind.eeg.fm. arXiv default licence, so no paper figure: the image is from the project page.
- Paper: https://arxiv.org/abs/2612.24072 (arXiv preprint)
- Page: https://mind.eeg.fm

#### Subject Identity as a Shortcut: Rethinking Self-Supervised Pretraining for EEG Foundation Models — Ziyuan Zhang, Xu Zhang, Yang Zheng, … Jimin Liang (2026)
- Type: Paper · Status: Preprint · Access: Non-invasive · Systems: Brain model, Human
- Idea: EEG foundation models may be learning who you are rather than what you are doing.
- What: An audit of five released EEG foundation models on five standard BCI benchmarks. Pretraining strengthened information about who the subject is without a comparable gain in information about the task, which the authors call a subject identity shortcut. Linear probes on the frozen models matched or outperformed fully trained EEG baselines at identifying people across sessions, and the fixes tried reduced the shortcut without reliable gains on the task.
- How: Linear probing, variance decomposition, t-SNE and representational similarity analysis, plus masked and contrastive models pretrained to isolate the cause.
- Note: Also a privacy finding: the same representations work as a biometric. arXiv default licence, so no figure is shown.
- Paper: https://arxiv.org/abs/2612.32939 (arXiv preprint)
- Page: https://arxiv.org/abs/2612.32939

#### An EEG foundation model trained on 250,000 hours of clinical recordings from a single epilepsy center — Maximilian Kalcher, Mario Tachikawa, Murezi Capaul, … Tena Dubcek (2026)
- Type: Paper · Status: Preprint · Access: Non-invasive · Systems: Human, Brain model
- Idea: A generic vision model and one hospital's archive can rival EEG-specific designs.
- What: EPI-250K is a generic hierarchical vision transformer pretrained on about 250,000 hours of clinical EEG from 8,352 patients at one epilepsy center; EPI-300K adds 50,000 hours of generated paroxysmal EEG. Tested frozen on 21 public tasks, both edged past the strongest comparator, REVE, in mean balanced accuracy (0.531 and 0.533 vs 0.528). EPI-250K kept 93% of full-montage accuracy with a single electrode, and both models encoded less patient identity than REVE (0.59 and 0.62 vs 0.92).
- How: Joint-embedding prediction on EEG reduced to six regional averages, each located by scalp coordinates; frozen evaluation against five open models.
- Note: The margin over REVE is small. Generated data helped seizure discrimination only as much as oversampling the real events did.
- Paper: https://arxiv.org/abs/2612.38557 (arXiv preprint)
- Page: https://arxiv.org/abs/2612.38557

#### Session Identity Is Not Longitudinal Identity: Auditing and Calibrating EEG Foundation Models Across Years — Nishant Bhargava (2026)
- Type: Paper · Status: Preprint · Access: Non-invasive · Systems: Human, Brain model
- Idea: Much of a 'brain fingerprint' is the cap and the day, but enough of the person remains to find them years later.
- What: EEG foundation models can recognise a person almost perfectly, but is that the person or the recording session? Four models were tested on 307 adults recorded again one month to five years later. For Meta's Universal Brain Model the error rate rose from 0.3% within one recording to 12.2% after five years; removing day-to-day variation learned from other people and adding a classical measure brought it down to 3.7%.
- How: Frozen embeddings compared within a recording, on the same day and across visits in three public datasets.
- Note: Single-author preprint. For privacy it cuts both ways: weaker than claimed, yet still identifying after five years.
- Paper: https://arxiv.org/abs/2612.43278 (arXiv preprint)
- Page: https://arxiv.org/abs/2612.43278

#### EEG-FilterCheck: Sub-Hertz and Phase-Response Shortcuts Hijack Modern EEG Foundation Models — F. Shah, D. Karnani (2026)
- Type: Paper · Status: Preprint · Access: Non-invasive · Systems: Human, Brain model
- Idea: More hours of EEG do not stop a model from reading the filter instead of the brain.
- What: EEG labs filter their signals slightly differently, and foundation models can latch on to that. Tested on 73 people across five datasets, eight open models mistook sub-hertz filter differences for the thing they were meant to decode, including models pretrained on up to 800,000 hours. High-quality sleep recordings barely showed the problem. Varying the filter at random during fine-tuning shrank the gap for some models.
- How: Filter cutoff or phase deliberately tied to the label in training, then reversed at test, for eight models and simple baselines.
- Note: Read with 'Subject Identity as a Shortcut' and the session-identity audit in this catalogue.
- Paper: https://www.biorxiv.org/content/10.64898/2026.12.26.776872v1 (bioRxiv (preprint)) doi:10.64898/2026.12.26.776872
- Page: https://www.biorxiv.org/content/10.64898/2026.12.26.776872v1

#### BrainOmni: A Brain Foundation Model for Unified EEG and MEG Signals — Qinfan Xiao, Ziyun Cui, Chi Zhang, Siqi Chen, et al. (2025)
- Type: Model · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Brain model
- Idea: Electric and magnetic views of the same currents, one tokenizer.
- What: BrainOmni is presented as the first foundation model across both EEG and MEG. Its BrainTokenizer quantises spatiotemporal activity into discrete codes with a sensor encoder that knows each sensor's layout, orientation and type; it was pre-trained on 1,997 hours of EEG and 656 hours of MEG, generalises to unseen devices, and joint EEG–MEG training improved both modalities.
- How: Sensor-aware discrete tokenizer, then self-supervised pre-training on pooled public EEG and MEG.
- Paper: https://arxiv.org/abs/2505.18185 (NeurIPS 2025)

#### REVE: A Foundation Model for EEG -- Adapting to Any Setup with Large-Scale Pretraining on 25,000 Subjects — Yassine El Ouahidi, Jonathan Lys, Philipp Thölke, Nicolas Farrugia, et al. (2025)
- Type: Model · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Brain model
- Idea: Encode where each electrode sits, and any headset becomes readable.
- What: REVE adds a 4D positional encoding so one model can take EEG of any length and any electrode arrangement. It was pre-trained with masked autoencoding on over 60,000 hours of EEG from 92 datasets and 25,000 subjects, and reached state-of-the-art results on 10 downstream tasks including motor imagery, seizure detection, sleep staging, cognitive load and emotion.
- How: Masked autoencoder with 4D (x, y, z, time) positional encoding; linear probing and fine-tuning on 10 tasks.
- Paper: https://arxiv.org/abs/2510.21585 (NeurIPS 2025) doi:10.52202/085713-0760
- Page: https://brain-bzh.github.io/reve/

#### BrainWave: A Brain Signal Foundation Model for Clinical Applications — Zhizhang Yuan, Fanqi Shen, Meng Li, Yuguo Yu, et al. (2024)
- Type: Model · Status: Preprint · Access: Non-invasive · Systems: Human, Brain model
- Idea: One model for scalp and intracranial EEG, aimed at the clinic.
- What: BrainWave is presented as the first foundation model for both invasive and non-invasive electrical brain recordings, pre-trained on more than 40,000 hours (13.79 TB) of data from about 16,000 individuals. The authors report state-of-the-art diagnosis of neurological disorders, zero-shot transfer across recording conditions and diseases, and few-shot classification without fine-tuning.
- How: Masked modelling on pooled scalp and intracranial EEG; evaluated on clinical diagnosis tasks.
- Note: Mixes invasive and non-invasive data; no project image found, so the card is typographic.
- Paper: https://arxiv.org/abs/2402.10251 (arXiv preprint)

#### Large Brain Model for Learning Generic Representations with Tremendous EEG Data in BCI — Wei-Bang Jiang, Li-Ming Zhao, Bao-Liang Lu (2024)
- Type: Model · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Brain model
- Idea: Treat EEG like language: tokenize it, mask it, predict it.
- What: LaBraM cuts EEG from any electrode montage into channel patches, learns a vector-quantised neural tokenizer by predicting the neural spectrum, then pre-trains a Transformer to predict the codes of masked patches. It was pre-trained on about 2,500 hours of EEG from around 20 datasets and beat the compared methods on abnormality detection, event-type classification, emotion recognition and gait prediction.
- How: Channel-patch tokenization, VQ neural tokenizer, masked code prediction with a Transformer.
- Paper: https://arxiv.org/abs/2405.18765 (ICLR 2024)
- Page: https://github.com/935963004/LaBraM
- Code: https://github.com/935963004/LaBraM

#### CBraMod: A Criss-Cross Brain Foundation Model for EEG Decoding — Jiquan Wang, Sha Zhao, Zhiling Luo, Yangxuan Zhou, et al. (2024)
- Type: Model · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Brain model
- Idea: Space and time in EEG are different; attend to them separately.
- What: CBraMod models the spatial and temporal structure of EEG separately with two parallel 'criss-cross' attention streams and uses an asymmetric conditional positional encoding so it adapts to different electrode formats. Pre-trained by masked patch reconstruction on a very large EEG corpus, it was evaluated on up to 10 downstream BCI tasks across 12 public datasets.
- How: Criss-cross Transformer with parallel spatial and temporal attention, masked EEG reconstruction pre-training.
- Paper: https://arxiv.org/abs/2412.07236 (ICLR 2025)
- Page: https://github.com/wjq-learning/CBraMod
- Code: https://github.com/wjq-learning/CBraMod

#### BrainBERT: Self-supervised representation learning for intracranial recordings — Christopher Wang, Vighnesh Subramaniam, Adam Uri Yaari, Gabriel Kreiman, et al. (2023)
- Type: Model · Status: Peer-reviewed · Access: Invasive · Systems: Human, Brain model
- Idea: A BERT for the inside of the skull: pre-train once, decode many things.
- What: BrainBERT is a Transformer pre-trained without labels on a large corpus of intracranial recordings, using super-resolution spectrograms and audio-style masking. It decodes with higher accuracy from less labelled data, generalises to new subjects with electrodes in new positions, and the authors use it to compare the intrinsic dimensionality of computation across brain areas.
- How: Masked spectrogram pre-training on unannotated intracranial (sEEG) data, then fine-tuning for decoding.
- Note: Intracranial recordings from epilepsy patients; the 'EEG & MEG' sub-field is used here for electrophysiology in general.
- Paper: https://arxiv.org/abs/2302.14367 (ICLR 2023)
- Page: https://github.com/czlwang/BrainBERT
- Code: https://github.com/czlwang/BrainBERT

#### BIOT: Cross-data Biosignal Learning in the Wild — Chaoqi Yang, M. Brandon Westover, Jimeng Sun (2023)
- Type: Model · Status: Preprint · Access: Non-invasive · Systems: Human, Brain model
- Idea: Make every recording, whatever its channels, read like a sentence.
- What: BIOT turns biosignals with mismatched channels, different lengths and missing values into uniform 'biosignal sentences' by tokenising each channel into fixed-length segments with channel and relative position embeddings. On CHB-MIT seizure detection the plain model gains 3% balanced accuracy over baselines, and pre-training on other data sources adds up to 4% more.
- How: Per-channel segment tokens flattened into one sequence for a Transformer; evaluated on EEG, ECG and activity signals.
- Paper: https://arxiv.org/abs/2305.10351 (arXiv preprint)

### fMRI foundation models

Pre-trained models of whole-brain BOLD dynamics.

#### Towards a general-purpose foundation model for fMRI analysis — Cheng Wang, Yu Jiang, Zhihao Peng, Chenxin Li, … et al. (2025)
- Type: Model · Status: Preprint · Access: Non-invasive · Systems: Human, Brain model
- Idea: Scale fMRI pre-training to 50,000 people and drop the preprocessing pipeline.
- What: NeuroSTORM learns from raw 4D fMRI volumes and was pre-trained on 28.65 million fMRI frames from over 50,000 subjects aged 5 to 100 across many centres. It outperformed existing methods on five downstream tasks (demographic and phenotype prediction, diagnosis, re-identification, state classification) and gave the best diagnosis on two multi-hospital cohorts with 17 diagnoses.
- How: Spatiotemporal model on 4D volumes with lightweight task adaptation.
- Paper: https://arxiv.org/abs/2506.11167 (arXiv preprint)

#### Brain Harmony: A Multimodal Foundation Model Unifying Morphology and Function into 1D Tokens — Zijian Dong, Ruilin Li, Joanna Su Xian Chong, Niousha Dehestani, et al. (2025)
- Type: Model · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Brain model
- Idea: Function follows structure, so encode both into one latent brain.
- What: BrainHarmonix compresses brain structure (T1 MRI) and function (fMRI time series) into one compact set of continuous 1D tokens. It was pre-trained on 64,594 T1-weighted volumes and 70,933 fMRI time series, handles fMRI with different repetition times, and outperformed earlier approaches on neurodevelopmental and neurodegenerative disorder classification and cognition prediction.
- How: Separate structural and functional encoders aligned geometrically, then fused through shared 'brain hub' tokens.
- Paper: https://arxiv.org/abs/2509.24693 (NeurIPS 2025)

#### BrainLM: A foundation model for brain activity recordings — Josue Ortega Caro, Antonio Henrique de Oliveira Fonseca, Syed Rizvi, Matteo Rosati, … David van Dijk (2024)
- Type: Model · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Brain model
- Idea: A language model whose words are moments of whole-brain BOLD.
- What: BrainLM is a masked-prediction model of brain activity dynamics trained on 6,700 hours of fMRI. Fine-tuned, it predicts clinical variables such as age, anxiety and PTSD and forecasts future brain states, generalising to cohorts it never saw; zero-shot, it recovers intrinsic functional networks from raw fMRI without network labels.
- How: Masked autoencoding of parcellated fMRI time series, then fine-tuning and zero-shot analyses.
- Paper: https://proceedings.iclr.cc/paper_files/paper/2024/hash/029ce70401321de3808b3ac39e1ab167-Abstract-Conference.html (ICLR 2024)
- Page: https://github.com/vandijklab/BrainLM
- Code: https://github.com/vandijklab/BrainLM

#### Brain-JEPA: Brain Dynamics Foundation Model with Gradient Positioning and Spatiotemporal Masking — Zijian Dong, Ruilin Li, Yilei Wu, Thuan Tinh Nguyen, et al. (2024)
- Type: Model · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Brain model
- Idea: Predict the meaning of the missing brain, not its pixels.
- What: Brain-JEPA applies the Joint-Embedding Predictive Architecture to fMRI: it predicts the representations of masked brain regions and time windows rather than raw signal. Two ideas make this work, Brain Gradient Positioning (a functional coordinate system for brain parcels) and spatiotemporal masking; the model reached state-of-the-art demographic prediction, disease diagnosis/prognosis and trait prediction, and generalised across ethnic groups better than earlier brain models.
- How: JEPA-style latent prediction on fMRI with gradient-based positional encoding and spatiotemporal masking; fine-tuning and linear probing.
- Note: NeurIPS 2024 spotlight.
- Paper: https://proceedings.neurips.cc/paper_files/paper/2024/hash/9c3828adf1500f5de3c56f6550dfe43c-Abstract-Conference.html (NeurIPS 2024)
- Page: https://github.com/Eric-LRL/Brain-JEPA
- Code: https://github.com/Eric-LRL/Brain-JEPA

#### SwiFT: Swin 4D fMRI Transformer — Peter Yongho Kim, Junbeom Kwon, Sunghwan Joo, Sangyoon Bae, et al. (2023)
- Type: Model · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Brain model
- Idea: Skip the parcellation: let attention read the raw 4D scan.
- What: SwiFT learns directly from 4D fMRI volumes, without hand-crafted features, using 4D windowed self-attention. Trained on HCP, ABCD and UK Biobank resting-state data, it predicted sex, age and cognitive intelligence better than prior models, and contrastive self-supervised pre-training further improved downstream performance.
- How: Swin Transformer extended to 4D windows over fMRI volumes; contrastive pre-training; integrated-gradient attribution.
- Paper: https://arxiv.org/abs/2307.05916 (NeurIPS 2023)

### Spiking & population models

Models trained across many animals, sessions and brain areas of single-neuron data.

#### Pretraining on 50,000 Hours of Unlabeled Brain Data — Neuralink (2026)
- Type: Model · Access: Invasive · Systems: Human, Brain model
- Idea: Thousands of hours of everyday, unlabeled implant recordings can pretrain an encoder that makes decoders more accurate and far longer-lived.
- What: Neuralink describes self-supervised encoders pretrained on the unlabeled recordings its trial participants have streamed, more than 50,000 hours in total; the first participant alone has over 9,000 hours, or 22.4 billion spikes. Each participant-specific encoder uses a Mamba backbone and a Perceiver-based input that treats spikes as tokens, and is trained by spatially masked auto-Poisson regression: half the channels predict the other half. The company reports that six participants reached personal records, three passed its previous record of 10.39 bits per second and one reached 11.32 BPS, and that some decoders stayed usable for over three weeks without recalibration.
- How: Participant-specific encoders with a Mamba backbone and a Perceiver-based input that treats spikes as tokens, trained by spatially masked auto-Poisson regression; decoders are then fitted on the embeddings.
- Note: Company engineering post of 1 Oct 2026; all numbers are self-reported and not peer-reviewed. Models are still per participant: the post says decoders built from multi-participant models are not yet better in online use, though a model trained only on P9's data transferred to P2 with 99% of the weights frozen.
- Page: https://neuralink.com/updates/pretraining-on-50000-hours/

#### Gradient-Free Cross-Subject Generalization in Intracortical Motor Decoding — Tommaso Boccato, Michał Olak, Margarida Sousa, … Matteo Ferrante (2026)
- Type: Paper · Status: Preprint · Access: Invasive · Systems: Macaque, Brain model
- Idea: Tell the decoder what the movement was, and it works out what each electrode means.
- What: CACO decodes movement from a new subject's implanted electrodes after a handful of labelled calibration trials, without any gradient training. It learns what each channel contributes by looking at the calibration activity together with the movement labels. Across five non-human-primate datasets it generalised to unseen subjects where the earlier decoders POYO and SPINT failed.
- How: Cross-attention decoder building on SPINT, with a channel encoder conditioned on calibration labels.
- Note: Generalisation to unseen tasks is only an early sign, by the authors' own account.
- Paper: https://arxiv.org/abs/2612.43560 (arXiv preprint)
- Page: https://arxiv.org/abs/2612.43560

#### Multi-session, multi-task neural decoding from distinct cell-types and brain regions — Mehdi Azabou, Krystal Xuejing Pan, Vinam Arora, Ian Jarratt Knight, Eva L. Dyer, Blake Aaron Richards (2025)
- Type: Model · Status: Peer-reviewed · Access: In silico · Systems: Mouse, Brain model
- Idea: One decoder that reads many cell types, many areas, many tasks.
- What: POYO+ extends POYO to calcium imaging time series, to recordings spanning several brain areas and cell types, and to a multi-task decoder for regression, classification and segmentation. Trained on the Allen Institute's Brain Observatory two-photon dataset, covering over 100,000 neurons in 6 areas of the mouse brain.
- How: POYO architecture with value projection for regular time series and a multi-task output decoder.
- Paper: https://openreview.net/forum?id=IuU0wcO0mo (ICLR 2025)
- Page: https://poyo-plus.github.io/

#### The Neural Pile: 476 billion tokens of broad-coverage spiking neural activity data — Emin Orhan, Feiyi Wang (2025)
- Type: Dataset · Status: Preprint · Access: In silico · Systems: Macaque, Mouse, Rat, Brain model
- Idea: A Pile for neuroscience: enough spikes to train an LLM-sized model.
- What: The Neural Pile is a curated collection of spiking activity from primates and rodents: 34B uncompressed tokens from primates and 441B from rodents. It ships with a held-out test split as a neural-prediction benchmark and baseline 8B-parameter models with a 131k-token context pre-trained on the data.
- How: Aggregation and tokenisation of public spiking datasets; next-token baselines.
- Note: NeurIPS 2025 workshop paper (Foundation Models for the Brain and Body).
- Paper: https://neurips.cc/virtual/2025/132685 (NeurIPS 2025 Workshop: Foundation Models for the Brain and Body)
- Data: https://huggingface.co/datasets/eminorhan/neural-pile-primate

#### A Generalist Intracortical Motor Decoder — Joel Ye, Fabio Rizzoglio, Adam Smoulder, Hongwei Mao, … Robert Gaunt (2025)
- Type: Model · Status: Preprint · Access: Invasive · Systems: Human, Macaque, Brain model
- Idea: A motor foundation model, and an honest account of where scaling stalls.
- What: NDT3 is an autoregressive Transformer pre-trained on 2,000 hours of intracortical spiking paired with diverse motor covariates from over 30 monkeys and humans. It improved decoding on 8 downstream tasks and generalised across a variety of neural distribution shifts, but the authors also report that scaling alone seems unlikely to overcome sensor variability and stereotyped outputs in neural datasets.
- How: Autoregressive pre-training on spikes and behaviour across monkeys and human iBCI participants; scaling analysis.
- Note: Preprint; includes data from human iBCI participants.
- Paper: https://doi.org/10.1101/2025.02.02.634313 (bioRxiv) doi:10.1101/2025.02.02.634313
- Page: https://github.com/joel99/ndt3
- Code: https://github.com/joel99/ndt3

#### Neural Encoding and Decoding at Scale — Yizi Zhang, Yanchen Wang, Mehdi Azabou, Alexandre Andre, … et al. (2025)
- Type: Model · Status: Preprint · Access: In silico · Systems: Mouse, Brain model
- Idea: One model that translates both ways between neurons and behaviour.
- What: NEDS is a multimodal, multi-task model that does neural encoding (behaviour → activity) and decoding (activity → behaviour) at once, using a masking scheme that alternates between neural, behavioural, within-modality and cross-modality masks. Pre-trained on the International Brain Laboratory repeated-site data from 83 animals doing the same visual decision task, it reached state-of-the-art encoding and decoding when fine-tuned on new animals, and its embeddings predicted each recording's brain region without being trained to.
- How: Multi-task masking across neural and behavioural modalities on IBL Neuropixels data; fine-tuning on held-out animals.
- Note: Follow-up to the 'universal translator' MtM model (zhang-2024-universal-translator).
- Paper: https://arxiv.org/abs/2504.08201 (arXiv preprint)

#### Towards a "universal translator" for neural dynamics at single-cell, single-spike resolution — Yizi Zhang, Yanchen Wang, Donato Jimenez-Beneto, Zixuan Wang, … et al. (2024)
- Type: Model · Status: Preprint · Access: In silico · Systems: Mouse, Brain model
- Idea: Mask neurons, time and regions in turn, and the model learns to translate between them.
- What: This multi-task-masking (MtM) approach alternately masks and reconstructs activity across time steps, neurons and brain regions to build a foundation model for spiking data across areas. Tested on the International Brain Laboratory repeated-site Neuropixels data from 48 animals and sessions, it improved single-neuron and region-level prediction, forward prediction and behaviour decoding, and training on multiple animals improved generalisation to unseen animals.
- How: Self-supervised multi-task masking on IBL Neuropixels recordings, compared with NDT-style baselines.
- Paper: https://arxiv.org/abs/2407.14668 (arXiv preprint)
- Page: https://ibl-mtm.github.io/

#### Neural Data Transformer 2: Multi-context Pretraining for Neural Spiking Activity — Joel Ye, Jennifer L. Collinger, Leila Wehbe, Robert Gaunt (2023)
- Type: Model · Status: Preprint · Access: Invasive · Systems: Human, Macaque, Brain model
- Idea: Pool every session and subject, and let pre-training absorb the drift.
- What: NDT2 is a spatiotemporal Transformer for intracortical spiking that is pre-trained across sessions, subjects and tasks of motor BCI datasets despite the context-dependent shifts that usually prevent pooling. Pre-training lets it adapt quickly to new contexts in downstream decoding, a step towards pretrained networks for iBCI control.
- How: Multi-context masked pre-training over monkey and human motor BCI datasets, then decoding fine-tuning.
- Paper: https://doi.org/10.1101/2023.09.18.558113 (bioRxiv) doi:10.1101/2023.09.18.558113
- Page: https://github.com/joel99/context_general_bci
- Code: https://github.com/joel99/context_general_bci

#### A Unified, Scalable Framework for Neural Population Decoding — Mehdi Azabou, Vinam Arora, Venkataramana Ganesh, Ximeng Mao, et al. (2023)
- Type: Model · Status: Peer-reviewed · Access: In silico · Systems: Macaque, Brain model
- Idea: Make each spike a token, and neurons stop needing fixed identities.
- What: POYO tokenises individual spikes and uses cross-attention with a PerceiverIO backbone to build a latent tokenisation of population activity, so recordings with different neurons can share one model. The pre-trained model covers seven nonhuman primates, 158 sessions, over 27,373 neural units and over 100 hours of recordings, and adapts few-shot to new sessions with unknown neuron correspondence.
- How: Spike tokenization, PerceiverIO latent bottleneck, multi-session pre-training, few-shot unit-embedding adaptation.
- Paper: https://proceedings.neurips.cc/paper_files/paper/2023/hash/8ca113d122584f12a6727341aaf58887-Abstract-Conference.html (NeurIPS 2023)
- Page: https://poyo-brain.github.io/

#### Neuroformer: Multimodal and Multitask Generative Pretraining for Brain Data — Antonis Antoniades, Yiyi Yu, Joseph Canzano, William Wang, Spencer LaVere Smith (2023)
- Type: Model · Status: Preprint · Access: In silico · Systems: Mouse, Brain model
- Idea: Generate the next spike, and circuit structure falls out.
- What: Neuroformer recasts cellular-resolution spiking data as autoregressive spatiotemporal generation with a multimodal, multitask GPT-style model. On simulated circuits it predicted activity and inferred the underlying connectivity including its direction; pre-trained on mouse visual cortex data, it predicted the animal's behaviour after only few-shot fine-tuning.
- How: Autoregressive Transformer over spike tokens plus stimulus and behaviour modalities; ablations of joint training.
- Paper: https://arxiv.org/abs/2311.00136 (arXiv preprint)

#### Representation learning for neural population activity with Neural Data Transformers — Joel Ye, Chethan Pandarinath (2021)
- Type: Model · Status: Preprint · Access: In silico · Systems: Macaque, Brain model
- Idea: Population dynamics without recurrence: the Transformer enters spike modelling.
- What: The Neural Data Transformer (NDT) models neural population spiking without recurrence. On synthetic dynamical systems and monkey motor cortex during reaching it matched state-of-the-art recurrent models, while its 3.9 ms inference was more than 6 times faster than recurrent baselines, within the loop time of real-time BCIs.
- How: Masked Transformer on binned spike counts, compared with LFADS-style RNNs.
- Note: The ancestor of NDT2 and NDT3.
- Paper: https://arxiv.org/abs/2108.01210 (arXiv preprint)

### Universal & multimodal brain models

One model for many modalities, tasks and subjects: TRIBE, the Universal Brain Model and kin.

#### A foundation model of vision, audition, and language for in-silico neuroscience — Stéphane d'Ascoli, Jérémy Rapin, Yohann Benchetrit, Teon Brooks, … Jean-Rémi King (2026)
- Type: Model · Status: Preprint · Access: Non-invasive · Systems: Human, Multimodal model, Brain model
- Idea: A brain you can run experiments on before you scan anyone.
- What: TRIBE v2 is a tri-modal (video, audio, language) foundation model that predicts human brain activity, trained on a unified dataset of over 1,000 hours of fMRI from 720 subjects. It predicts high-resolution responses to new stimuli, tasks and subjects with several-fold gains over linear encoding models, recovers classic results when run on seminal visual and neuro-linguistic paradigms in silico, and its latent features map the topography of multisensory integration.
- How: Pretrained video, audio and language encoders feeding a Transformer that maps onto the cortical surface; in-silico replication of classic paradigms.
- Note: Meta FAIR, released 26 March 2026 with code, weights (CC BY-NC 4.0) and an interactive demo; arXiv version posted 5 May 2026.
- Paper: https://ai.meta.com/research/publications/a-foundation-model-of-vision-audition-and-language-for-in-silico-neuroscience/ (Meta FAIR / arXiv preprint)
- Page: https://ai.meta.com/research/publications/a-foundation-model-of-vision-audition-and-language-for-in-silico-neuroscience/
- Demo: https://aidemos.atmeta.com/tribev2/
- Code: https://github.com/facebookresearch/tribev2
- Data: https://huggingface.co/facebook/tribev2

#### Universal Brain Model: a unified architecture to scale with human brain activity — Hubert Banville, Stéphane d'Ascoli, Simon Dahan, Julien Gadonneix, … Jean-Rémi King (2026)
- Type: Model · Status: Preprint · Access: Non-invasive · Systems: Human, Brain model
- Idea: One encoder for every way we record the human brain.
- What: Universal Brain Model is presented as the first foundation model to unify five human recording modalities (EEG, MEG, intracranial EEG, fMRI and fNIRS), trained on more than 100,000 hours of recordings from over 35,000 individuals with self-supervised and supervised objectives. Compared with 60 models on NeuralBench (74 tasks across the five devices), it had the highest overall score on every device and was top-3 on 73% of task–device pairs, and performance grew regularly with model size and compute.
- How: Device-specific tokenizers feed one shared Transformer encoder, pre-trained by masked reconstruction and stimulus-embedding prediction, evaluated on the NeuralBench suite.
- Note: Meta FAIR preprint (9 Dec 2026). Human data only: no animal recordings or single-neuron spiking. Code is MIT; released weights (CC BY-NC 4.0) are smaller versions trained on a subset of studies. This is what Amber calls the 'universal brain model'.
- Paper: https://github.com/facebookresearch/universal-brain/blob/main/paper/universal_brain_model.pdf (Meta FAIR preprint)
- Page: https://github.com/facebookresearch/universal-brain
- Demo: https://aidemos.atmeta.com/universal-brain/
- Code: https://github.com/facebookresearch/universal-brain
- Data: https://huggingface.co/facebook/universal-brain-base

#### Calibrating a brain foundation model to individual viewers — Raphael Hauser, Emre Kavak, Young-Eun Lee, Manish Saggar (2026)
- Type: Paper · Status: Preprint · Access: Non-invasive · Systems: Human, Brain model
- Idea: Personalising a brain model helps nearly everyone, but only a little; the shared response still holds most of the unexplained signal.
- What: How much does a brain foundation model gain from knowing the individual? On top of the frozen TRIBE v2 model, a small participant-specific ridge correction improved predicted cortical responses to movies in 169 of 174 HCP viewers and 77 of 79 Spacetop viewers. The gains were small (mean 0.0064 and 0.0061), and simply averaging other viewers' responses to the same movie did better by roughly an order of magnitude more than calibration did.
- How: Zero-shot, shared readout, ridge personalisation and fine-tuning compared on frozen TRIBE v2 features with held-out movies.
- Note: Builds on dascoli-2026-tribe-v2.
- Paper: https://doi.org/10.64898/2026.12.10.772790 (bioRxiv preprint) doi:10.64898/2026.12.10.772790
- Page: https://www.biorxiv.org/content/10.64898/2026.12.10.772790v1

#### A generalisable foundation model of human electrophysiology with a shared cortical representation — Qinfan Xiao, Zheqi Yuan, Jimin Zhuang, … Chao Zhang (2026)
- Type: Paper · Status: Preprint · Systems: Human, Brain model
- Idea: Three ways of listening to the cortex, one latent space, with no anatomy required.
- What: BrainOmni2 is a self-supervised foundation model for human electrophysiology, pretrained on over 35,000 hours of EEG, MEG and intracranial EEG from 33,611 participants. Without individual anatomy or forward models, it learns a shared latent representation consistent with known cortical organisation. The authors report that it matches or outperforms specialist and foundation models across decoding tasks, and keeps its advantage with little training data or few channels.
- How: Query-based spatial attention maps each device's sensors to a shared set of latent queries, trained by self-supervision on pooled recordings.
- Note: Successor to xiao-2025-brainomni, which covered EEG and MEG only. Pools non-invasive and invasive recordings. Compare banville-2026-universal-brain-model.
- Paper: https://arxiv.org/abs/2612.34320 (arXiv preprint)
- Page: https://arxiv.org/abs/2612.34320

#### Compact Spatiotemporal Representations via Summary Tokens for Human Intracranial Recordings — Mohammad Hosseini, Enes Burak Bilgin, Eray Erturk, Alireza Habibzadeh, et al. (2026)
- Type: Paper · Status: Preprint · Access: Invasive · Systems: Human, Brain model
- Idea: Squeeze every electrode through a few summary tokens, and the model transfers between brains.
- What: MATCHA is a foundation model for recordings from electrodes inside the skull, where every patient has a different electrode layout. It learns two kinds of summary tokens, one condensing each channel over time and one condensing all channels at each moment, and must rebuild masked signal through them. On the Du-IN speech dataset it beat the Du-IN model in all 12 participants, and the bottleneck helped in 11 of 12.
- How: Factorised masked autoencoder with an information bottleneck, pretrained on about 29 hours of Brain Treebank sEEG.
- Note: From the Shanechi lab. Pretraining data come from 10 paediatric epilepsy patients watching films.
- Paper: https://arxiv.org/abs/2612.39699 (arXiv preprint)
- Page: https://arxiv.org/abs/2612.39699

#### TRIBE: TRImodal Brain Encoder for whole-brain fMRI response prediction — Stéphane d'Ascoli, Jérémy Rapin, Yohann Benchetrit, Hubert Banville, Jean-Rémi King (2025)
- Type: Model · Status: Preprint · Access: Non-invasive · Systems: Human, Multimodal model, Brain model
- Idea: Feed the brain model what the brain gets: picture, sound and words together.
- What: TRIBE is a network trained to predict brain responses to stimuli across modalities, cortical areas and individuals: it combines pretrained text, audio and video foundation models and a Transformer over time to predict fMRI responses to videos. It won first place in the Algonauts 2025 brain encoding competition by a significant margin; ablations show unimodal models predict their own sensory networks but the multimodal model wins in high-level associative cortex.
- How: Frozen video, audio and text encoders, a temporal Transformer and subject-specific outputs, trained on the Algonauts 2025 movie fMRI.
- Note: Winner of Algonauts 2025; the predecessor of TRIBE v2.
- Paper: https://arxiv.org/abs/2507.22229 (arXiv preprint)
- Page: https://github.com/facebookresearch/algonauts-2025
- Code: https://github.com/facebookresearch/algonauts-2025

#### The Algonauts Project 2025 Challenge: How the Human Brain Makes Sense of Multimodal Movies — Alessandro T. Gifford, Domenic Bersch, Marie St-Laurent, Basile Pinsard, … et al. (2024)
- Type: Dataset · Status: Preprint · Access: Non-invasive · Systems: Human, Multimodal model
- Idea: A public race to predict the brain watching movies.
- What: The 2025 Algonauts challenge, run with the Courtois Project on Neuronal Modelling (CNeuroMod), asked teams to build multimodal brain encoding models that generalise beyond their training distribution, trained on the largest dataset of fMRI responses to movie watching available at the time. A public leaderboard gave directly comparable results, and the winning models were presented at CCN 2025.
- How: Shared CNeuroMod movie fMRI, held-out out-of-distribution test films, automatic leaderboard.
- Note: TRIBE (Meta FAIR) won this challenge.
- Paper: https://arxiv.org/abs/2501.00504 (arXiv preprint)
- Video: https://www.youtube.com/watch?v=KvLDpsIO2eg
- Page: https://algonautsproject.com/

### Digital twins & in-silico neuroscience

Models accurate enough to run experiments on instead of animals or people.

#### How Human is an AI Model of the Brain? In Silico Cortical Dynamics Selectively Converge with In Vivo EEG During Naturalistic Viewing — R. D. Torrence, S. B. Barnett (2026)
- Type: Paper · Status: Preprint · Access: Non-invasive · Systems: Human, Brain model
- Idea: A simulated brain passes the EEG test for motion, but not clearly for sound.
- What: Meta's TRIBE v2 predicts fMRI responses to films. This study asks whether its simulated brain also lines up with real EEG, recorded from 40 and 29 people watching movie trailers. The clearest match was for visual motion, linked to occipital beta rhythms in 17 of 18 trailers. Results for sound and speech were mixed or null.
- How: Stimulus features, TRIBE predictions and EEG aligned over 2,152 one-second windows in two studies.
- Note: The authors do not claim that the simulated and recorded signals are equivalent. The licence does not allow adapted figures, so no image.
- Paper: https://www.biorxiv.org/content/10.64898/2026.12.23.776403v1 (bioRxiv (preprint)) doi:10.64898/2026.12.23.776403
- Page: https://www.biorxiv.org/content/10.64898/2026.12.23.776403v1

#### Foundation model of neural activity predicts response to new stimulus types — Eric Y. Wang, Paul G. Fahey, Zhuokun Ding, Stelios Papadopoulos, … Andreas S. Tolias (2025)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Mouse, Brain model
- Idea: A digital twin of mouse visual cortex that works on stimuli it never saw.
- What: The authors recorded large amounts of visual cortex activity from multiple mice and trained a foundation model that predicts neuronal responses to arbitrary natural videos. It generalised to new mice with minimal training and to new stimulus domains such as coherent motion and noise patterns, and its learned features also predicted anatomical cell types, dendritic features and connectivity in the MICrONS functional connectomics dataset.
- How: Shared core network trained on two-photon recordings from many mice watching natural videos, with per-animal readouts; tested out of domain and against MICrONS anatomy.
- Note: Part of the MICrONS programme.
- Paper: https://doi.org/10.1038/s41586-025-08829-y (Nature 640, 470–477) doi:10.1038/s41586-025-08829-y

#### In silico discovery of representational relationships across visual cortex — Alessandro T. Gifford, Maya A. Jastrzębowska, Johannes J. D. Singer, Radoslaw M. Cichy (2024)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Brain model
- Idea: Search a model of the brain for the images that pull two areas apart, then check in real brains.
- What: Relational neural control (RNC) uses encoding models to generate in-silico fMRI responses of visual areas to large numbers of images, searching for images that align or disentangle the responses of two areas. This revealed a network-level pattern in which shared versus unique content depends on cortical distance, category selectivity and hierarchy position, and the in-silico discoveries were then validated with in-vivo fMRI from independent subjects.
- How: Trained fMRI encoding models generate in-silico responses; image search finds controlling images; a new fMRI experiment validates the predictions.
- Paper: https://arxiv.org/abs/2411.10872 (Nature Human Behaviour (2025))
- Code: https://github.com/gifale95/RNC

#### The Dynamic Sensorium competition for predicting large-scale mouse visual cortex activity from videos — Polina Turishcheva, Paul G. Fahey, Laura Hansel, Rachel Froebe, … et al. (2023)
- Type: Dataset · Status: Preprint · Access: In silico · Systems: Mouse, Brain model
- Idea: A shared yardstick for building digital twins of visual cortex.
- What: Sensorium 2023 is a benchmark competition for dynamic models of mouse visual cortex: a new dataset from the primary visual cortex of ten mice with responses from over 78,000 neurons to over 2 hours of video per neuron, plus behavioural data. A bonus track scores models on out-of-domain stimuli whose statistics differ from training.
- How: Two-photon recordings during video viewing, public baseline models, held-out and out-of-distribution test tracks.
- Paper: https://arxiv.org/abs/2305.19654 (arXiv preprint)

#### Inception loops discover what excites neurons most using deep predictive models — Edgar Y. Walker, Fabian H. Sinz, Erick Cobos, Taliah Muhammad, … Andreas S. Tolias (2019)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Mouse, Brain model
- Idea: Ask the model what a neuron wants to see, then show it to the real neuron.
- What: Inception loops close the circle between recording and modelling: a deep network trained on thousands of mouse V1 neurons predicts their responses to new natural images and is then used to synthesise each neuron's 'most exciting input'. These MEIs had complex features common in natural scenes rather than Gabor-like patterns, and when shown back to the same neurons in vivo they drove them significantly better than control stimuli.
- How: CNN response model from two-photon recordings, gradient-based stimulus synthesis, closed-loop in-vivo verification.
- Note: An early template for in-silico experiments with digital twins. No open-licence image available.
- Paper: https://doi.org/10.1038/s41593-019-0517-x (Nature Neuroscience 22, 2060–2065) doi:10.1038/s41593-019-0517-x
- Video: https://www.youtube.com/watch?v=bennjYVhfHk

## Representation Transfer

Moving a representation from one system to another: model to model, large model to small model, brain to brain, person to person and species to species, and how much survives the trip.

### Stitching & relative representations

Joining the layers of different networks and finding a shared latent space.

#### Revisiting Model Stitching In the Foundation Model Era — Zheda Mai, Ke Zhang, Fu-En Wang, Zixiao Ken Wang, … Cheng-Hao Kuo (2026)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model, Multimodal model
- Idea: Stitching grows up from a probe into a recipe for combining models.
- What: Are heterogeneous vision foundation models such as CLIP, DINOv2 and SigLIP 2 stitchable? With conventional training of the stitch layer they lose accuracy, especially at shallow stitch points, but a simple feature-matching loss at the target model's penultimate layer makes them reliably stitchable, and at deep stitch points the stitched model can beat either parent. The authors turn this into a VFM Stitch Tree that shares early layers across models for multimodal LLMs.
- How: Systematic protocol over stitch points, stitch-layer families, losses and tasks; penultimate-layer feature matching.
- Paper: https://arxiv.org/abs/2603.12433 (CVPR 2026)

#### Plato's Key: The Shared Geometry of Language Models — Vivien Cheng, Jerry Liu, Stuart H. Sul, … Christopher Ré (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: A rotation and a scale are enough to hand a fact from one language model to another.
- What: If language models converge on one representation, can one use another's hidden state as its own? Plato's Key is a closed-form map made only of centering, orthogonal alignment and uniform scaling. Across 12 base models from eight families (1.5B–27B parameters) it transferred held-out facts at a median 72.5% of within-model accuracy, on par with ridge regression and multilayer perceptrons, and it composed across three models at 97.9% of the direct map's accuracy.
- How: Closed-form affine alignment between donor and recipient hidden states, tested by patching during inference.
- Note: A functional test of the Platonic hypothesis (huh-2024-platonic-representation), and a counterpoint to zeng-2026-lossless-but-meaningless. It covers factual recall only. arXiv default licence, so no figure is shown.
- Paper: https://arxiv.org/abs/2612.33762 (arXiv preprint)
- Page: https://arxiv.org/abs/2612.33762

#### Synthetic Corpus Callosum: Generative Affine Relays Beyond Plato's Key and the Rank of the World Conjecture — Zida Liang, Wencai Ye, Wenjin Wu, Peng Jiang (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: One matrix is enough to let half of one model think with half of another.
- What: The early layers of one frozen language model are joined to the upper layers of another by a single fixed affine map, and the hybrid writes fluent answers on its own. It works across model families, tokenizers and sizes up to 31B parameters, reaching 82.2% on GSM8K at the 30B scale. A map squeezed through only 64 dimensions, 2.5% of the hidden width, still reached 58.6% on GSM8K within one model family.
- How: Causal cross-tokenizer alignment, then training only the affine map by distilling the intact reader model's outputs.
- Note: Extends Plato's Key, also in this gallery, from single facts to free generation. The 'Rank of the World' is offered as a conjecture.
- Paper: https://arxiv.org/abs/2612.47086 (arXiv preprint)
- Page: https://arxiv.org/abs/2612.47086

#### Why does π0 forget to speak? Model stitching locates different captioning failures in π0 and π0.5 — Raahim Arbaz, Muhammad Ibrahim Khalid, Walid Khalid, … Irtaza Khalid (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Multimodal model, Robot / body
- Idea: Two robots fell silent for different reasons; swapping layers shows where each voice was lost.
- What: Turning a vision-language model into a robot controller often costs it its language. By stitching layers of two robot models back into their parent, PaliGemma, the authors locate the loss. In π0 the image tokens themselves carry less readable object content; in π0.5 the middle of the network still supports captions, and the fault lies in the output head and the prompt.
- How: Functional diffing with the parent model as a fixed reader, plus linear maps and probes, pre-registered on COCO.
- Note: Accepted at the UniReps 2026 workshop.
- Paper: https://arxiv.org/abs/2612.47722 (arXiv preprint)
- Page: https://arxiv.org/abs/2612.47722

#### Latent Space Translation via Inverse Relative Projection — Valentino Maiorca, Luca Moschella, Marco Fumero, Francesco Locatello, Emanuele Rodolà (2024)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Vision model, Language model, Multimodal model
- Idea: Go through the shared relative space and come back out in someone else's coordinates.
- What: This work combines the two routes to latent communication, mapping to a shared relative space and directly translating between spaces, by inverting the angle-preserving relative projection. Assuming decoders are scale-invariant, the relative space becomes an intermediary, which allowed zero-shot stitching between arbitrary pre-trained text and image encoders and their classifiers, even across modalities.
- How: Project to anchor-relative space, invert into the target space, test translation accuracy and cross-modal stitching.
- Note: No open-licence image available.
- Paper: https://arxiv.org/abs/2406.15057 (arXiv preprint)
- Video: https://www.youtube.com/watch?v=yj--paX6ZT4

#### Git Re-Basin: Merging Models modulo Permutation Symmetries — Samuel K. Ainsworth, Jonathan Hayase, Siddhartha Srinivasa (2022)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Vision model
- Idea: Two independently trained networks may be the same network with the neurons shuffled.
- What: Hidden units in a network can be permuted without changing its function. Ainsworth and colleagues give three algorithms that permute one model's units into alignment with a reference model, after which the two can be merged in weight space; they show the first zero-barrier linear mode connectivity between independently trained ResNets on CIFAR-10, and discuss counterexamples to the single-basin idea.
- How: Activation matching, weight matching and straight-through estimation to find permutations; linear interpolation between aligned weights.
- Paper: https://arxiv.org/abs/2209.04836 (arXiv preprint)

#### Relative representations enable zero-shot latent space communication — Luca Moschella, Valentino Maiorca, Marco Fumero, Antonio Norelli, Francesco Locatello, Emanuele Rodolà (2022)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model, Language model
- Idea: Describe every point by how it relates to shared anchors, and different models start speaking the same language.
- What: Independently trained networks embed data differently, but the angles between encodings stay stable. Moschella and colleagues therefore represent each sample by its similarity to a fixed set of anchor samples, which makes latent spaces invariant to isometries and rescaling without extra training and enables zero-shot model stitching across images, text and graphs.
- How: Cosine similarity to anchor embeddings as the representation; zero-shot stitching of encoders and decoders.
- Note: ICLR 2023, notable top 5%.
- Paper: https://arxiv.org/abs/2209.15430 (ICLR 2023)
- Page: https://github.com/lucmos/relreps
- Code: https://github.com/lucmos/relreps

#### Revisiting Model Stitching to Compare Neural Representations — Yamini Bansal, Preetum Nakkiran, Boaz Barak (2021)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model
- Idea: Similarity as substitutability: can one network's front half drive another's back half?
- What: Bansal and colleagues connect the bottom layers of one frozen network to the top layers of another through a single trainable layer, and use the result to compare representations. Good networks of the same architecture trained very differently (supervised vs self-supervised) stitch together without loss, representations learned with more data, width or training can be plugged into weaker models to improve them, and SGD minima show 'stitching connectivity'.
- How: Freeze two models, train a 1×1 conv or linear stitch between layer k of A and layer k+1 of B, measure accuracy drop.
- Note: Shows what CKA-style similarity scores miss. No open-licence image available.
- Paper: https://proceedings.neurips.cc/paper/2021/hash/01ded4259d101feb739b06c399e9cd9c-Abstract.html (NeurIPS 2021)

#### Understanding image representations by measuring their equivariance and equivalence — Karel Lenc, Andrea Vedaldi (2014)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Vision model
- Idea: If one network's layer can be plugged into another's, they share a representation.
- What: Lenc and Vedaldi asked whether two image representations, such as two differently trained CNNs, capture the same information, and tested it empirically by inserting trainable 'stitching' layers between them. The same toolkit measured equivariance and invariance, showing at which CNN layers certain geometric invariances appear.
- How: Learned linear maps (stitching layers) between CNN layers, plus equivariance maps for input transformations.
- Note: The origin of model stitching (published at CVPR 2015). No open-licence image available.
- Paper: https://arxiv.org/abs/1411.5908 (arXiv preprint)

### Latent & cache communication

Models talking through hidden states and KV caches instead of text.

#### Latent Cache Flow: Model-to-Model Communication Without Text — Maximillian Rossi, Prajwal Raghunath, Eugene Wu (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: Send only what the other model does not already know.
- What: Latent Cache Flow (LCF) jointly translates and compresses keys and values, shrinking the adapter to about 4% of C2C's size, and transmits a summary of the new information the receiver lacks so the two agents need not share context. A pruned 13 MB adapter beat C2C's 956 MB adapter in shared-context settings; with different contexts LCF improved F1 by 7.5% and exact match by 23% while running 8.5× faster than text.
- How: Compressed joint KV adapter with position-free summary transfer between agents.
- Paper: https://arxiv.org/abs/2605.22863 (arXiv preprint)

#### See What I See, Know What I Think: Dense Latent Communication Across Heterogeneous Agents — Siyi Chen, Xiaoyan Zhang, Meng Wu, Shaowen Xiang, … Qing Qu (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: A shared cache matters most when it carries what the receiver could not see.
- What: This study asks how an agent uses internal states shared by another, with or without seeing what the other observed. A controlled self-communication study showed that pruning the cache hurts far more when the receiver lacks the information; guided by this, dense cross-model cache alignment improved in-domain accuracy over text across six directed Qwen3 pairs with fewer estimated FLOPs, and carried information across separate observations and from Mistral to Qwen.
- How: Positional disentanglement and KV-group transforms, reconstruction then generation training.
- Paper: https://arxiv.org/abs/2606.13594 (arXiv preprint)

#### KV Cache Translation across Heterogeneous Large Language Models — Jin-woo Lee, Minkyung Song, Junghyun Oh, Seunghoon Han, … Sungsu Lim (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: Different tokens need different translators between model families.
- What: Mixture-of-Translators (MoT) maps context KV caches from a source LLM into a target LLM's cache space with several translator modules and token-level routing, plus a context-correction loss that aligns the replayed target trajectory with the native one. Across Llama, Gemma and Qwen it reached 57.6% average accuracy and 0.42 F1, recovering 95.0% and 120.6% of native target performance, and it identified two failure modes: error propagation from early injection and too little correction after late injection.
- How: Token-routed mixture of KV translators with a context-correction loss; injection-depth analysis.
- Note: No open-licence image available.
- Paper: https://arxiv.org/abs/2607.28979 (arXiv preprint)

#### When Does Latent Communication Pay? A Causal Audit of Relayed KV Caches in Multi-Agent LLMs — Jiaming Cheng, Subhransu Das, Rajiv Ramnath (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: A big effect from a cache is not proof that a thought was transmitted.
- What: Multi-agent systems that relay KV caches credit their gains to exchanged 'latent thoughts'. This audit swaps the relayed cache for mismatched, zeroed and moment-matched random ones: when the receiver needs the sender's private information the true cache reads at ceiling (100% vs 23–25% for irrelevant relays), but when it does not, a pre-registered protocol finds equivalence within 2.8 points. In one cell zeroing the relay cost 14.7 points while a mismatched cache cost only 0.4, and delivered channels ranged from full (LatentMAS) to partial (KVComm) to no detected example-specific transfer (C2C's released projector).
- How: Deranged, zeroed and random-cache controls under need/no-need regimes; TOST equivalence tests across model families.
- Note: No open-licence image available.
- Paper: https://arxiv.org/abs/2608.04893 (arXiv preprint)

#### Dual-Cache Latent Space Communication between Heterogeneous Language Models — Jiyao Liu, Qi Zhang, Yaoyi Jia, Ziwen Kan, Song Wang (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: Let the receiver look up what it needs in a memory built from both minds.
- What: XKV pools both the sharer's and the receiver's caches with learned-query attention, mixes them into a compact joint memory across layers (with a learned map between different depths), and lets every receiver cache position retrieve its own residual in the receiver's native KV geometry. Both models stay frozen and may differ in family, depth, head count and tokenizer; across 45 dataset–model-pair settings XKV had the best macro score, beat LCF-X on every dataset and text communication on four of five, with 76% fewer trained parameters.
- How: Dual-cache pooling, layer-token self-attention with a learned layer map, per-position gated residual decoding.
- Paper: https://arxiv.org/abs/2608.20617 (arXiv preprint)

#### Prefill-Free Cross-Family KV Cache Transfer for Heterogeneous Multi-Agent LLMs — Vincent-Daniel Yun, Woosang Lim, Haneul Yoo, Sungjoo Yoo, … Sai Praneeth Karimireddy (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: Hand over the context, not the text, even across model families.
- What: HeteroFold transfers a sender's KV cache to a receiver from another model family without the receiver re-reading the context, handling differences in tokenization, depth and KV representation while both models stay frozen. Across six transfer directions it had the best cache-transfer performance on all four long-context benchmarks, matched text communication on a multi-agent benchmark, and at 32K context Llama-3.1-8B → Ministral-3-14B was 10.7× faster than native prefill.
- How: Structural alignment, cache mapping and calibration to preserve receiver behaviour.
- Note: No open-licence image available.
- Paper: https://arxiv.org/abs/2609.32259 (arXiv preprint)

#### Lossless but Meaningless: A Diagnostic for Latent Communication in Multi-Agent LLMs — Qinglin Zeng, Jusheng Zhang, Luozhang Xu, Jiangqi Huang, … Keze Wang (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: Passing activations between agents without loss is not passing meaning: the receiver must be able to use what arrives.
- What: A line of work lets LLM agents communicate through latent signals (KV-caches, hidden states, embeddings, fused caches) instead of text and reports gains in speed and accuracy. The Latent Channel Utility diagnostic combines causal ablation, decodability and attention probes across four channel types, two model families and seven tasks. Training-free channels are inert: ablating or shuffling them leaves accuracy unchanged, their contents decode to question-independent placeholders, and the receiver barely attends to them. Only a trained channel carries decodable information, and it is fragile: its effect flips sign across tasks, it never beats simply using the stronger model, and its gains vanish once the baseline may use a chain of thought.
- How: Latent Channel Utility reads causal ablation, decodability and attention utilisation through a usable-information lens, under configurations matched against text-based and single-agent baselines.
- Note: Preprint posted 17 Dec 2026; the arXiv comment says it is accepted at AAAI 2027. arXiv default licence and no project page found, so the card has no image. A counterweight to the latent-communication entries in this field.
- Paper: https://arxiv.org/abs/2612.28783 (arXiv preprint (accepted at AAAI 2027))

#### Transferless Transfer Learning: Zero-Gradient Cross-Architecture Skill Compilation in Weight Space — Abdullah Al Musaddiq, S. M. Mahbub Uddin Ahmed (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: Copy a skill between two different minds by editing a few quiet neurons.
- What: A classification skill learned in one language model is written straight into the weights of another with a different architecture, without gradients or task labels for the recipient. The edit touches 0.0015% to 0.036% of the weights. Topic classification transferred well, reaching 85.5% on AG-News in GPT-2 and matching a tuned LoRA, while sentiment and emotion gains mostly came from removing label bias.
- How: A linear map between hidden states translates a donor classifier, which is then written into nearly silent units behind a gate.
- Note: The authors report two failures: the gate is sensitive to rewording, and the edit does not repair free-form generation.
- Paper: https://arxiv.org/abs/2612.47920 (arXiv preprint)
- Page: https://arxiv.org/abs/2612.47920

#### Understanding Hidden-State Structure for Latent Communication in Multi-Agent LLMs — Weibo Li, Xiyang Hu (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: Agents that read the same thing start to think alike, and their private thoughts may not be private.
- What: When language-model agents exchange hidden states, methods often split them into a shared and a private part. This study of three same-model agents on two maths benchmarks finds that reading one another's answers pulls their states together, even when their answers already agreed. Features labelled private affected all three agents nearly equally, so the label alone does not show that a feature belongs to one agent.
- How: Paired comparison of final-layer states after own, one shared or all answers; sparse dictionaries checked on synthetic data.
- Note: A check on latent-communication methods, not a new one.
- Paper: https://arxiv.org/abs/2612.49102 (arXiv preprint)
- Page: https://arxiv.org/abs/2612.49102

#### Cache-to-Cache: Direct Semantic Communication Between Large Language Models — Tianyu Fu, Zihan Min, Hanling Zhang, Jichao Yan, … Yu Wang (2025)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Language model
- Idea: Models can skip the words and hand over their working memory.
- What: Cache-to-Cache (C2C) lets one LLM pass meaning to another without writing text: a neural network projects the source model's KV cache and fuses it into the target's, with a learnable gate choosing which target layers benefit. C2C reached 6.4–14.2% higher average accuracy than the individual models, about 3.1–5.4% more than text-based communication, and an average 2.5× latency speed-up.
- How: Learned projector and gated fusion between source and target KV caches over shared input.
- Note: ICLR 2026. A later causal audit (cheng-2026-latent-audit) found no example-specific transfer through C2C's released projector on its tests.
- Paper: https://arxiv.org/abs/2510.03215 (ICLR 2026)
- Page: https://fuvty.github.io/C2C_Project_Page/

#### Latent Collaboration in Multi-Agent Systems — Jiaru Zou, Ruizhong Qiu, Gaotang Li, Xiyuan Yang, … et al. (2025)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Language model
- Idea: Agents that never speak, only share thoughts.
- What: LatentMAS is a training-free framework in which LLM agents think in last-layer hidden embeddings instead of text and share a latent working memory that passes each agent's internal representations on without re-encoding. Across 9 benchmarks in math, science, commonsense and code it outperformed single agents and text-based multi-agent systems, with up to 14.6% higher accuracy, 70.8–83.7% fewer output tokens and 4–4.3× faster inference.
- How: Auto-regressive latent thought generation plus a shared latent working memory across agents.
- Note: ICML 2026 spotlight. The causal audit (cheng-2026-latent-audit) found its native relay carried example-specific information.
- Paper: https://arxiv.org/abs/2511.20639 (ICML 2026)
- Code: https://github.com/Gen-Verse/LatentMAS

#### DroidSpeak: KV Cache Sharing for Cross-LLM Communication and Multi-LLM Serving — Yuhan Liu, Yuyang Huang, Jiayi Yao, Shaoting Feng, … Esha Choukse (2024)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: Siblings fine-tuned from the same base can mostly share a memory.
- What: DroidSpeak lets one LLM reuse the prefix KV cache produced by a different LLM of the same architecture, as in agentic systems with several fine-tuned variants. After studying when sharing hurts quality, it selectively recomputes a few layers and reuses the rest, reaching up to 4× throughput and about 3.1× faster prefill with negligible loss in F1, Rouge-L or code similarity.
- How: Layer-wise sensitivity study of cross-model KV reuse; selective recomputation pipelined with cache loading.
- Note: Same-architecture baseline for the wider cross-family bridges; a version appeared at NSDI 2026 under a different title.
- Paper: https://arxiv.org/abs/2411.02820 (arXiv preprint)

### Large to small

Handing the work of a large model to a small one: distillation, weak-to-strong and cache handoff.

#### Cross-Model KV Cache Transfer in LLM Families: A Closed-Form Linear Mapping for Prefill Reuse — Taekyung Heo, Rasoul Shafipour, Ritchie Zhao, Maximilian Golub, … Bita Darvish Rouhani (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: Between sizes of the same model family, a cache is mostly a linear translation away.
- What: When a deployment switches between sizes in a model family, the receiver can reuse the source's KV cache instead of re-reading the prompt. KV caches turn out to be largely linear across matched pairs (on Qwen3 14B → 32B one source layer explains 56% of key variance, 79% with several layers), and a per-head closed-form ridge mapper fitted on 500 sequences retains 73–98% of standalone accuracy on four of six pairs while two degrade sharply; a nonlinear MLP recovers up to +37 points of HellaSwag retention on the failures.
- How: Select top-k predictive source layers, strip RoPE from keys, fit closed-form ridge regression per head.
- Paper: https://arxiv.org/abs/2608.03893 (arXiv preprint)

#### A Universal Context-Reuse Layer for Cross-Model KV Sharing — Yi Li, Dongming Jiang, Yi Zhao, Bingzhe Li (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: Context as a portable object: one model reads it, another inherits it.
- What: This paper translates the KV state of one model into a form another model can consume, even across scale, architecture, tokenizer and family. Qwen2.5-7B → Qwen2.5-1.5B raised LongBench2 accuracy from 27.59% to 34.48%; in a cross-family Llama3.1-70B → Qwen2.5-7B handoff, accuracy was 44.0% against 45.7% for native Qwen2.5-7B while measured latency fell from 899 ms to 138 ms.
- How: Learned KV translation between source and target models, within and across families; accuracy, perplexity and latency.
- Paper: https://arxiv.org/abs/2608.30963 (arXiv preprint)

#### BridgeKV: Large-Model Prefill and Small-Model Decoding for LLM Inference via KV Cache Translation — Payman Behnam, Debopam Sanyal, Pranav Ponnusamy, Kusum Meda Ravi, … Alexey Tumanov (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: Let the big model understand the prompt and the small one write the answer.
- What: BridgeKV uses a larger model for the compute-heavy prefill and a smaller model of the same family for decoding, with a lightweight KV-stitching module that translates the large model's prompt cache into the small model's layout. Across six model pairs and five datasets it beat parameter-matched fine-tuned small models in all 30 settings and closed up to 80% of the quality gap; Llama-3.1-8B → Llama-3.2-1B ran 3.0× faster than the large model alone on one A40 GPU.
- How: Frozen models; learned layer mixing and separate nonlinear key/value maps trained on cache alignment and next-token agreement, optional LoRA stage.
- Note: The 70B → 1B speed-ups (up to 33.86×) come from a serving simulation, not measurement. No open-licence image available.
- Paper: https://arxiv.org/abs/2611.11761 (arXiv preprint)

#### Latent Bridge: Asking for Help Without Words — Qichao Wang, Tingyu Qu, Pengcheng Wu, Yiran Zhong, … Steven Hoi (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: The big model reads, the small model writes, and they talk in activations.
- What: POND (Prefill-Only, No-Decode) lets a frozen large sender only read the prompt while a small receiver does all the generating: a trainable bridge maps the sender's hidden states to extra attention keys and values for the receiver, and an optional review lets the sender re-read the partial answer. Across reasoning and coding benchmarks it improved the receiver with senders from different families, with GLM-5.3 giving gains comparable to Qwen3.8-Max for a Qwen receiver, and it transferred from math and coding to general-knowledge tasks without extra training.
- How: Frozen sender prefill, learned bridge from final-layer hidden states to receiver KV entries, jointly fine-tuned small Qwen receiver.
- Note: DNT reads this as the paper Amber described when she asked about translating a large model into a small one; per DNT's reading the receiver is Qwen3.5-4B and recovers only part of the large model's advantage. No open-licence image available.
- Paper: https://arxiv.org/abs/2611.21301 (arXiv preprint)

#### Weak-to-Strong Generalization: Eliciting Strong Capabilities With Weak Supervision — Collin Burns, Pavel Izmailov, Jan Hendrik Kirchner, Bowen Baker, … et al. (2023)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: The reverse direction: can a small model teach a big one without capping it?
- What: OpenAI's superalignment team asked whether a weak model's supervision can elicit the full capabilities of a much stronger one, using GPT-4-family models on NLP, chess and reward modelling. Strong models fine-tuned on weak labels consistently outperformed their supervisors, but naive fine-tuning did not recover full capability; with a GPT-2-level supervisor and an auxiliary confidence loss, GPT-4 recovered close to GPT-3.5-level performance on NLP tasks.
- How: Fine-tune strong pretrained models on labels from weaker models; measure the fraction of the performance gap recovered.
- Paper: https://arxiv.org/abs/2312.09390 (arXiv preprint)
- Page: https://openai.com/index/weak-to-strong-generalization/

#### Distilling the Knowledge in a Neural Network — Geoffrey Hinton, Oriol Vinyals, Jeff Dean (2015)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Vision model, Speech / audio model
- Idea: The large model's near-misses carry knowledge; teach them to the small one.
- What: Knowledge distillation compresses what a cumbersome model or an ensemble knows into a single model that is cheaper to deploy, by training it on the large model's softened outputs. Hinton, Vinyals and Dean report surprising results on MNIST and a significant improvement to the acoustic model of a heavily used commercial system, and introduce ensembles of specialist models for confusable classes.
- How: Train a student on the teacher's temperature-softened output distribution.
- Note: NIPS 2014 Deep Learning Workshop. Distillation transfers behaviour through outputs, not internal representations. No open-licence image available.
- Paper: https://arxiv.org/abs/1503.02531 (NIPS 2014 Deep Learning Workshop)
- Video: https://www.youtube.com/watch?v=asZoedN31VE

### Shared features across models

Universal features, transferable steering vectors and cross-model maps.

#### Cross-Architecture Steering Transfer in Language Models: A Systematic Empirical Study — Ayushi Agarwal (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: Shared geometry becomes steerable only above a certain size.
- What: Five open-weight models (0.8B–8B, two lineages) each got an SAE across 15 semantic domains, and alignment was tested across all 20 directed pairs. At 1.7B parameters and above, 47–49% of cross-model feature pairs validated, and cross-model steering vectors won 71.0% of comparisons against 68.0% for native vectors; alignment degraded sharply below 0.8B, a suggestive scale threshold.
- How: Per-model SAEs, Procrustes alignment, cross-model steering win rates.
- Note: Single-author preprint with five models; treat the 1.7B threshold as exploratory.
- Paper: https://arxiv.org/abs/2608.05164 (arXiv preprint)

#### Universal Sparse Autoencoders: Interpretable Cross-Model Concept Alignment — Harrish Thasarathan, Julian Forsyth, Thomas Fel, Matthew Kowal, Konstantinos G. Derpanis (2025)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model
- Idea: One dictionary of concepts that every model can be written in.
- What: A universal sparse autoencoder (USAE) is a single overcomplete SAE that ingests activations from any of several pretrained models and decodes them to approximate the activations of any other, so its dictionary captures concepts shared across tasks, architectures and datasets. Across vision models it found coherent universal concepts from colours and textures up to parts and objects, and enabled coordinated activation maximisation across models.
- How: Shared SAE trained to reconstruct each model's activations from any other's; cross-model co-firing analysis.
- Paper: https://proceedings.mlr.press/v267/thasarathan25a.html (ICML 2025 (PMLR 267))

#### Activation Space Interventions Can Be Transferred Between Large Language Models — Narmeen Oozeer, Dhruv Nathawani, Nirmalendu Prakash, Michael Lan, … et al. (2025)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Language model
- Idea: Align the small model, then carry the fix across to the large one.
- What: Learned mappings between models' shared activation spaces let safety interventions move from one model to another: steering vectors for backdoor removal and for refusing harmful prompts transferred and changed outputs predictably, across Llama, Qwen and Gemma, so smaller models can be used to align larger ones. Autoencoder mappings between base and fine-tuned models also worked as 'lightweight safety switches'.
- How: Autoencoder and affine maps between residual streams; transfer of steering vectors on backdoor and refusal tasks.
- Paper: https://arxiv.org/abs/2503.04429 (ICML 2025)

#### Harnessing the Universal Geometry of Embeddings — Rishi Jha, Collin Zhang, Vitaly Shmatikov, John X. Morris (2025)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: If all embeddings share a hidden geometry, you can translate them without a dictionary, and so can an attacker.
- What: vec2vec translates text embeddings from one vector space to another without any paired data, access to the encoders, or predefined matches, by going through a universal latent representation of the kind the Platonic Representation Hypothesis predicts. The translations reach high cosine similarity across models with different architectures, sizes and training data, and an adversary holding only embedding vectors could extract enough to classify documents and infer attributes.
- How: Unsupervised translation of embeddings to and from a shared universal latent space, with no paired data.
- Paper: https://arxiv.org/abs/2505.12540 (arXiv preprint)
- Code: https://github.com/rjha18/vec2vec

#### Transferring Linear Features Across Language Models With Model Stitching — Alan Chen, Jack Merullo, Alessandro Stolfo, Ellie Pavlick (2025)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Language model
- Idea: Train the expensive interpretability tool on the small model, then carry it up.
- What: Affine maps between the residual streams of language models of different sizes transfer represented features cheaply. Small and large models learn similar spaces, so an SAE trained on a small model and transferred to a large one as initialisation made SAE training runs 50% cheaper; transferred probes and steering vectors recovered ground-truth performance, while semantic and structural features transferred noticeably differently.
- How: Affine residual-stream stitching between model sizes; transfer of SAE weights, probes and steering vectors.
- Paper: https://arxiv.org/abs/2506.06609 (NeurIPS 2025) doi:10.52202/085713-1621

### Between brains & species

Converting neural codes between people, animals and species, and brain-to-brain links.

#### Building a Neuroscience Foundation Model Through Pretrained Multi-Modal World Models — Brainμ team, BrainToken consortium (BAAI) (2026)
- Type: Model · Access: In silico · Systems: Human, Macaque, Mouse, Brain model
- Idea: Tokenise every species' brain signals and let one world model translate among them.
- What: Brainμ converts neural signals from 11 modalities in humans, macaques and mice into discrete tokens and feeds them to a mixture-of-experts model that combines new species-specific brain experts with pretrained language, vision, audio and video experts under one next-token objective. The project page claims any-to-any translation between neural modalities and between brain activity and sensory representations, and reports that more neural modalities yield systematic gains.
- How: Neural tokenizers, species-specific experts plus pretrained non-neural experts, shared next-token prediction.
- Note: Project report from the Beijing Academy of Artificial Intelligence; no paper or independent validation found; data hours and model size not stated. Mouse tokenizer released.
- Page: https://baai-brain-inspired-group.github.io/Brainmu-webpage/
- Code: https://github.com/BAAI-Brain-Inspired-Group/Brainmu

#### Translating functional brain activity between humans and monkeys — K. Braunlich, M. Duyck, S. Duffield, K. Behel, C. I. Baker, B. R. Conway (2026)
- Type: Paper · Status: Preprint · Access: Non-invasive · Systems: Human, Macaque
- Idea: A dictionary between monkey and human cortex, written from the same movies.
- What: The authors collected dense fMRI in macaques and humans with the same movies, static image sequences and tasks, and built a multivariate method that aligns neural representations in time and space to translate brain responses between individuals and species. It revealed a broadly conserved hierarchy of retinotopic visual areas and whole-brain correspondence, but higher-order macaque areas shared more information with lower-order human areas, especially during movies, and it pointed to possible macaque precursors of human theory-of-mind and reading regions.
- How: Matched naturalistic and task fMRI in both species; temporal and spatial alignment of multivariate responses.
- Note: bioRxiv preprint (CC licence) with no extractable figure here.
- Paper: https://doi.org/10.64898/2026.10.01.755966 (bioRxiv) doi:10.64898/2026.10.01.755966

#### Latent Prediction Yields Cross-Subject Alignable Representations in Sensory-Evoked fMRI — Serwan Jassim, Victoria Bosch, Daniel Anthes, Elia Bruni, Tim Kietzmann (2026)
- Type: Paper · Status: Preprint · Access: Non-invasive · Systems: Human, Brain model
- Idea: Brains trained on themselves end up in spaces that can be lined up across people.
- What: Participant-specific JEPA encoders are trained on Natural Scenes Dataset fMRI alone, never seeing the images. Their embeddings support brain captioning and image reconstruction competitively with supervised pipelines, and encoders trained independently for different people can be aligned fully unsupervised, without images or shared stimuli, after which a decoding head trained on one person works on another without fine-tuning and keeps most of its within-subject performance.
- How: Self-supervised JEPA per participant on NSD, unsupervised cross-participant alignment, transfer of captioning and reconstruction heads.
- Paper: https://arxiv.org/abs/2610.40280 (arXiv preprint)

#### A foundation model of visual brain activity across modalities and species — Dongyang Li, Fan Ye, Liyuan Wang, Xiaoxuan Jia (2026)
- Type: Model · Status: Preprint · Access: In silico · Systems: Human, Macaque, Mouse, Brain model
- Idea: Read a monkey's neurons from a human's brain scan, through a shared visual space.
- What: NeuroPlato aligns visual stimuli and neural recordings in one shared space, pre-training a neural backbone from scratch on EEG, MEG, fMRI, multi-unit activity and local field potentials across 4.4 million human and macaque trials. With repetition-averaged embeddings it retrieves the right image among 200 in 96.3% of cases on THINGS-EEG2 and 81.2% on THINGS-MEG, and it predicts neuronal responses in two held-out macaques from human recordings without fitting a readout to the target animal; object representations align across humans and macaques.
- How: Contrastive stimulus–neural alignment across five recording types and two species; cross-species prediction with electrode descriptors and unlabelled target data.
- Note: DNT reads the full paper: with calibration, macaque predictions reach 47.5–51.2% noise-normalised correlation against 64.8–68.2% for an image-only model. Mouse results use an earlier adapted version.
- Paper: https://arxiv.org/abs/2612.24909 (arXiv preprint)
- Page: https://neuroplato.github.io

#### Inter-individual and inter-site neural code conversion without shared stimuli — Haibao Wang, Jun Kai Ho, Fan L. Cheng, Shuntaro C. Aoki, … Yukiyasu Kamitani (2025)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Vision model
- Idea: Translate one person's brain into another's through what both brains represent, not what both saw.
- What: Functional alignment between people usually needs both to see the same stimuli. This neural code conversion method instead optimises the conversion so that the content represented by converted brain activity matches the original, using hierarchical DNN features as the shared content space. Conversion accuracy was comparable to shared-stimulus methods, and converted activity decoded with the target person's pre-trained decoder gave image reconstructions that rival within-person decoding, even across sites and with limited data.
- How: Converter trained on a content-representation loss in DNN feature space; evaluated by decoding and image reconstruction with target decoders.
- Note: Kamitani lab. The authors frame it as a foundation for brain-to-brain communication.
- Paper: https://doi.org/10.1038/s43588-025-00826-5 (Nature Computational Science 5, 534–546) doi:10.1038/s43588-025-00826-5

#### Preserved neural dynamics across animals performing similar behaviour — Mostafa Safaie, Joanna C. Chang, Junchol Park, Lee E. Miller, … Juan A. Gallego (2023)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Macaque, Mouse
- Idea: Your motor cortex and mine may run the same dynamics, so a decoder can move between us.
- What: Recordings from monkey and mouse motor cortex show that the latent neural dynamics of individuals of the same species are surprisingly preserved when they perform similar behaviour, including when planning movements without overt behaviour. These shared dynamics allowed planned and ongoing movement to be decoded across different individuals, extended to the dorsal striatum, and network models showed behavioural similarity is necessary but not sufficient for them.
- How: Latent dynamics of motor-cortex and striatal populations aligned across animals; cross-individual decoding; neural network models.
- Paper: https://doi.org/10.1038/s41586-023-06714-0 (Nature 623, 765–771) doi:10.1038/s41586-023-06714-0

#### Hyperalignment: Modeling shared information encoded in idiosyncratic cortical topographies — James V. Haxby, J. Swaroop Guntupalli, Samuel A. Nastase, Ma Feilong (2020)
- Type: Review / perspective · Status: Peer-reviewed · Access: Non-invasive · Systems: Human
- Idea: What brains share is information, not the map it is drawn on.
- What: This perspective lays out the framework behind hyperalignment: information shared across brains is encoded in idiosyncratic fine-scale topographies, so instead of aligning anatomy, individual transformation matrices project response and connectivity patterns into a common high-dimensional information space while preserving the geometry of pairwise dissimilarities. What is preserved across brains, the authors argue, is information content rather than the properties of local features.
- How: Review of response and connectivity hyperalignment and the common-model framework.
- Paper: https://doi.org/10.7554/eLife.56601 (eLife 9, e56601) doi:10.7554/eLife.56601

#### BrainNet: A Multi-Person Brain-to-Brain Interface for Direct Collaboration Between Brains — Linxing Jiang, Andrea Stocco, Darby M. Losey, Justin A. Abernethy, Chantel S. Prat, Rajesh P. N. Rao (2019)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human
- Idea: A social network of brains, with a measurable channel capacity.
- What: BrainNet links three people with EEG readout and TMS delivery: two 'Senders' decide whether to rotate a block in a Tetris-like game, and their decisions are delivered by occipital magnetic stimulation to a 'Receiver' who cannot see the screen and acts through an EEG interface. Five groups of three reached an average accuracy of 0.813, and when noise was injected into one Sender, Receivers learned which Sender was more reliable from the transmitted signals alone.
- How: Real-time EEG decoding of the Senders' decisions, occipital TMS to deliver them to the Receiver, mutual information between participants.
- Note: Each transmission carries a single binary decision (rotate or not).
- Paper: https://doi.org/10.1038/s41598-019-41895-7 (Scientific Reports 9, 6115) doi:10.1038/s41598-019-41895-7

#### Human Mind Control of Rat Cyborg's Continuous Locomotion with Wireless Brain-to-Brain Interface — Shaomin Zhang, Sheng Yuan, Lipeng Huang, Xiaoxiang Zheng, … Gang Pan (2019)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Human, Rat
- Idea: A human thought, decoded and re-encoded as a turn in a rat's path.
- What: A brain-to-brain interface from a human to a rat implanted with microelectrodes combined EEG-based motor imagery with wireless brain stimulation: decoded imagery became control instructions sent to the 'rat cyborg'. Rats were smoothly and successfully navigated through a complex maze by the human's mind.
- How: EEG motor-imagery decoding in the human, control models, wireless micro-stimulation in the rat.
- Note: Non-invasive on the human side, invasive on the rat side. Task-level control, not representation transfer.
- Paper: https://doi.org/10.1038/s41598-018-36885-0 (Scientific Reports 9, 1321) doi:10.1038/s41598-018-36885-0

#### A Brain-to-Brain Interface for Real-Time Sharing of Sensorimotor Information — Miguel Pais-Vieira, Mikhail Lebedev, Carolina Kunicki, Jing Wang, Miguel A. L. Nicolelis (2013)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Rat
- Idea: The first direct line from one animal's cortex to another's.
- What: An 'encoder' rat chose between two tactile or visual stimuli while samples of its cortical activity were sent, via intracortical microstimulation, to matching cortical areas of a 'decoder' rat. The decoder rat learned to make similar behavioural choices guided only by the information from the encoder rat's brain.
- How: Cortical recording in the encoder rat, intracortical microstimulation in the decoder rat, binary choice tasks.
- Note: Binary task-level signalling, not transfer of rich representations.
- Paper: https://doi.org/10.1038/srep01319 (Scientific Reports 3, 1319) doi:10.1038/srep01319

#### A Common, High-Dimensional Model of the Representational Space in Human Ventral Temporal Cortex — James V. Haxby, J. Swaroop Guntupalli, Andrew C. Connolly, Yaroslav O. Halchenko, … Peter J. Ramadge (2011)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human
- Idea: Different brains, same representational space, once you rotate them right.
- What: Hyperalignment maps each person's fMRI voxel patterns into a common model space whose dimensions are response-tuning functions shared across individuals. Fitted on movie viewing, it found 35 common response-tuning functions; between-subject classification in the common space far exceeded anatomical alignment and matched within-subject classification.
- How: Hyperalignment of response-pattern vectors measured during movie viewing into a common model space; between-subject classification on two category-perception experiments.
- Note: The classic method behind most functional alignment between people. No open-licence image available.
- Paper: https://doi.org/10.1016/j.neuron.2011.08.026 (Neuron 72(2), 404–416) doi:10.1016/j.neuron.2011.08.026
- Video: https://www.youtube.com/watch?v=HEEpEHnyn38

## Brain Decoding

Reading out what a brain sees, hears, imagines, dreams, feels and intends: image and video reconstruction, language and music decoding, imagery and illusions, emotion, pain, memory, attention and consciousness.

### Seeing: images & video

Reconstructing what a person is looking at from fMRI, MEG or EEG.

#### Brain Perception Decoder: Reconstructing Long-Form Videos, Sounds and Language from fMRI — Marlène Careil, Joséphine Raugel, Hubert Banville, Simon Dahan, … Jean-Rémi King (2026)
- Type: Paper · Status: Preprint · Access: Non-invasive · Systems: Human, Brain model, Multimodal model
- Idea: One decoder turns half a minute of brain scan into a rough remake of the movie scene: picture, sound and dialogue together.
- What: Meta FAIR's Brain Perception Decoder reconstructs continuous video, sound and language from up to 30 s of fMRI recorded while participants watched full-length movies. The authors report that outputs are imperfect at the level of pixels, waveforms or words but often recover the gist of a scene, and that the model outperforms existing decoders on almost all metrics. The public demo shows precomputed examples from four participants.
- How: Fine-tunes Meta's Universal Brain Model on naturalistic movie fMRI and drives video, audio and text generators from the decoded features.
- Note: Manuscript posted by Meta on 10 December 2026, not peer-reviewed; code to be released on acceptance. The demo is precomputed, not live decoding. The generators supply much of the visible detail.
- Paper: https://github.com/facebookresearch/brain-perception-decoder/blob/main/paper/brain_perception_decoder.pdf (Meta FAIR manuscript (preprint))
- Page: https://aidemos.atmeta.com/brain-perception-decoder/
- Demo: https://aidemos.atmeta.com/brain-perception-decoder/
- Code: https://github.com/facebookresearch/brain-perception-decoder

#### Does the Video Come from the Brain? Evaluating and Preserving Brain Information in Brain-to-Video Reconstruction — Erfan Baghaei Potraghloo, Parsa Razmara, Saeid Shokoufa, … Massoud Pedram (2026)
- Type: Paper · Status: Preprint · Access: Non-invasive · Systems: Human, Brain model
- Idea: Ask of every mind-reading video: what would the score be with no brain at all?
- What: How much of a video 'reconstructed from the brain' really comes from the brain? Returning one fixed training clip for every test matched or beat every published two-way video score the authors read, because chance under the shared protocol is 0.75, not 0.5. Two decoders carried only 26–29% as much identifying information as a linear readout of the same fMRI, and four of six released CineSync checkpoints showed no measurable gain from brain input.
- How: Brain-free baselines, time-shift tests and an information bound in bits, applied to released outputs on the CC2017 and CineBrain datasets.
- Note: A critique of the evaluation, not proof that fMRI lacks the information: a linear readout finds it.
- Paper: https://arxiv.org/abs/2612.34589 (arXiv preprint)
- Page: https://arxiv.org/abs/2612.34589

#### Spurious reconstruction from brain activity — Ken Shirakawa, Yoshihiro Nagano, Misato Tanaka, Shuntaro C. Aoki, … Yukiyasu Kamitani (2025)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Vision model
- Idea: A beautiful reconstruction may be a good guess plus a confident generator.
- What: A case study of text-guided reconstruction methods trained on the Natural Scenes Dataset found poor reconstructions on a different dataset. Clustered, overlapping training and test images lead to 'output dimension collapse', and the authors conclude that the apparent realism comes from classification into trained categories plus diffusion-model hallucination rather than genuine visual reconstruction.
- How: Re-test published NSD pipelines on an independent dataset, UMAP analysis of feature diversity, and simulations of output dimension collapse.
- Note: The key critique to read alongside Takagi 2023, MindEye and Brain-Diffuser.
- Paper: https://doi.org/10.1016/j.neunet.2025.107515 (Neural Networks) doi:10.1016/j.neunet.2025.107515

#### Brain decoding: toward real-time reconstruction of visual perception — Yohann Benchetrit, Hubert Banville, Jean-Rémi King (2024)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Vision model
- Idea: Trade fMRI's sharp but slow picture for MEG's fast stream, and watch perception unfold millisecond by millisecond.
- What: Because fMRI samples at about 0.5 Hz, the authors turned to MEG (about 5,000 Hz) and trained a decoder with contrastive and regression objectives that links pretrained image embeddings, an MEG module and a pretrained image generator. It improved image retrieval 7-fold over classic linear decoders; late brain responses were best decoded with DINOv2 features, and MEG recovered mainly high-level rather than low-level features.
- How: Contrastive + regression MEG module aligned to pretrained image embeddings (CLIP, DINOv2 and others), with a pretrained image generator.
- Note: No openly licensed image available; the arXiv version is under arXiv's non-exclusive licence.
- Paper: https://arxiv.org/abs/2310.19812 (ICLR 2024)
- Video: https://www.youtube.com/watch?v=K2bFXRPj75k
- Page: https://ai.meta.com/blog/brain-ai-image-decoding-meg-magnetoencephalography/

#### Visual Decoding and Reconstruction via EEG Embeddings with Guided Diffusion — Dongyang Li, Chen Wei, Shiying Li, Jiachen Zou, Haoyang Qin, Quanying Liu (2024)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Vision model
- Idea: Image reconstruction from a cheap EEG cap rather than a scanner.
- What: An EEG encoder called the Adaptive Thinking Mapper projects EEG into CLIP embedding space; a two-stage pipeline then refines the embedding with a diffusion prior, adds a blurry image and a caption decoded from EEG, and feeds them to a pretrained diffusion model for zero-shot image reconstruction. The framework was also applied to MEG and analysed by time window and brain region.
- How: Contrastive EEG-to-CLIP encoder, diffusion prior, low-level blurry-image decoding and caption guidance into a pretrained diffusion model.
- Note: Venue from the authors' repository (accepted to NeurIPS 2024). EEG reconstructions mainly recover category-level content.
- Paper: https://arxiv.org/abs/2403.07721 (NeurIPS 2024)
- Code: https://github.com/ncclab-sustech/EEG_Image_decode

#### MindEye2: Shared-Subject Models Enable fMRI-To-Image With 1 Hour of Data — Paul S. Scotti, Mihir Tripathy, Cesar Kadir Torrico Villanueva, Reese Kneeland, … Tanishq Mathew Abraham (2024)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Multimodal model
- Idea: One scanner visit is enough when other people's brains do the pretraining.
- What: MindEye2 is pretrained across 7 subjects and fine-tuned on a new subject with only 1 hour of fMRI. A functional alignment step maps every brain linearly into a shared-subject space, then a shared non-linear map reaches CLIP space, and a fine-tuned Stable Diffusion XL turns CLIP latents into pixels.
- How: Subject-specific linear adapters into a shared latent, shared MLP to CLIP, SDXL unCLIP fine-tuned to accept CLIP latents.
- Paper: https://proceedings.mlr.press/v235/scotti24a.html (ICML 2024 (PMLR 235))
- Page: https://medarc-ai.github.io/mindeye2/
- Code: https://github.com/MedARC-AI/MindEyeV2

#### NeuroClips: Towards High-fidelity and Smooth fMRI-to-Video Reconstruction — Zixuan Gong, Guangyin Bao, Qi Zhang, Zhongwei Wan, … Shoujin Wang (2024)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Vision model
- Idea: Keyframes for meaning, motion flow for smoothness: fMRI-to-video gets watchable.
- What: NeuroClips decodes video from fMRI with two branches: a semantics reconstructor that recovers keyframes and a perception reconstructor that captures low-level motion for smoothness; both are injected into a pretrained text-to-video diffusion model. On a public fMRI-video dataset it reconstructs smooth videos of up to 6 s at 8 fps, with reported gains of 128% in SSIM and 81% in spatiotemporal metrics over the previous state of the art.
- How: Keyframe and low-level perception-flow decoders from fMRI, conditioning a pretrained text-to-video diffusion model.
- Paper: https://arxiv.org/abs/2410.19452 (NeurIPS 2024 (oral))
- Code: https://github.com/gongzix/NeuroClips

#### Seeing Beyond the Brain: Conditional Diffusion Model with Sparse Masked Modeling for Vision Decoding — Zijiao Chen, Jiaxin Qing, Tiange Xiang, Wan Lin Yue, Juan Helen Zhou (2023)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Vision model
- Idea: Pretrain on brain data the way language models pretrain on text, then let diffusion draw.
- What: MinD-Vis first learns a self-supervised representation of fMRI by sparse masked modelling, then conditions a latent diffusion model on it to reconstruct seen images from few paired examples. It reported gains over the previous state of the art of 66% in 100-way semantic classification and 41% in generation quality (FID).
- How: Masked autoencoder on large unlabelled fMRI, double-conditioned latent diffusion fine-tuned on paired data.
- Paper: https://arxiv.org/abs/2211.06956 (CVPR 2023)
- Page: https://mind-vis.github.io/

#### High-Resolution Image Reconstruction With Latent Diffusion Models From Human Brain Activity — Yu Takagi, Shinji Nishimoto (2023)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Vision model
- Idea: Plug brain activity straight into Stable Diffusion's latent and text slots.
- What: Takagi and Nishimoto mapped fMRI from the Natural Scenes Dataset onto the latent image vector and the text-conditioning input of Stable Diffusion, and reconstructed high-resolution images without training or fine-tuning a deep generative model. They also related the diffusion model's components (latent, conditioning, U-Net stages) to distinct brain areas.
- How: Linear maps from early and higher visual cortex fMRI to the LDM latent z and text embedding c; images generated by the pretrained model.
- Note: Shirakawa et al. 2025 argue that text-guided reconstructions on NSD partly reflect category classification and diffusion 'hallucination'.
- Paper: https://openaccess.thecvf.com/content/CVPR2023/html/Takagi_High-Resolution_Image_Reconstruction_With_Latent_Diffusion_Models_From_Human_Brain_CVPR_2023_paper.html (CVPR 2023) doi:10.1101/2022.11.18.517004
- Page: https://sites.google.com/view/stablediffusion-with-brain
- Code: https://github.com/yu-takagi/StableDiffusionReconstruction

#### Cinematic Mindscapes: High-quality Video Reconstruction from Brain Activity — Zijiao Chen, Jiaxin Qing, Juan Helen Zhou (2023)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Vision model
- Idea: From still images to moving pictures: fMRI decoded into short videos.
- What: Mind-Video learns spatiotemporal information from continuous fMRI through masked brain modelling and multimodal contrastive learning, then co-trains an augmented Stable Diffusion model with temporal inflation to generate videos at arbitrary frame rates. It reported 85% average accuracy on semantic classification and an SSIM of 0.19, 45% above the previous state of the art.
- How: Masked brain modelling pretraining, spatiotemporal attention, contrastive alignment to CLIP, and a temporally inflated Stable Diffusion.
- Paper: https://proceedings.neurips.cc/paper_files/paper/2023/hash/4e5e0daf4b05d8bfc6377f33fd53a8f4-Abstract-Conference.html (NeurIPS 2023)
- Page: https://www.mind-video.com/

#### Reconstructing the Mind's Eye: fMRI-to-Image with Contrastive Learning and Diffusion Priors — Paul S. Scotti, Atmadeep Banerjee, Jimmie Goode, Stepan Shabalin, … Tanishq Mathew Abraham (2023)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Multimodal model
- Idea: Brain activity becomes a CLIP embedding, good enough to find the exact picture in billions.
- What: MindEye maps fMRI into CLIP image space with two submodules, one trained contrastively for retrieval and one with a diffusion prior for reconstruction. It can pick out the exact seen image among highly similar candidates, even from a database as large as LAION-5B, and an img2img step keeps more low-level detail.
- How: MLP backbone with contrastive and diffusion-prior heads trained on the Natural Scenes Dataset; Versatile Diffusion for generation.
- Paper: https://arxiv.org/abs/2305.18274 (NeurIPS 2023)
- Page: https://medarc-ai.github.io/mindeye/
- Code: https://github.com/MedARC-AI/fMRI-reconstruction-NSD

#### Natural scene reconstruction from fMRI signals using generative latent diffusion — Furkan Ozcelik, Rufin VanRullen (2023)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Vision model
- Idea: First the layout, then the meaning: two generators split the job of seeing.
- What: Brain-Diffuser reconstructs complex scenes in two stages: a very deep VAE recovers layout and low-level properties from fMRI, then Versatile Diffusion, conditioned on predicted text and visual features, produces the final image. It outperformed previous models on the Natural Scenes Dataset, and synthetic fMRI from single regions of interest produced 'ROI-optimal' scenes.
- How: Ridge regression from fMRI to VDVAE latents and to CLIP text/vision features; Versatile Diffusion image-to-image generation.
- Paper: https://doi.org/10.1038/s41598-023-42891-8 (Scientific Reports) doi:10.1038/s41598-023-42891-8
- Code: https://github.com/ozcelikfu/brain-diffuser

#### Deep image reconstruction from human brain activity — Guohua Shen, Tomoyasu Horikawa, Kei Majima, Yukiyasu Kamitani (2019)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Vision model
- Idea: Paint an image until a deep network 'sees' it the way the brain did.
- What: Image pixels were optimised so that their features in a pretrained deep neural network matched features decoded from fMRI at several layers, with a deep generator network as a natural-image prior. Trained only on natural images, the method also reconstructed artificial shapes, and applied to mental imagery it gave rudimentary reconstructions of what people imagined.
- How: Decode multi-layer VGG features from visual cortex fMRI, then optimise an image (with a generator prior) to match them.
- Paper: https://doi.org/10.1371/journal.pcbi.1006633 (PLOS Computational Biology) doi:10.1371/journal.pcbi.1006633
- Code: https://github.com/KamitaniLab/DeepImageReconstruction

#### Reconstructing visual experiences from brain activity evoked by natural movies — Shinji Nishimoto, An T. Vu, Thomas Naselaris, Yuval Benjamini, Bin Yu, Jack L. Gallant (2011)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human
- Idea: The first 'brain movies': fuzzy but recognisable replays of film clips from fMRI.
- What: A motion-energy encoding model separated fast visual information from slow haemodynamics, so that fMRI responses in occipitotemporal cortex to natural movies could be modelled voxel by voxel. Combining these encoding models with a sampled prior of natural movies gave a Bayesian decoder whose blurry reconstructions followed the viewed film clips.
- How: Voxel-wise motion-energy encoding models plus a Bayesian decoder that averages the best-matching clips from a large natural-movie prior.
- Note: Reconstructions are averages of library clips, not generated pixels: the prior shapes what can appear.
- Paper: https://pubmed.ncbi.nlm.nih.gov/21945275/ (Current Biology) doi:10.1016/j.cub.2011.08.031
- Video: https://www.youtube.com/watch?v=nsjDnYxJ0bo
- Page: https://gallantlab.org/publications/2011-reconstructing-visual-experiences-movies/

### Imagery, dreams & illusions

Decoding what is imagined, dreamt or illusory rather than seen.

#### NSD-Imagery: A benchmark dataset for extending fMRI vision decoding methods to mental imagery — Reese Kneeland, Paul S. Scotti, Ghislain St-Yves, Jesse Breedlove, … Thomas Naselaris (2025)
- Type: Dataset · Status: Peer-reviewed · Access: Non-invasive · Systems: Human
- Idea: The best decoder of what you see is not the best decoder of what you imagine.
- What: NSD-Imagery adds 7T fMRI recorded while the Natural Scenes Dataset participants held mental images in mind, so that decoders trained on seen images can be tested on imagined ones. Benchmarking MindEye1, MindEye2, Brain-Diffuser, iCNN and Takagi et al. showed that performance on mental images is largely decoupled from performance on vision; simple linear and multimodal decoders generalised better than complex ones.
- How: Additional 7T imagery sessions in NSD participants; cross-decoding benchmark of open NSD-trained models.
- Paper: https://arxiv.org/abs/2506.06898 (CVPR 2025)
- Data: https://naturalscenesdataset.org/

#### Advancing credibility and transparency in brain-to-image reconstruction research: Reanalysis of Koide-Majima, Nishimoto, and Majima (Neural Networks, 2024) — Ken Shirakawa, Yoshihiro Nagano, Misato Tanaka, Fan L. Cheng, Yukiyasu Kamitani (2025)
- Type: Paper · Status: Preprint · Access: Non-invasive · Systems: Human, Vision model
- Idea: Imagery reconstructions need the same scrutiny as any extraordinary claim.
- What: An independent reanalysis of a 2024 study that claimed a major advance in reconstructing mental imagery. The authors report selective reporting of best examples, inflation by circular metrics, no advantage over existing techniques in fair baselines, and a 'Bayesian' sampling component that gives results identical to standard optimisation.
- How: Re-running the published method with fair baselines, non-circular perceptual metrics and ablation of the sampling component.
- Note: Commentary preprint; the original study is Koide-Majima, Nishimoto & Majima, Neural Networks 2024 (doi 10.1016/j.neunet.2023.11.024).
- Paper: https://arxiv.org/abs/2511.07960 (arXiv preprint)

#### Reconstructing visual illusory experiences from human brain activity — Fan L. Cheng, Tomoyasu Horikawa, Kei Majima, Misato Tanaka, … Yukiyasu Kamitani (2023)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Vision model
- Idea: Reconstruct what people experience, not what is on the screen.
- What: A reconstruction model trained only on natural images was tested on two illusions, illusory lines and neon colour spreading. The reconstructions showed lines and colours that match what people experience rather than what is physically on the screen, and these varied with the visual area used as the source.
- How: DNN-feature decoding from visual cortex fMRI plus image optimisation with a generator, trained on natural images and tested on illusory stimuli.
- Paper: https://pmc.ncbi.nlm.nih.gov/articles/PMC10651116/ (Science Advances) doi:10.1126/sciadv.adj3906

#### Hierarchical Neural Representation of Dreamed Objects Revealed by Brain Decoding with Deep Neural Network Features — Tomoyasu Horikawa, Yukiyasu Kamitani (2017)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Vision model
- Idea: Dreams reuse the brain's mid-to-high-level visual feature hierarchy.
- What: Decoders trained on waking fMRI to predict features from several layers of an object-recognition network were applied to the 2013 dream fMRI data. Decoded features correlated with those of the dreamed object categories at mid- to high-level layers, and the dreamed category could be identified above chance by matching decoded features to category averages.
- How: Feature decoders (DNN layers) trained on stimulus-induced fMRI, applied to sleep-onset fMRI and matched to category-average features from ImageNet.
- Paper: https://doi.org/10.3389/fncom.2017.00004 (Frontiers in Computational Neuroscience) doi:10.3389/fncom.2017.00004

#### Generic decoding of seen and imagined objects using hierarchical visual features — Tomoyasu Horikawa, Yukiyasu Kamitani (2017)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Vision model
- Idea: Decode features, not labels, and you can name objects the decoder never saw.
- What: Instead of classifying among trained categories, fMRI was decoded into visual features, including those of a deep convolutional network, and the predicted features were matched against features computed for many object images. This identified seen and imagined object categories beyond the training set; lower and higher visual areas best predicted lower and higher network layers, and imagery recruited representations from higher to lower levels.
- How: Linear regression from visual cortex fMRI to CNN layer features; category identification by correlation with feature averages over ImageNet images.
- Paper: https://doi.org/10.1038/ncomms15037 (Nature Communications) doi:10.1038/ncomms15037
- Code: https://github.com/KamitaniLab/GenericObjectDecoding

#### Neural decoding of visual imagery during sleep — Tomoyasu Horikawa, Masako Tamaki, Yoichi Miyawaki, Yukiyasu Kamitani (2013)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human
- Idea: The first objective readout of what someone was seeing in a dream.
- What: Participants were woken repeatedly at sleep onset and reported what they had seen; machine-learning decoders trained on fMRI responses to waking images, with verbal reports linked to lexical and image databases, then classified, detected and identified the contents of these hypnagogic images. The result showed that visual experience during sleep is represented by activity patterns shared with perception.
- How: Simultaneous fMRI and EEG at sleep onset, verbal reports mapped to WordNet categories, decoders trained on stimulus-induced activity in visual cortex.
- Note: Decodes object categories of sleep-onset imagery (not full REM dreams), in three participants.
- Paper: https://pubmed.ncbi.nlm.nih.gov/23558170/ (Science) doi:10.1126/science.1234330
- Video: https://www.youtube.com/watch?v=inaH_i_TjV4
- Page: https://bicr.atr.jp/dni/en/research-projects/neural-decoding-of-visual-imagery-during-sleep/

### Language & meaning

Continuous language, captions and semantics from non-invasive recordings.

#### Noninvasive decoding of typed sentences from human brain activity — Jarod Lévy, Mingfang Zhang, Svetlana Pinet, Jérémy Rapin, … Jean-Rémi King (2026)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Language model
- Idea: Typing as a window: MEG reads sentences as people type them, no surgery needed.
- What: Brain2Qwerty decodes sentences from EEG or MEG while 35 healthy volunteers type briefly memorised sentences on a QWERTY keyboard. With MEG it reaches an average character error rate of 29%, against 65% for EEG, and 18% for the best participants, perfectly decoding some sentences outside the training set.
- How: A deep network on MEG/EEG followed by a pretrained language model that corrects the decoded character sequence.
- Note: Decoding depends partly on motor activity of typing; MEG needs a shielded room. Preprint first posted as arXiv:2502.17480 (2025).
- Paper: https://www.nature.com/articles/s41593-026-02303-2 (Nature Neuroscience) doi:10.1038/s41593-026-02303-2
- Page: https://ai.meta.com/blog/brain2qwerty-brain-ai-human-communication/

#### Decoding silent reading from non-invasive EEG — Ingo Marquardt, Anthilia Alchanat, Priyanka Jain (2026)
- Type: Paper · Status: Preprint · Access: Non-invasive · Systems: Human, Language model
- Idea: Inner speech decoding may be a data problem: 49 hours of one person reading.
- What: Treating silent reading as a scalable proxy for inner speech, the authors recorded about 240,000 word presentations from one densely sampled participant over 393 runs (about 49 h) of 19-channel dry-electrode EEG. A contrastive decoder aligned to language-model embeddings retrieved words reliably above chance, including rare words, and performance scaled log-linearly with data with no sign of saturation.
- How: Rapid serial visual presentation with randomised typography; convolutional EEG encoder plus causal transformer trained with a CLIP-style loss against LLM hidden states.
- Note: Preprint, single participant, consumer-grade dry EEG; word retrieval rather than sentence generation.
- Paper: https://arxiv.org/abs/2608.20186 (arXiv preprint)

#### Making Sense of Soft Tokens: Brain Captioning with Causally Testable Semantic Channels — Zixiang Yin, Jiarui Li, Ramgopal R. Mettu, … Zhengming Ding (2026)
- Type: Paper · Status: Preprint · Access: Non-invasive · Systems: Human, Language model
- Idea: Give the hidden tokens between brain and language model names that can be tested.
- What: Brain captioning turns fMRI into soft tokens that a frozen language model reads, but nobody can say what each token means. MindLens gives some of these tokens names: each channel is tied to a group of human-readable concepts, scored in the language model's own embedding space with two extra scalar parameters. On the Natural Scenes Dataset it reached a concept mAP of .410 without a trained probe (a trained probe reached .420), and changing one channel changed its concepts in the caption.
- How: Concept groups assigned to soft tokens in the LLM's embedding space, with targeted interventions during generation.
- Paper: https://arxiv.org/abs/2612.31691 (arXiv preprint)
- Page: https://arxiv.org/abs/2612.31691

#### Platonic Retrieval: Decoding Speech and Video From fMRI Through the Shared Similarity Structure of Pretrained Encoders — Giovanni Marraffini, Victoria Shevchenko, Trinidad Borrell, Demian Wassermann (2026)
- Type: Paper · Status: Preprint · Access: Non-invasive · Systems: Human, Language model, Speech / audio model
- Idea: If brains and models share a map of concepts, you can decode by position on the map.
- What: EIDOS identifies what someone heard or watched by asking which stimulus sits in the same place relative to others in the brain and in pretrained models. It reached about 80% top-10 accuracy at identifying heard speech segments on two fMRI datasets, against 43% for the previous best. It also beat the best published method at matching fMRI with silent video, and matched the best speech decoder with a fraction of its training data.
- How: Closed-form canonical maps between fMRI and frozen language, speech and vision encoders; candidates ranked by similarity to shared training anchors.
- Note: Retrieval from a candidate list, not free generation. From the group behind The Platonic Brain.
- Paper: https://arxiv.org/abs/2612.45065 (arXiv preprint)
- Page: https://arxiv.org/abs/2612.45065

#### Semantic language decoding across participants and stimulus modalities — Jerry Tang, Alexander G. Huth (2025)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Language model
- Idea: Align brains with a silent movie, then borrow someone else's language decoder.
- What: Semantic decoders were trained on reference participants and transferred to a goal participant by functional alignment, without any linguistic training data from that person. Predictions were semantically related to the stimulus words even when alignment used movies with no language, and decoders did not depend on any single brain region, a step toward people with aphasia.
- How: Functional alignment between participants using story or movie fMRI, then transfer of fMRI semantic decoders.
- Paper: https://doi.org/10.1016/j.cub.2025.01.024 (Current Biology) doi:10.1016/j.cub.2025.01.024
- Page: https://news.utexas.edu/2025/02/06/improved-brain-decoder-holds-promise-for-communication-in-people-with-aphasia/

#### Towards decoding inner speech from EEG and MEG — Richard Csaky, Mats W.J. van Es, Oiwi Parker Jones, Mark Woolrich (2025)
- Type: Paper · Status: Preprint · Access: Non-invasive · Systems: Human
- Idea: With non-invasive recordings, silent reading can be decoded but genuine inner speech mostly cannot, even with many trials per person.
- What: A mostly negative result on decoding inner speech without surgery. A few participants each gave a large number of trials in three paradigms (silent reading, repetitive inner speech and generative inner speech), recorded with EEG and MEG. Silent reading could be decoded at 30–40% accuracy across 5 words, but both kinds of inner speech stayed mostly at chance, which ruled out transfer learning between tasks. A comparison in 3 participants found optically pumped magnetometers comparable to EEG but below conventional MEG.
- How: Many trials per participant over multiple sessions in three paradigms, with EEG and MEG and several decoding methods; a 3-participant comparison of silent-reading decoding across EEG, Elekta and CTF MEG, and optically pumped magnetometers.
- Note: Preprint (CC BY 4.0), posted 14 Oct 2025. A useful negative result to read next to the intracortical inner-speech entries; the authors offer the dataset for its large number of trials per participant. Fig. 1 of the preprint is a third-party figure, so the image is Fig. 2.
- Paper: https://doi.org/10.1101/2025.10.13.682161 (bioRxiv) doi:10.1101/2025.10.13.682161
- Page: https://www.biorxiv.org/content/10.1101/2025.10.13.682161v1

#### Mind captioning: Evolving descriptive text of mental content from human brain activity — Tomoyasu Horikawa (2025)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Language model
- Idea: Evolve a sentence until it matches what the visual brain holds: words for nonverbal thought.
- What: Linear decoders translate fMRI evoked by videos into semantic features of captions computed by a deep language model; candidate sentences are then evolved by word replacement and interpolation until their features match the decoded ones. The result is well-structured descriptions of viewed content, produced even without the canonical language network, and the method also verbalised recalled videos.
- How: Linear decoding into a deep language model's caption features, plus iterative text optimisation with word replacement and interpolation.
- Note: Single author (NTT Communication Science Laboratories); suggested as a route for people with aphasia.
- Paper: https://pubmed.ncbi.nlm.nih.gov/41191769/ (Science Advances) doi:10.1126/sciadv.adw1464

#### Decoding individual words from non-invasive brain recordings across 723 participants — Stéphane d'Ascoli, Corentin Bel, Jérémy Rapin, Hubert Banville, … Jean-Rémi King (2024)
- Type: Paper · Status: Preprint · Access: Non-invasive · Systems: Human, Language model
- Idea: Scale up the people and the words, and non-invasive word decoding starts to generalise.
- What: A deep learning pipeline decodes individual words from EEG and MEG in 723 participants exposed to five million written or spoken words in English, French or Dutch, including words absent from training. MEG and reading were easier to decode than EEG and listening, and more data per participant helped more than repeating stimuli across many participants.
- How: Pooled training across datasets, devices and languages with contrastive word-embedding targets.
- Note: Preprint. No openly licensed image available.
- Paper: https://arxiv.org/abs/2412.17829 (arXiv preprint)
- Video: https://www.youtube.com/watch?v=WpwUZds7GEk

#### Decoding speech perception from non-invasive brain recordings — Alexandre Défossez, Charlotte Caucheteux, Jérémy Rapin, Ori Kabeli, Jean-Rémi King (2023)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Speech / audio model
- Idea: Match brain waves to speech embeddings, not to words: a retrieval route to non-invasive speech decoding.
- What: A contrastively trained model decodes self-supervised speech representations from MEG and EEG pooled from four public datasets with 175 volunteers listening to stories and sentences. From 3 s of MEG it identifies the matching speech segment among more than 1,000 possibilities with up to 41% accuracy on average, and over 80% in the best participants.
- How: Shared convolutional brain encoder with subject layers, CLIP-style contrastive loss against pretrained self-supervised speech features.
- Note: Decodes perceived (heard) speech, not intended speech.
- Paper: https://www.nature.com/articles/s42256-023-00714-5 (Nature Machine Intelligence) doi:10.1038/s42256-023-00714-5

#### Semantic reconstruction of continuous language from non-invasive brain recordings — Jerry Tang, Amanda LeBel, Shailee Jain, Alexander G. Huth (2023)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Language model
- Idea: Not a transcript but the gist: a language model guesses words until they fit the brain.
- What: A decoder reads cortical semantic representations from fMRI and generates intelligible word sequences that recover the meaning of perceived speech, imagined speech and even silent videos. Language could be decoded separately from several cortical regions, and the authors found that the participant's cooperation was needed both to train and to apply the decoder.
- How: fMRI encoding models trained on many hours of narrative stories score candidate word sequences proposed by a GPT language model in a beam search.
- Note: Recovers gist, not exact words; tested resistance shows mental privacy depends on cooperation for now.
- Paper: https://www.nature.com/articles/s41593-023-01304-9 (Nature Neuroscience) doi:10.1038/s41593-023-01304-9
- Page: https://news.utexas.edu/2023/05/01/brain-activity-decoder-can-reveal-stories-in-peoples-minds/

#### Toward a universal decoder of linguistic meaning from brain activation — Francisco Pereira, Bin Lou, Brianna Pritchett, Samuel Ritter, … Evelina Fedorenko (2018)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Language model
- Idea: Choose training words that span meaning-space, and the decoder generalises to whole sentences.
- What: Words and sentences were represented as vectors in a semantic space built from large text corpora, and training stimuli were sampled to cover that space. Trained only on fMRI for individual concepts, the decoder recovered semantic vectors for sentences on concrete and abstract topics in two separate datasets, detailed enough to distinguish semantically similar sentences.
- How: Regression from fMRI to corpus-derived semantic vectors, with training stimuli sampled to span the semantic space.
- Paper: https://doi.org/10.1038/s41467-018-03068-4 (Nature Communications) doi:10.1038/s41467-018-03068-4

### Music & sound

Reconstructing music and sound, and decoding auditory attention.

#### Text-to-music generation models capture musical semantic representations in the human brain — Timo I. Denk, Yu Takagi, Takuya Matsuyama, Andrea Agostinelli, … Shinji Nishimoto (2026)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Speech / audio model
- Idea: Brain2Music: an fMRI scan becomes a prompt for a music generator.
- What: Music heard in the scanner was reconstructed from fMRI either by retrieval or by conditioning Google's MusicLM generator on brain-derived embeddings; the generated music resembled the stimuli in genre, instrumentation and mood. Encoding analyses showed that semantic information from music and from purely textual descriptions of music is represented in largely overlapping regions around auditory cortex.
- How: Regression from fMRI to music embeddings, then retrieval or MusicLM generation; voxel-wise encoding models built on MusicLM components.
- Note: First posted as 'Brain2Music: Reconstructing Music from Human Brain Activity' (arXiv:2307.11078, 2023).
- Paper: https://www.nature.com/articles/s41467-025-66731-7 (Nature Communications) doi:10.1038/s41467-025-66731-7
- Page: https://google-research.github.io/seanet/brain2music/

#### Natural sounds can be reconstructed from human neuroimaging data using deep neural network representation — Jong-Yun Park, Mitsuaki Tsukamoto, Misato Tanaka, Yukiyasu Kamitani (2025)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Speech / audio model
- Idea: Hear what someone heard: timbre survives the slow scanner, melody does not.
- What: Auditory DNN features decoded from auditory cortex fMRI drove an audio-generative model to reconstruct natural sounds; DNN features beat spectrotemporal and modulation features. Reconstructions kept short-term spectral properties and the timbre of speech, animal calls and instruments but not longer temporal sequences, and in a cocktail-party task they resembled the attended sound more than the unattended one in some participants.
- How: Decoding of hierarchical auditory DNN features from fMRI, then an audio-generative model to synthesise sound.
- Note: Preprint version: arXiv:2306.11629 (2023).
- Paper: https://doi.org/10.1371/journal.pbio.3003293 (PLOS Biology) doi:10.1371/journal.pbio.3003293
- Video: https://www.youtube.com/watch?v=kNSseidxFJU
- Page: https://kamitani-lab.ist.i.kyoto-u.ac.jp/publications/2025-park-natural-sounds/

#### Music can be reconstructed from human auditory cortex activity using nonlinear decoding models — Ludovic Bellier, Anaïs Llorens, Déborah Marciano, Aysegul Gunduz, … Robert T. Knight (2023)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Human
- Idea: 'Another Brick in the Wall', played back from electrodes on the cortex.
- What: Intracranial EEG from 29 epilepsy patients listening to a Pink Floyd song was used to reconstruct a recognisable version of the song with nonlinear decoding models. Encoding and decoding analyses showed right-hemisphere dominance for music, a primary role for the superior temporal gyrus, and a new STG subregion tuned to musical rhythm.
- How: Stimulus reconstruction (spectrogram regression with linear and nonlinear models) from intracranial high-frequency activity, plus encoding models.
- Note: Invasive: electrodes were implanted for epilepsy monitoring, not for this study.
- Paper: https://doi.org/10.1371/journal.pbio.3002176 (PLOS Biology) doi:10.1371/journal.pbio.3002176

#### Towards reconstructing intelligible speech from the human auditory cortex — Hassan Akbari, Bahar Khalighinejad, Jose L. Herrero, Ashesh D. Mehta, Nima Mesgarani (2019)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Human, Speech / audio model
- Idea: Let a vocoder speak for the auditory cortex.
- What: Deep neural networks that estimate the parameters of a speech synthesiser (vocoder) from all neural frequency bands of auditory cortex recordings reconstructed closed-set intelligible speech. On a digit recognition task this improved intelligibility by 65% over a linear spectrogram-reconstruction baseline.
- How: DNN regression from intracranial recordings to WORLD vocoder parameters versus auditory spectrograms; listener tests.
- Paper: https://doi.org/10.1038/s41598-018-37359-z (Scientific Reports) doi:10.1038/s41598-018-37359-z

#### Attentional Selection in a Cocktail Party Environment Can Be Decoded from Single-Trial EEG — James A. O'Sullivan, Alan J. Power, Nima Mesgarani, Siddharth Rajaram, … Edmund C. Lalor (2015)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human
- Idea: An ordinary EEG cap can tell which voice you are listening to at a party.
- What: Using stimulus reconstruction of the speech envelope, single-trial (about 60 s) unaveraged EEG revealed which of two simultaneous speakers a listener was attending to. The EEG attention measure correlated with performance on a high-level attention task, and decoding at individual latencies pointed to processing around 200 ms as critical.
- How: Linear backward model reconstructing each speaker's envelope from EEG and comparing correlations.
- Note: Founded the EEG auditory attention decoding (AAD) line behind 'neuro-steered' hearing aids. Video: a talk by senior author Edmund Lalor.
- Paper: https://doi.org/10.1093/cercor/bht355 (Cerebral Cortex) doi:10.1093/cercor/bht355
- Video: https://www.youtube.com/watch?v=s7P00D0-FyE

#### Selective cortical representation of attended speaker in multi-talker speech perception — Nima Mesgarani, Edward F. Chang (2012)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Human
- Idea: In the auditory cortex, the voice you ignore almost disappears.
- What: Cortical surface recordings during a two-speaker listening task showed that spectrograms reconstructed from non-primary auditory cortex resemble the attended speaker as if heard alone. A simple classifier trained on single speakers decoded both attended words and speaker identity, and task performance tracked a rapid rise in attention-modulated selectivity.
- How: High-gamma ECoG from epilepsy patients, spectrogram stimulus reconstruction and classifiers.
- Paper: https://pubmed.ncbi.nlm.nih.gov/22522927/ (Nature) doi:10.1038/nature11020
- Video: https://www.youtube.com/watch?v=phVemr2-T8c
- Page: https://www.ucsf.edu/news/2012/04/98585/how-selective-hearing-works-brain

### Emotion, pain & smell

Affective states, pain and odour identity in neural signals.

#### Single-neuron representations of odours in the human brain — Marcel S. Kehl, Sina Mackay, Kathrin Ohla, Matthias Schneider, … Florian Mormann (2024)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Human
- Idea: Smell, read neuron by neuron: identity in piriform cortex, pleasantness in the amygdala.
- What: Single neurons recorded in piriform cortex and the medial temporal lobe of awake patients performing an odour rating and identification task encoded odour identity accurately. Amygdala neurons encoded subjective valence, hippocampal neurons predicted identification performance, and piriform neurons also responded to odour-related images, showing cross-modal and conceptual coding.
- How: Single-neuron recordings in epilepsy patients during odour and image presentation; decoding of odour identity from firing.
- Note: Invasive (clinical depth electrodes). A classic non-invasive counterpart is Howard et al. 2009 (Nature Neuroscience, fMRI of posterior piriform cortex).
- Paper: https://www.nature.com/articles/s41586-024-08016-5 (Nature) doi:10.1038/s41586-024-08016-5

#### First-in-human prediction of chronic pain state using intracranial neural biomarkers — Prasad Shirvalkar, Jordan Prosky, Gregory Chin, Parima Ahmadipour, … Edward F. Chang (2023)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Human
- Idea: Chronic pain has its own brain signature, distinct from a lab pinprick.
- What: Four people with refractory neuropathic pain received chronic intracranial electrodes in anterior cingulate and orbitofrontal cortex and reported pain several times a day over months at home. Machine learning predicted each person's chronic pain severity from neural activity, relying on sustained power changes in orbitofrontal cortex that differed from acute evoked pain.
- How: Ambulatory recordings from implanted Medtronic sensing devices paired with pain reports; per-patient classifiers.
- Note: Invasive, four participants; a step toward closed-loop stimulation for pain.
- Paper: https://doi.org/10.1038/s41593-023-01338-z (Nature Neuroscience) doi:10.1038/s41593-023-01338-z
- Page: https://www.ucsf.edu/news/2023/05/425386/has-science-cracked-code-chronic-pain

#### Emotion schemas are embedded in the human visual system — Philip A. Kragel, Marianne C. Reddan, Kevin S. LaBar, Tor D. Wager (2019)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Vision model
- Idea: Emotion is partly already in what the eyes see, and in how visual cortex codes it.
- What: A convolutional network (EmoNet) decodes images into 11 emotion categories and was validated on more than 25,000 images and movies. In two fMRI studies, visual cortex activity encoded the network's emotion-related output and could decode multiple categories of emotional experience, suggesting emotion-specific features are represented in the visual system.
- How: A CNN (EmoNet) trained on emotion-labelled images; encoding and decoding of its outputs from visual cortex fMRI.
- Paper: https://doi.org/10.1126/sciadv.aaw4358 (Science Advances) doi:10.1126/sciadv.aaw4358

#### Mood variations decoded from multi-site intracranial human brain activity — Omid G. Sani, Yuxiao Yang, Morgan B. Lee, Heather E. Dawes, Edward F. Chang, Maryam M. Shanechi (2018)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Human
- Idea: Mood, a slow and sparse signal, can be tracked from the brain over days.
- What: Dynamic encoding models and decoders built for each of seven epilepsy patients with multi-site intracranial electrodes predicted their self-reported mood variations over multiple days. Decoders mostly drew on limbic regions whose spectro-spatial features tracked mood.
- How: Dynamic encoding models of intracranial spectral features fitted to sparse mood self-reports; per-patient decoders.
- Note: Invasive, seven patients; aimed at closed-loop stimulation for mood disorders (DARPA SUBNETS).
- Paper: https://doi.org/10.1038/nbt.4200 (Nature Biotechnology) doi:10.1038/nbt.4200
- Page: https://viterbischool.usc.edu/news/2018/09/researchers-decode-mood-from-human-brain-signals/

#### Quantifying cerebral contributions to pain beyond nociception — Choong-Wan Woo, Liane Schmidt, Anjali Krishnan, Marieke Jepma, … Tor D. Wager (2017)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human
- Idea: Separate the pain that comes from the body from the pain the brain adds.
- What: The Stimulus Intensity Independent Pain Signature-1 (SIIPS1), trained on four datasets (N=137) and tested on two more (N=46), predicts pain beyond nociceptive input. It explains trial-by-trial pain ratings not captured by the earlier Neurologic Pain Signature and mediates the effects of expectation and perceived control on pain.
- How: Multivariate fMRI signature predicting pain ratings after removing stimulus intensity and NPS responses.
- Paper: https://doi.org/10.1038/ncomms14211 (Nature Communications) doi:10.1038/ncomms14211

#### Discrete Neural Signatures of Basic Emotions — Heini Saarimäki, Athanasios Gotsopoulos, Iiro P. Jääskeläinen, Jouko Lampinen, … Lauri Nummenmaa (2016)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human
- Idea: Each basic emotion leaves a distinct, readable whole-brain fingerprint.
- What: Multivariate pattern analysis of fMRI classified six basic emotions (disgust, fear, happiness, sadness, anger, surprise) induced by short movies or by mental imagery across 3 experiments. Classification generalised across induction methods and across individuals, and emotions that felt more similar had more similar neural patterns.
- How: Whole-brain MVPA classifiers trained within and across movie and imagery induction, and across participants.
- Note: No openly licensed image available.
- Paper: https://pubmed.ncbi.nlm.nih.gov/25924952/ (Cerebral Cortex) doi:10.1093/cercor/bhv086

#### An fMRI-based neurologic signature of physical pain — Tor D. Wager, Lauren Y. Atlas, Martin A. Lindquist, Mathieu Roy, Choong-Wan Woo, Ethan Kross (2013)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human
- Idea: A brain-based pain meter that works across people, at least for lab heat pain.
- What: Across four studies with 114 participants, machine learning identified a pattern of fMRI activity (the Neurologic Pain Signature) that predicts heat-pain intensity in individuals. It discriminated painful heat from warmth with 93% sensitivity and specificity in a new sample, separated physical from social pain (85% sensitivity, 73% specificity), and was strongly reduced by the opioid remifentanil.
- How: Multivariate pattern trained on heat-pain fMRI and tested for sensitivity, specificity and drug response in new samples.
- Note: Healthy volunteers and experimental heat; the authors note it is not yet shown to predict clinical pain. Video: a lecture by Tor Wager on pain detection.
- Paper: https://pubmed.ncbi.nlm.nih.gov/23574118/ (The New England Journal of Medicine) doi:10.1056/NEJMoa1204471
- Video: https://www.youtube.com/watch?v=0dOzC2a7t3Y
- Page: https://www.colorado.edu/today/2013/04/10/first-objective-measure-pain-discovered-brain-scan-patterns-cu-boulder-study

### Memory & space

Reactivated memories, event sequences and spatial position.

#### Endogenous memory reactivation during sleep in humans is clocked by slow oscillation-spindle complexes — Thomas Schreiner, Marit Petzka, Tobias Staudigl, Bernhard P. Staresina (2021)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human
- Idea: During a nap, EEG can see yesterday's lesson being replayed in time with sleep spindles.
- What: Participants learned associations before a nap, and multivariate decoding of scalp EEG captured spontaneous reactivation of the learned material during NREM sleep. Reactivation occurred during slow oscillation-spindle complexes, its strength tracked the precision of their coupling, and it predicted how well memories were consolidated across participants.
- How: Classifiers trained on wake EEG for stimulus categories, applied to NREM sleep locked to slow oscillation-spindle events.
- Paper: https://doi.org/10.1038/s41467-021-23520-2 (Nature Communications) doi:10.1038/s41467-021-23520-2

#### Fast Sequences of Non-spatial State Representations in Humans — Zeb Kurth-Nelson, Marcos Economides, Raymond J. Dolan, Peter Dayan (2016)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human
- Idea: The first non-invasive glimpse of replay-like sequences in humans.
- What: Classifiers trained on MEG responses to six visual objects were applied to object-free periods of a non-spatial reasoning task. The brain spontaneously visited representations of about four objects in fast sequences lasting around 120 ms, following backward trajectories along the task's permissible paths.
- How: MEG pattern classifiers applied to object-free periods, testing for sequential order in decoded states.
- Paper: https://doi.org/10.1016/j.neuron.2016.05.028 (Neuron) doi:10.1016/j.neuron.2016.05.028

#### Decoding individual episodic memory traces in the human hippocampus — Martin J. Chadwick, Demis Hassabis, Nikolaus Weiskopf, Eleanor A. Maguire (2010)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human
- Idea: Which memory you are replaying can be read from the hippocampus alone.
- What: Participants repeatedly recalled short, rich everyday episodes in the scanner, and multivariate analysis of hippocampal fMRI patterns alone could tell which individual episode a person was recalling. The traces were stable over many reactivations, and the hippocampus carried significantly more episodic information than adjacent medial temporal structures.
- How: High-resolution hippocampal fMRI during cued recall of filmed episodes; multivariate pattern classification across voxels.
- Note: Follow-up to hassabis-2009-hippocampal-position from the same Maguire lab study line.
- Paper: https://doi.org/10.1016/j.cub.2010.01.053 (Current Biology) doi:10.1016/j.cub.2010.01.053

#### Decoding neuronal ensembles in the human hippocampus — Demis Hassabis, Carlton Chu, Geraint Rees, Nikolaus Weiskopf, Peter D. Molyneux, Eleanor A. Maguire (2009)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human
- Idea: Your position in a virtual room can be read from the hippocampus with a scanner.
- What: High-resolution fMRI and multivariate classification predicted where a participant stood in a virtual-reality environment solely from hippocampal activity patterns, even with visual input and task held constant. Hippocampus and parahippocampal gyrus responses dissociated, and the authors argue that place-memory ensembles must be large and anisotropically organised.
- How: High-resolution fMRI of the medial temporal lobe during VR navigation; multivariate classification of location.
- Paper: https://doi.org/10.1016/j.cub.2009.02.033 (Current Biology) doi:10.1016/j.cub.2009.02.033

#### Internally generated reactivation of single neurons in human hippocampus during free recall — Hagar Gelbard-Sagiv, Roy Mukamel, Michal Harel, Rafael Malach, Itzhak Fried (2008)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Human
- Idea: A memory surfacing is visible as the same neurons firing again, seconds before you speak.
- What: Single neurons in the human hippocampus and entorhinal cortex fired selectively, sometimes for as long as 12 s, while patients watched short cinematic episodes. When patients later freely recalled the episodes, the same neurons reactivated just before the verbal report of the specific memory.
- How: Depth-electrode single-unit recordings in epilepsy patients during viewing and free recall of video clips.
- Note: Invasive (clinical depth electrodes). Video: a 2011 talk by senior author Itzhak Fried.
- Paper: https://pubmed.ncbi.nlm.nih.gov/18772395/ (Science) doi:10.1126/science.1164685
- Video: https://www.youtube.com/watch?v=QKbDGsOQsYE

### Attention, workload & consciousness

Attention, mental workload, mind blanking and covert awareness.

#### Decoding and Interpreting Design States from Continuous fMRI during Sketching — Conor Vedova, Alexa Booras, Young-Eun Lee, … Manish Saggar (2026)
- Type: Paper · Status: Preprint · Access: Non-invasive · Systems: Human
- Idea: The brain of a designer looking for inspiration is recognisable, even in someone the model has never seen.
- What: Nineteen people sketched solutions to open-ended design tasks in an fMRI scanner, then talked through what they had been doing. A recurrent network trained on other participants told apart six actions (mean AUC 0.774) and 15 design states such as searching for or developing ideas (0.705). Twelve of the 15 states were decoded better than a structured baseline, and seeking inspiration reached an AUC of 0.829.
- How: Gated recurrent units on windows of regional fMRI signal, tested on held-out participants; 112 runs with video and think-aloud labels.
- Note: Statistical detection of states, not of ideas: precision for the inspiration state was 0.282. The licence does not allow adapted figures, so no image.
- Paper: https://www.biorxiv.org/content/10.64898/2026.12.19.775303v1 (bioRxiv (preprint)) doi:10.64898/2026.12.19.775303
- Page: https://www.biorxiv.org/content/10.64898/2026.12.19.775303v1

#### Cognitive Motor Dissociation in Disorders of Consciousness — Yelena G. Bodien, Judith Allanson, Paolo Cardone, Alexis Bonhomme, … Nicholas D. Schiff (2024)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human
- Idea: About one in four unresponsive patients may be following commands inside.
- What: In a six-centre cohort of 353 adults with disorders of consciousness, task-based fMRI or EEG detected command following in 60 of 241 participants (25%) who showed no behavioural response to commands. Cognitive motor dissociation was associated with younger age, longer time since injury and brain trauma.
- How: Prospective multicentre cohort with task-based fMRI and EEG command-following paradigms and CRS-R behavioural assessment.
- Paper: https://doi.org/10.1056/NEJMoa2400645 (The New England Journal of Medicine) doi:10.1056/NEJMoa2400645
- Page: https://www.cuimc.columbia.edu/node/28331

#### Mind blanking is a distinct mental state linked to a recurrent brain profile of globally positive connectivity during ongoing mentation — Sepehr Mortaheb, Laurens Van Calster, Federico Raimondo, Manousos A. Klados, … Athena Demertzi (2022)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human
- Idea: An empty mind has its own brain signature: everything in sync, nothing distinguishable.
- What: With fMRI experience sampling, mind blanking (waking moments with no reportable content) was reported less often and faster than other mental states and came with higher global signal amplitude. Reports of mind blanking could be classified with high accuracy from the time-varying functional connectome, matching a pattern of globally positive phase coherence.
- How: Random thought probes during fMRI; dynamic phase-coherence connectivity states and classifiers.
- Paper: https://doi.org/10.1073/pnas.2200511119 (PNAS) doi:10.1073/pnas.2200511119

#### Predicting lapses of attention with sleep-like slow waves — Thomas Andrillon, Angus Burns, Teigane Mackay, Jennifer Windt, Naotsugu Tsuchiya (2021)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human
- Idea: Attention lapses look like bits of the awake brain briefly falling asleep.
- What: Healthy participants doing a task were interrupted at random to report being task-focused, mind-wandering or mind-blanking. High-density EEG showed local, sleep-like slow waves accompanying behavioural lapses and preceding reports of both mind wandering and mind blanking; their location distinguished sluggish from impulsive errors and wandering from blanking.
- How: High-density EEG with experience sampling; detection of local slow waves and their topography.
- Paper: https://doi.org/10.1038/s41467-021-23890-7 (Nature Communications) doi:10.1038/s41467-021-23890-7

#### Decoding and Reconstructing the Focus of Spatial Attention from the Topography of Alpha-band Oscillations — Jason Samaha, Thomas C. Sprague, Bradley R. Postle (2016)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human
- Idea: Where you are covertly looking is written in the map of alpha waves.
- What: Participants covertly attended to one of six locations around fixation while EEG was recorded. A linear classifier decoded the attended location from the topography of alpha power (8–13 Hz) but not other bands, and an inverted encoding model reconstructed the attended location from about 450 ms after the cue.
- How: EEG alpha topography with linear classifiers and inverted encoding models over time.
- Note: No openly licensed image available.
- Paper: https://pubmed.ncbi.nlm.nih.gov/27003790/ (Journal of Cognitive Neuroscience) doi:10.1162/jocn_a_00955
- Video: https://www.youtube.com/watch?v=_fiGemTdpMs

#### Combining and comparing EEG, peripheral physiology and eye-related measures for the assessment of mental workload — Maarten A. Hogervorst, Anne-Marie Brouwer, Jan B. F. van Erp (2014)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human
- Idea: A single scalp electrode can tell a hard task from an easy one, given two minutes.
- What: EEG, skin conductance, respiration, ECG, pupil size and blinks were recorded from 14 participants doing an n-back task, and individually tuned classifiers estimated workload in a simulated online setting. EEG performed best; distinguishing high from low workload on 2-minute segments reached a little over 90% with EEG plus eye measures, and 86% with a single EEG electrode at Pz.
- How: Feature extraction from multiple sensors, per-participant classifiers, train on early and test on later data.
- Note: From the TNO group behind the earlier n-back workload paper (Brouwer et al. 2012, J Neural Eng).
- Paper: https://doi.org/10.3389/fnins.2014.00322 (Frontiers in Neuroscience) doi:10.3389/fnins.2014.00322

#### Detecting awareness in the vegetative state — Adrian M. Owen, Martin R. Coleman, Melanie Boly, Matthew H. Davis, Steven Laureys, John D. Pickard (2006)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human
- Idea: Imagine tennis for yes: mental imagery as a way to show you are there.
- What: A patient who met the criteria for a vegetative state was asked in the scanner to imagine playing tennis or moving around her home. She activated the predicted motor and navigation areas in a way indistinguishable from healthy volunteers, showing preserved conscious awareness that behaviour could not reveal.
- How: fMRI with two command-following imagery tasks (tennis, spatial navigation) compared with healthy controls.
- Note: One patient, a one-page report; Monti et al. 2010 (NEJM) extended it to 54 patients and yes/no communication.
- Paper: https://doi.org/10.1126/science.1130197 (Science) doi:10.1126/science.1130197
- Video: https://www.youtube.com/watch?v=lvUvY_JrUgA

### Body & social

Body schema, intention and neural coupling between people.

#### Spatiotemporal brain dynamics of limb ownership perception — Maximilian F. A. Hauser, Sara Coppi, Daniel Lundqvist, H. Henrik Ehrsson (2026)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Robot / body
- Idea: The feeling 'this hand is mine' is built in about a quarter of a second, in stages.
- What: MEG, robot-controlled visuotactile stimulation and multivariate analysis across the rubber hand illusion, a real-hand condition and controls identified activity patterns specific to feeling ownership of the left arm. Three phases emerged: anticipatory patterns before touch, multisensory integration in premotor, parietal and cerebellar regions at 116–156 ms, and later bilateral insular and left-hemisphere patterns at 184–232 ms.
- How: MEG source-space representational dissimilarity analysis with robot-delivered stroking in rubber-hand and control conditions.
- Paper: https://www.nature.com/articles/s41467-026-79003-9 (Nature Communications) doi:10.1038/s41467-026-79003-9

#### Brain-to-Brain Synchrony Tracks Real-World Dynamic Group Interactions in the Classroom — Suzanne Dikker, Lu Wan, Ido Davidesco, Lisa Kaggen, … David Poeppel (2017)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human
- Idea: Hyperscanning leaves the lab: a whole classroom's brains, in sync when engaged.
- What: Portable EEG recorded a class of 12 high-school students simultaneously over a semester (11 classes) during regular lessons. The degree to which brain activity was synchronised across students predicted both their class engagement and social dynamics, suggesting brain-to-brain synchrony as a marker of group interaction, likely driven by shared attention.
- How: Simultaneous portable EEG in a real classroom; a group-based measure of brain-to-brain synchrony.
- Note: No openly licensed image available in a usable form.
- Paper: https://doi.org/10.1016/j.cub.2017.04.002 (Current Biology) doi:10.1016/j.cub.2017.04.002
- Video: https://www.youtube.com/watch?v=z6oJnIbhXTQ

#### Speaker–listener neural coupling underlies successful communication — Greg J. Stephens, Lauren J. Silbert, Uri Hasson (2010)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human
- Idea: Understanding someone shows up as two brains moving in step.
- What: fMRI recorded from a speaker telling a story and from listeners hearing it showed the speaker's activity spatially and temporally coupled with the listeners'; the coupling vanished when communication failed. Listeners mostly lagged the speaker, but some areas anticipated, and greater anticipatory coupling went with better comprehension.
- How: Sequential fMRI of speaker and listeners; speaker-to-listener coupling model with temporal lags.
- Note: A precursor of hyperscanning: speaker and listeners were scanned separately and aligned in time.
- Paper: https://doi.org/10.1073/pnas.1008662107 (PNAS) doi:10.1073/pnas.1008662107
- Video: https://www.youtube.com/watch?v=FDhlOovaGrI

#### Unconscious determinants of free decisions in the human brain — Chun Siong Soon, Marcel Brass, Hans-Jochen Heinze, John-Dylan Haynes (2008)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human
- Idea: A choice can be predicted, above chance, seconds before you feel you made it.
- What: The outcome of a free motor decision could be decoded from activity in prefrontal and parietal cortex up to 10 s before participants reported being aware of making it, suggesting high-level control networks begin preparing a decision long before it enters awareness.
- How: fMRI multivariate pattern classification time-locked to the reported moment of decision.
- Note: What the result means for free will remains debated.
- Paper: https://doi.org/10.1038/nn.2112 (Nature Neuroscience) doi:10.1038/nn.2112
- Video: https://www.youtube.com/watch?v=mMDuakmEEV4

#### Reading hidden intentions in the human brain — John-Dylan Haynes, Katsuyuki Sakai, Geraint Rees, Sam Gilbert, Chris Frith, Richard E. Passingham (2007)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human
- Idea: An intention you have not yet acted on can already be read from prefrontal cortex.
- What: Participants freely chose one of two tasks and covertly held the intention through a variable delay before acting. During the delay, which task they intended could be decoded from medial and lateral prefrontal cortex, most robustly from medial prefrontal cortex; during execution the information shifted to a more posterior prefrontal region.
- How: fMRI multivariate pattern classification during a delayed free-choice task.
- Paper: https://doi.org/10.1016/j.cub.2006.11.072 (Current Biology) doi:10.1016/j.cub.2006.11.072
- Video: https://www.youtube.com/watch?v=mMDuakmEEV4

## Brain–Computer Interfaces

Interfaces that turn neural activity into action: cursor and robot-arm control, speech and handwriting neuroprostheses, brain–spine bridges, non-invasive BCIs, and the companies and clinical trials taking them out of the lab.

### Movement & cursor control

Intracortical control of cursors, robot arms and hands.

#### Performance of intracortical microelectrode arrays in people with implanted brain-computer interfaces over a 20-year period — Nick V. Hahn, Elias Stein, BrainGate Consortium, John P. Donoghue … Francis R. Willett (2026)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Human
- Idea: How long do brain implants really keep working? The first long-run answer from 14 people.
- What: A 20-year look at BrainGate data: 2,289 sessions, 20 Utah arrays, 14 participants. On average arrays recorded spikes on 35.6% of electrodes with a 7-point decline over up to 7.3 years; 11 of 14 arrays gave meaningful movement decoding throughout, and decoding quality grew roughly logarithmically with electrode count.
- How: Retrospective analysis with a 'decoding signal-to-noise ratio' (dSNR) metric.
- Note: Peak performance was not consistent; three arrays exceeded 70% of able-bodied mouse control.
- Paper: https://doi.org/10.1038/s41591-026-04530-3 (Nature Medicine) doi:10.1038/s41591-026-04530-3
- Page: https://pubmed.ncbi.nlm.nih.gov/43099185/

#### Robotic Arm Embodiment to Restore Physical Autonomy — Neuralink (2026)
- Type: Project / programme · Access: Invasive · Systems: Human, Robot / body
- Idea: Reaching while turning the wrist is its own neural pattern, so the decoder must be trained on it.
- What: Neuralink's engineering account of controlling a seven-degree-of-freedom robotic arm and gripper from motor cortex without switching modes. The team found that activity during a combined movement was not the sum of its parts, so they added compound movements to calibration and report eating cycle times more than 40% shorter. The company also reports the first FDA approval to study independent use of a robotic arm with an implantable BCI.
- How: Open-loop imagery and closed-loop calibration with a virtual hand, compound movement cues, nonlinear velocity mapping and continuous learning from independent use.
- Note: Company-reported, not peer-reviewed. Continues neuralink-2025-convoy-robotic-arm.
- Page: https://neuralink.com/updates/robotic-arm-embodiment/

#### Encoding differences between left and right precentral gyrus in an individual with tetraplegia revealed by simultaneous neural control of two cursors — Maarten C. Ottenhoff, Ruixiang Li, Tsam Kiu Pun, Hadar Levi-Aharoni, et al. (2026)
- Type: Paper · Status: Preprint · Access: Invasive · Systems: Human
- Idea: For two-handed control, the 'non-dominant' hemisphere may carry more of the code.
- What: A person with a cervical spinal cord injury controlled two cursors at once by attempting movements with both hands, while arrays recorded from both precentral gyri. Decoders calibrated on the non-dominant motor hemisphere alone succeeded as often as decoders using both, whereas the dominant hemisphere alone did significantly worse. Offline, recording from both sides still improved bimanual control.
- How: Closed-loop control of two cursors with bilateral intracortical arrays, comparing decoders built on each hemisphere and on both.
- Note: One participant. The licence (CC BY-NC-ND) is not on the gallery's list for figures, so no image is shown.
- Paper: https://doi.org/10.64898/2026.12.09.769710 (bioRxiv preprint) doi:10.64898/2026.12.09.769710
- Page: https://www.biorxiv.org/content/10.64898/2026.12.09.769710v1

#### In-context calibration enables universal motor decoding across individuals, tasks and species — Mu Nan, Changmin Chen, Chenghan Xie, … Andrew F. Luo (2026)
- Type: Paper · Status: Preprint · Access: Invasive · Systems: Macaque, Human, Brain model
- Idea: Show the decoder a few examples from a new brain, and it works, monkey or human.
- What: PANEA is a motor decoder that adapts to a new brain by reading a few calibration trials, with no change to its weights. Trained only on macaque movement recordings and simulated trajectories, it transferred to unseen macaques, new effectors and human motor imagery. With ten calibration trials it ranked first on all nine offline velocity benchmarks, and calibration took under 2 seconds.
- How: An in-context estimator infers what each recorded unit does from calibration trials; a temporal decoder then inverts the population activity into movement.
- Note: Offline benchmarks, not closed-loop control. Compare CACO, a decoder built on the same idea and posted days earlier.
- Paper: https://arxiv.org/abs/2612.49156 (arXiv preprint)
- Page: https://arxiv.org/abs/2612.49156

#### Limb state accounts for differences between motor imagery and action in the motor cortex — Samantha N. Johnson, Milan Rybář, Charles M. Greenspon, … Nicholas G. Hatsopoulos (2026)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Human
- Idea: To the motor cortex, imagining a reach is not a quiet version of reaching.
- What: Brain-computer interfaces often rely on imagined movement. Two people with incomplete spinal-cord injury and some remaining arm function made reaches, imagined them, or had the arm moved for them. Decoders trained on imagery failed on both kinds of real movement, while decoders trained on active and passive movement worked for each other.
- How: Center-out reaching in three conditions, with cross-condition decoding and population analysis of motor-cortex activity.
- Note: Two participants. Published under a no-derivatives licence, so no image.
- Paper: https://doi.org/10.1073/pnas.2613739124 (Proceedings of the National Academy of Sciences) doi:10.1073/pnas.2613739124
- Page: https://doi.org/10.1073/pnas.2613739124

#### A high-performance brain-computer interface for finger decoding and quadcopter game control in an individual with paralysis — Matthew S. Willsey, Nishal P. Shah, Donald T. Avansino, Nick V. Hahn … Jaimie M. Henderson (2025)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Human
- Idea: Decode fingers, not cursors, and let people play games with their friends again.
- What: A participant with tetraplegia continuously controlled three finger groups (four degrees of freedom), acquiring 76 targets per minute. Finger positions then flew a virtual quadcopter through obstacle courses, the participant's top restorative priority, and he reported a sense of recreation and social connection.
- How: Intracortical BCI decoding three independent finger groups, then mapping finger positions to game controls.
- Paper: https://doi.org/10.1038/s41591-024-03341-8 (Nature Medicine) doi:10.1038/s41591-024-03341-8
- Page: https://pubmed.ncbi.nlm.nih.gov/39833405/

#### CONVOY Study: Neuralink robotic-arm control — Neuralink; Barrow Neurological Institute (2025)
- Type: Clinical trial · Access: Invasive · Systems: Human, Robot / body
- Idea: The same cursor implant, now driving a physical arm.
- What: Neuralink launched the CONVOY study in November 2024 to test whether people with a Telepathy implant can control an assistive robotic arm. In November 2025 Barrow Neurological Institute released a video of a participant controlling the arm by thought; Neuralink posted 'Robotic Arm Embodiment to Restore Physical Autonomy' in December 2026.
- Note: Company and hospital reports, investigational; no peer-reviewed results yet.
- Video: https://www.youtube.com/watch?v=efeABhKBKg4
- Page: https://neuralink.com/updates/convoy-study-launch/

#### From monkeys to humans: observation-based EMG brain-computer interface decoders for humans with paralysis — Fabio Rizzoglio, Ege Altan, Xuan Ma, Kevin L. Bodkin … Lee E. Miller (2023)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Human, Macaque
- Idea: Borrow a monkey's muscles as the training target for a paralysed person's decoder.
- What: Because a paralysed BCI user cannot produce muscle activity, the team trained decoders to predict a monkey's EMG from a human user's motor-cortex activity. In a second approach, an EMG decoder trained only on monkey data was transferred to the human by aligning low-dimensional latent dynamics with canonical correlation analysis.
- How: Human iBCI and monkey recordings during similar movements; direct and CCA-aligned latent transfer.
- Note: Listed in Digital Neural Transfer as rizzoglio2022 (the bioRxiv preprint 'Monkey-to-human transfer of brain-computer interface decoders').
- Paper: https://doi.org/10.1088/1741-2552/ad038e (Journal of Neural Engineering) doi:10.1088/1741-2552/ad038e
- Page: https://pubmed.ncbi.nlm.nih.gov/37844567/

#### High performance communication by people with paralysis using an intracortical brain-computer interface — Chethan Pandarinath, Paul Nuyujukian, Christine H. Blabe, Brittany L. Sorice … Jaimie M. Henderson (2017)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Human
- Idea: Point-and-click typing from motor cortex becomes fast enough to matter.
- What: Three BrainGate participants with paralysis typed by moving and clicking a decoded cursor. Typing rates beat previous intracortical BCIs by a factor of 1.4–4.2 and information throughput by 2.2–4.0.
- How: Intracortical cursor decoders built on earlier pre-clinical and clinical decoder designs, tested on typing tasks.
- Paper: https://doi.org/10.7554/eLife.18554 (eLife) doi:10.7554/eLife.18554
- Video: https://www.youtube.com/watch?v=9oka8hqsOzg
- Page: https://pubmed.ncbi.nlm.nih.gov/28220753/

#### High-performance neuroprosthetic control by an individual with tetraplegia — Jennifer L. Collinger, Brian Wodlinger, John E. Downey, Wei Wang … Andrew B. Schwartz (2013)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Human, Robot / body
- Idea: Seven-dimensional arm control from motor cortex, learned in days.
- What: A 52-year-old woman with tetraplegia received two 96-channel arrays in motor cortex and learned to control an anthropomorphic arm with seven degrees of freedom. She moved it freely on the second day of training; after 13 weeks her success rate on reaching tasks was 91.6% (chance 6.2%), and completion time fell from 148 s to 112 s.
- How: Two 96-channel intracortical arrays in motor cortex; 13 weeks of training on 7-D arm control.
- Paper: https://doi.org/10.1016/S0140-6736(12)61816-9 (The Lancet) doi:10.1016/S0140-6736(12)61816-9
- Video: https://www.youtube.com/watch?v=76lIQtE8oDY
- Page: https://pubmed.ncbi.nlm.nih.gov/23253623/

#### Reach and grasp by people with tetraplegia using a neurally controlled robotic arm — Leigh R. Hochberg, Daniel Bacher, Beata Jarosiewicz, Nicolas Y. Masse … John P. Donoghue (2012)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Human, Robot / body
- Idea: A few dozen neurons, years after injury, can still steer a robot arm through 3D space.
- What: Two people with long-standing tetraplegia used signals from a small population of motor-cortex neurons, recorded with a 96-channel array, to make three-dimensional reach and grasp movements with a robotic arm. One participant, implanted five years earlier, used the arm to drink coffee from a bottle.
- How: BrainGate2 trial; a 96-channel array in M1 drives a robotic arm and hand.
- Note: Arm movements were slower and less accurate than an able-bodied person's.
- Paper: https://doi.org/10.1038/nature11076 (Nature) doi:10.1038/nature11076
- Video: https://www.youtube.com/watch?v=ogBX18maUiM
- Page: https://pubmed.ncbi.nlm.nih.gov/22596161/

#### Neuronal ensemble control of prosthetic devices by a human with tetraplegia — Leigh R. Hochberg, Mijail D. Serruya, Gerhard M. Friehs, Jon A. Mukand … John P. Donoghue (2006)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Human
- Idea: Intended hand movement still drives motor cortex years after paralysis, and that is enough to move a cursor.
- What: The first BrainGate participant (MN), three years after a spinal cord injury, had a 96-microelectrode array implanted in primary motor cortex. Decoded spiking gave him a 'neural cursor' to open simulated e-mail and operate a television, even while talking, and let him open and close a prosthetic hand.
- How: 96-microelectrode array in primary motor cortex; decoders turn ensemble spiking into cursor and device control.
- Note: One participant; the founding human paper of the BrainGate trials.
- Paper: https://doi.org/10.1038/nature04970 (Nature) doi:10.1038/nature04970
- Page: https://pubmed.ncbi.nlm.nih.gov/16838014/

### Speech & handwriting

Neuroprostheses that restore speech, inner speech and writing.

#### A 72-Hour Engineering Sprint for Translating Thought to Speech — Neuralink (2026)
- Type: Demo · Access: Invasive · Systems: Human
- Idea: A speech BCI becomes usable day to day through interface details that can only be found by building next to the person who uses it.
- What: Neuralink engineers spent 72 hours at the home of a participant in the company's VOICE study, prototyping speech-BCI features and testing each one with him. They built neural voice activity detection that starts and stops decoding without a button press, real-time visualisations of implant signals, a 'Hey Neuralink' trigger for a Grok computer-use agent, an iOS keyboard that routes BCI dictation into any app, a faster editing flow, a lock-screen entry point, and phone-call integration that injects BCI-generated speech into the call's microphone stream, all around the Bloom mobile app.
- Note: Company engineering post of 29 Oct 2026 with screen recordings; it reports no decoding accuracy or speed, and results of the VOICE study itself remain unpublished.
- Page: https://neuralink.com/updates/72-hour-voice-hackathon/

#### Few-Shot Cross-Day Neural Decoding of Attempted Handwriting — Yue Chen, Menghan Li, Tatsuo S. Okubo (2026)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Human
- Idea: Train the decoder backbone on pooled sessions first, then meta-learn a small input aligner that adapts to a new day from a few sentences.
- What: FALCON H2 is a few-shot benchmark for decoding attempted handwriting from one participant's intracortical recordings, with three calibration sentences per held-out session. The authors compare the usual joint training with session-specific input layers against a two-stage alternative. A GRU trained on pooled sessions with no session-specific layers cuts word error rate after language-model decoding from 26.99% to 12.10% without using calibration labels. Freezing that backbone and meta-learning the initialisation of a compact input aligner (a MAML variant) reaches 7.41% with three calibration sentences.
- How: A GRU decoder trained on pooled sessions without session-specific layers; a frozen backbone plus a MAML variant for a compact input aligner; evaluated on FALCON H2 with three calibration sentences per held-out session.
- Note: CC BY 4.0; the arXiv comment says it is accepted at NeurIPS 2026. One participant and one task, as the authors state. It addresses the day-to-day drift that the handwriting BCI (willett-2021-handwriting-bci) has to be recalibrated for.
- Paper: https://arxiv.org/abs/2612.25948 (NeurIPS 2026)
- Code: https://github.com/CIBR-Okubo-Lab/FALCON_H2

#### CorticAll: A Universal Intracortical Decoder For Communication BCIs — Michal Olak, Margarida Sousa, Tommaso Boccato, … Matteo Ferrante (2026)
- Type: Paper · Status: Preprint · Access: Invasive · Systems: Human, Brain model
- Idea: Pool the scarce implant recordings of different people and tasks into a single decoder.
- What: CorticAll is one decoder for four ways of communicating through an implant: speech, handwriting, typing and cursor control. It accepts any number and placement of electrodes and was trained with supervision on 11 datasets from 7 participants, covering four cortical regions and 173 hours. After fine-tuning it had lower error than published results on 7 of the 8 datasets with a comparator; a new participant still needed calibration.
- How: A shared channel tokeniser, channel identity embeddings and a cross-attention mixer map heterogeneous arrays to a fixed-size representation.
- Note: Handling all four modalities in one model costs some accuracy. Seven participants in total.
- Paper: https://arxiv.org/abs/2612.30820 (arXiv preprint)
- Page: https://arxiv.org/abs/2612.30820

#### Adapting Pretrained ASR Models for Brain-to-Text Decoding — Joseph T. Costello, Prateeksunder C. Pinchi, Matthew S. Willsey (2026)
- Type: Paper · Status: Preprint · Access: Invasive · Systems: Human, Speech / audio model
- Idea: A model that learned to hear can be taught to listen to motor cortex.
- What: Whisper-NEURAL adapts Whisper, a speech recogniser pretrained on 680,000 hours of audio and text, to read attempted speech from intracortical recordings. Instead of decoding phonemes and then applying a language model, it goes from neural activity to words end to end. On two public datasets (participants T15 and T12) it performed comparably to earlier high-performing cascaded systems, and it could also re-rank candidate sentences to lower word error.
- How: Domain adaptation and auxiliary objectives applied to a pretrained encoder–decoder speech model.
- Note: The authors call these results preliminary. arXiv default licence, so no figure is shown.
- Paper: https://arxiv.org/abs/2612.37829 (arXiv preprint)
- Page: https://arxiv.org/abs/2612.37829

#### A high-performance language neuroprosthesis using precentral gyrus activity — Zachery M. Fogg, Nicholas S. Card, Jeremy D. Yeaton, … Sergey D. Stavisky (2026)
- Type: Paper · Status: Preprint · Access: Invasive · Systems: Human, Language model
- Idea: Decode what a person means, not only the sounds they are trying to make.
- What: A man with ALS and severe dysarthria, with 256 microelectrodes in the left precentral gyrus, used a decoder that maps neural activity to language-model sentence embeddings instead of phonemes. The embeddings grouped held-out sentences and words by meaning and picked the right sentence among about 122,000 candidates 88% of the time. In closed-loop use he rated the generated text as conveying his intended meaning on 87% of sentence trials.
- How: An encoder maps multi-electrode activity to LLM sentence embeddings; a generative decoder turns them back into text.
- Note: Invasive, one participant (BrainGate2, T15) whose language is intact; it has not been tested in people with aphasia, the group it is meant for. No openly licensed image yet.
- Paper: https://arxiv.org/abs/2612.46087 (arXiv preprint)
- Page: https://arxiv.org/abs/2612.46087

#### Beta activity gates speech production in millimeter-scale articulatory patches in the human primary motor cortex — Joshua Miles Diamond, Miles Mahon, Jacqueline Dister, … Benjamin L. Grannan (2026)
- Type: Paper · Status: Preprint · Access: Invasive · Systems: Human
- Idea: Speech cortex is a mosaic of millimetre patches, with a rhythm that holds the gate until you speak.
- What: Three people repeated sentences during awake brain surgery while a dense thin-film array recorded from their motor cortex. Where in the mouth a consonant is formed could be decoded in all three, and the information sat in patches a few millimetres wide. Beta rhythms were higher while people took in the sentence, and during speech fell most where articulation was represented.
- How: High-density thin-film cortical surface recordings during sentence repetition, with decoding of place of articulation.
- Note: Three participants, and several authors work at Precision Neuroscience. That beta acts as a gate is the authors' interpretation. The licence does not allow adapted figures, so no image.
- Paper: https://www.biorxiv.org/content/10.64898/2026.12.29.777036v1 (bioRxiv (preprint)) doi:10.64898/2026.12.29.777036
- Page: https://www.biorxiv.org/content/10.64898/2026.12.29.777036v1

#### A streaming brain-to-voice neuroprosthesis to restore naturalistic communication — Kaylo T. Littlejohn, Cheol Jun Cho, Jessie R. Liu, Alexander B. Silva … Gopala K. Anumanchipalli (2025)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Human, Speech / audio model
- Idea: Speech BCIs move from sentence-at-a-time to streaming, like a real conversation.
- What: Recurrent neural network transducer models turned high-density speech-cortex recordings from a participant with anarthria into a continuous stream of fluent, large-vocabulary speech in her pre-injury voice, decoding in 80-ms increments. The framework also worked with single-unit recordings and electromyography.
- How: ECoG; streaming RNN-T decoder with implicit speech detection.
- Paper: https://doi.org/10.1038/s41593-025-01905-6 (Nature Neuroscience) doi:10.1038/s41593-025-01905-6
- Video: https://www.youtube.com/watch?v=MGSoKGGbbXk
- Page: https://pubmed.ncbi.nlm.nih.gov/40164740/

#### An instantaneous voice-synthesis neuroprosthesis — Maitreyee Wairagkar, Nicholas S. Card, Tyler Singer-Clark, Xianda Hou … Sergey D. Stavisky (2025)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Human, Speech / audio model
- Idea: From brain-to-text to brain-to-voice: you hear yourself as you speak, with intonation.
- What: Decoding 256 microelectrodes in the ventral precentral gyrus of a man with ALS, the system synthesized his voice instantaneously with closed-loop audio feedback rather than producing text. It also decoded paralinguistic features, so he could change intonation and sing short melodies in real time.
- How: Neural decoder trained without ground-truth speech; synthesized voice played back as closed-loop audio feedback.
- Note: Invasive, 1 participant. A 2026 bioRxiv follow-up, 'Brain2voice 2.0' (Wairagkar et al.), reports listener word error rate of 5.24% versus 43.75% for the previous state of the art (preprint).
- Paper: https://doi.org/10.1038/s41586-025-09127-3 (Nature) doi:10.1038/s41586-025-09127-3
- Video: https://www.youtube.com/watch?v=JQEXpsjK40g
- Page: https://pubmed.ncbi.nlm.nih.gov/40506548/

#### Inner speech in motor cortex and implications for speech neuroprostheses — Erin M. Kunz, Benyamin Abramovich Krasa, Foram Kamdar, Donald T. Avansino … Francis R. Willett (2025)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Human
- Idea: If a speech BCI can hear your inner voice, it needs a lock — and this paper builds one.
- What: Multi-unit recordings from four participants showed that inner speech is robustly represented in motor cortex and that imagined sentences can be decoded in real time. Inner and attempted speech were highly correlated but separable along a 'motor-intent' dimension; some free-form inner speech (during sequence recall and counting) could be decoded, and the authors demonstrate strategies that stop a speech BCI from decoding private inner speech.
- How: Multi-unit recordings from motor cortex; real-time decoding of imagined sentences; safeguards against unintended decoding.
- Note: Invasive, 4 participants; raises mental-privacy questions taken up in the society field.
- Paper: https://doi.org/10.1016/j.cell.2025.06.015 (Cell) doi:10.1016/j.cell.2025.06.015
- Page: https://pubmed.ncbi.nlm.nih.gov/40816265/

#### A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages — Alexander B. Silva, Jessie R. Liu, Sean L. Metzger, Ilina Bhaya-Grossman … Edward F. Chang (2024)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Human, Language model
- Idea: The mouth's motor code is shared across languages, so one decoder can speak two.
- What: ECoG from a Spanish–English bilingual with vocal-tract and limb paralysis was decoded into sentences in either language without him choosing the language. Decoding relied on articulatory representations shared across languages, and data recorded in one language improved decoding in the other.
- How: ECoG; syllable classifier shared between English and Spanish plus language models for each.
- Paper: https://doi.org/10.1038/s41551-024-01207-5 (Nature Biomedical Engineering) doi:10.1038/s41551-024-01207-5
- Page: https://pubmed.ncbi.nlm.nih.gov/38769157/

#### An Accurate and Rapidly Calibrating Speech Neuroprosthesis — Nicholas S. Card, Maitreyee Wairagkar, Carrina Iacobacci, Xianda Hou … David M. Brandman (2024)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Human
- Idea: A speech BCI that works on day one and keeps working for months of daily conversation.
- What: A 45-year-old man with ALS received four arrays (256 electrodes) in left ventral precentral gyrus. On the first day of use the system reached 99.6% accuracy on a 50-word vocabulary after 30 minutes of calibration, and 90.2% on 125,000 words the next day; it sustained 97.5% accuracy over 8.4 months, and he used it for more than 248 hours of conversation at about 32 words per minute.
- How: Four microelectrode arrays (256 electrodes); decoded words shown on screen and spoken with text-to-speech in his pre-ALS voice.
- Note: Invasive, 1 participant (Casey Harrell); UC Davis Neuroprosthetics Lab, BrainGate2.
- Paper: https://doi.org/10.1056/NEJMoa2314132 (The New England Journal of Medicine) doi:10.1056/NEJMoa2314132
- Video: https://www.youtube.com/watch?v=thPhBDVSxz0
- Page: https://pubmed.ncbi.nlm.nih.gov/39141853/

#### Representation of internal speech by single neurons in human supramarginal gyrus — Sarah K. Wandelt, David A. Bjånes, Kelsie Pejsa, Brian Lee … Richard A. Andersen (2024)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Human
- Idea: Inner speech can be read outside motor cortex, in a region tied to phonetics.
- What: Two participants with tetraplegia, implanted in supramarginal gyrus (SMG) and S1, internally spoke six words and two pseudowords. SMG neurons represented internal and vocalized speech; an online internal-speech BMI reached 79% and 23% accuracy for the two participants (chance 12.5%), while S1 responded only to vocalized speech.
- How: Microelectrode arrays in SMG and S1; single-neuron tuning and linear classifiers, offline and online.
- Note: Invasive, 2 participants, 8-word vocabulary; Caltech (Andersen lab).
- Paper: https://doi.org/10.1038/s41562-024-01867-y (Nature Human Behaviour) doi:10.1038/s41562-024-01867-y
- Page: https://pubmed.ncbi.nlm.nih.gov/38740984/

#### A high-performance neuroprosthesis for speech decoding and avatar control — Sean L. Metzger, Kaylo T. Littlejohn, Alexander B. Silva, David A. Moses … Edward F. Chang (2023)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Human, Speech / audio model
- Idea: A BCI that gives back not just words, but a voice and a face.
- What: High-density surface recordings from a woman with severe limb and vocal paralysis drove three outputs at once: text (median 78 words per minute, 25% word error rate), synthesized speech personalized to her pre-injury voice, and a talking facial avatar that also made non-speech gestures. Decoders reached high performance with less than two weeks of training.
- How: High-density ECoG over speech cortex; deep-learning models for text, speech audio and avatar animation.
- Note: Invasive, 1 participant (Ann).
- Paper: https://doi.org/10.1038/s41586-023-06443-4 (Nature) doi:10.1038/s41586-023-06443-4
- Video: https://www.youtube.com/watch?v=vL7yMn6kiMg
- Page: https://pubmed.ncbi.nlm.nih.gov/37612505/

#### A high-performance speech neuroprosthesis — Francis R. Willett, Erin M. Kunz, Chaofei Fan, Donald T. Avansino … Jaimie M. Henderson (2023)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Human
- Idea: Spikes from a small patch of cortex are enough for large-vocabulary speech.
- What: A participant who could no longer speak intelligibly because of ALS used intracortical arrays to produce text from attempted speech. Word error rate was 9.1% on a 50-word vocabulary and 23.8% on a 125,000-word vocabulary, at 62 words per minute, 3.4 times the previous record.
- How: Intracortical microelectrode arrays; neural decoding of attempted speech into text with a language model.
- Note: Invasive, 1 participant (T12).
- Paper: https://doi.org/10.1038/s41586-023-06377-x (Nature) doi:10.1038/s41586-023-06377-x
- Page: https://pubmed.ncbi.nlm.nih.gov/37612500/

#### High-performance brain-to-text communication via handwriting — Francis R. Willett, Donald T. Avansino, Leigh R. Hochberg, Jaimie M. Henderson, Krishna V. Shenoy (2021)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Human
- Idea: Complex, curvy movements are easier to decode than straight cursor moves, so 'write' instead of 'point'.
- What: A participant whose hand was paralysed by spinal cord injury imagined writing letters; a recurrent neural network decoded motor-cortex activity into text in real time. He typed 90 characters per minute with 94.1% raw online accuracy (over 99% offline with autocorrect), close to typical smartphone typing for his age group (115 characters per minute).
- How: Intracortical recording in motor cortex; recurrent neural network decoder of attempted handwriting.
- Note: Invasive, 1 participant (T5).
- Paper: https://doi.org/10.1038/s41586-021-03506-2 (Nature) doi:10.1038/s41586-021-03506-2
- Video: https://www.youtube.com/watch?v=mLF7B1Bwi4E
- Page: https://pubmed.ncbi.nlm.nih.gov/33981047/

#### Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria — David A. Moses, Sean L. Metzger, Jessie R. Liu, Gopala K. Anumanchipalli … Edward F. Chang (2021)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Human
- Idea: The first words decoded directly from the cortex of a person who cannot speak.
- What: A man unable to articulate speech after a brainstem stroke had a high-density ECoG array placed over speech sensorimotor cortex. Over 48 sessions (22 hours) with a 50-word vocabulary, sentences were decoded in real time at a median 15.2 words per minute with a 25.6% word error rate, using signals that stayed stable over 81 weeks.
- How: Subdural high-density ECoG; deep-learning word detection and classification plus a next-word language model.
- Paper: https://doi.org/10.1056/NEJMoa2027540 (The New England Journal of Medicine) doi:10.1056/NEJMoa2027540
- Video: https://www.youtube.com/watch?v=Jvhnp2AETNY
- Page: https://pubmed.ncbi.nlm.nih.gov/34260835/

### Brain–spine & restoring movement

Digital bridges that reconnect the brain to the body.

#### Walking naturally after spinal cord injury using a brain-spine interface — Henri Lorach, Andrea Galvez, Valeria Spagnolo, Felix Martel … Grégoire Courtine (2023)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Human
- Idea: Read the intention to walk from the cortex, write it into the spinal cord below the injury.
- What: A 'digital bridge' linked fully implanted cortical recording to epidural stimulation of the lumbar spinal cord, letting a man with chronic tetraplegia stand, walk, climb stairs and cross complex terrain with natural control. The interface calibrated in minutes, stayed reliable for a year including home use, and rehabilitation with it let him walk with crutches even when it was switched off.
- How: Fully implanted cortical recording linked to analogue modulation of epidural spinal-cord stimulation.
- Note: Invasive, 1 participant (Gert-Jan Oskam).
- Paper: https://doi.org/10.1038/s41586-023-06094-5 (Nature) doi:10.1038/s41586-023-06094-5
- Video: https://www.youtube.com/watch?v=dfDatjPZjJU
- Page: https://pubmed.ncbi.nlm.nih.gov/37225984/

#### Restoration of reaching and grasping movements through brain-controlled muscle stimulation in a person with tetraplegia: a proof-of-concept demonstration — A. Bolu Ajiboye, Francis R. Willett, Daniel R. Young, William D. Memberg … Robert F. Kirsch (2017)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Human
- Idea: Not a robot arm: the person's own arm, reanimated by the brain's command.
- What: A 53-year-old man with a C4 spinal cord injury received two motor-cortex arrays and, months later, 36 percutaneous electrodes in his arm. Using his own cortical signals to drive functional electrical stimulation, he commanded single-joint and coordinated multi-joint movements of his own paralysed arm and hand.
- How: BrainGate2 iBCI plus implanted FES and a motorised arm support.
- Paper: https://doi.org/10.1016/S0140-6736(17)30601-3 (The Lancet) doi:10.1016/S0140-6736(17)30601-3
- Page: https://pubmed.ncbi.nlm.nih.gov/28363483/

#### Restoring cortical control of functional movement in a human with quadriplegia — Chad E. Bouton, Ammar Shaikhouni, Nicholas V. Annetta, Marcia A. Bockbrader … Ali R. Rezai (2016)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Human
- Idea: An electronic 'neural bypass' around the injured spinal cord.
- What: Machine-learning decoders turned motor-cortex activity of a man with cervical spinal cord injury into patterns for a high-resolution neuromuscular stimulation sleeve on his forearm. He achieved continuous cortical control of six wrist and hand motions and isolated finger movements, and his motor impairment improved from C5–C6 to C7–T1 level when using the system.
- How: Chronic intracortical array in motor cortex; machine-learning decoders drive a custom neuromuscular stimulation system.
- Note: Invasive, 1 participant (Ian Burkhart); Battelle and Ohio State.
- Paper: https://doi.org/10.1038/nature17435 (Nature) doi:10.1038/nature17435
- Video: https://www.youtube.com/watch?v=60fAjaRfwnU
- Page: https://pubmed.ncbi.nlm.nih.gov/27074513/

### Non-invasive BCIs

EEG, MEG and wearable interfaces without surgery.

#### A generic non-invasive neuromotor interface for human-computer interaction — Patrick Kaifosh, Thomas R. Reardon, CTRL-labs at Reality Labs (2025)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human
- Idea: Read the motor command at the wrist instead of the brain, and scale it to everyone.
- What: Meta's CTRL-labs built a surface-EMG wristband and collected training data from thousands of participants to train decoders that generalize across people without per-user calibration. Test users reached 0.66 target acquisitions per second in continuous navigation, 0.88 gesture detections per second, and handwriting at 20.9 words per minute.
- How: sEMG wristband; large-scale data collection; generic deep decoders for gestures, cursor and handwriting.
- Note: Peripheral neural signals (muscle), not brain activity; included as the consumer-scale end of non-invasive neural input.
- Paper: https://doi.org/10.1038/s41586-025-09255-w (Nature) doi:10.1038/s41586-025-09255-w
- Page: https://pubmed.ncbi.nlm.nih.gov/40702190/

#### EEG-based brain-computer interface enables real-time robotic hand control at individual finger level — Yidan Ding, Chalisa Udompanyawit, Yisha Zhang, Bin He (2025)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Robot / body
- Idea: Scalp EEG reaches individual fingers, a resolution once reserved for implants.
- What: 21 experienced able-bodied BCI users moved individual robotic fingers by executing or imagining finger movements. A fine-tuned deep network decoded scalp EEG in real time with 80.56% accuracy for two-finger and 60.61% for three-finger motor imagery.
- How: Movement execution and motor imagery of individual fingers; deep neural network decoder with fine-tuning.
- Paper: https://doi.org/10.1038/s41467-025-61064-x (Nature Communications) doi:10.1038/s41467-025-61064-x
- Page: https://pubmed.ncbi.nlm.nih.gov/40588517/

#### Control of a two-dimensional movement signal by a noninvasive brain-computer interface in humans — Jonathan R. Wolpaw, Dennis J. McFarland (2004)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human
- Idea: Multidimensional control without surgery, by letting the algorithm and the user adapt to each other.
- What: Using scalp EEG rhythms and an adaptive algorithm, people including those with spinal cord injuries achieved two-dimensional point-to-point cursor control. Movement time, precision and accuracy were comparable to invasive BCIs reported in monkeys at the time.
- How: Scalp EEG with an adaptive algorithm that focuses on the features each person controls best.
- Paper: https://doi.org/10.1073/pnas.0403504101 (PNAS) doi:10.1073/pnas.0403504101
- Page: https://pubmed.ncbi.nlm.nih.gov/15585584/

#### Talking off the top of your head: toward a mental prosthesis utilizing event-related brain potentials — L. A. Farwell, E. Donchin (1988)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human
- Idea: Attention alone, read as a scalp potential, can spell words.
- What: The original P300 speller: letters of a matrix flash in rows and columns, and the brain's P300 response to the attended letter, read from scalp EEG, selects it. It proposed event-related potentials as a 'mental prosthesis' for communication without movement.
- How: Rows and columns of a character matrix flash; the P300 evoked by the attended character is detected in EEG.
- Note: Founding paper of non-invasive BCI spelling; no open image available.
- Paper: https://doi.org/10.1016/0013-4694(88)90149-6 (Electroencephalography and Clinical Neurophysiology) doi:10.1016/0013-4694(88)90149-6
- Page: https://doi.org/10.1016/0013-4694(88)90149-6

### Devices, companies & trials

Implants, platforms and the clinical studies testing them.

#### Blackrock Neurotech — Blackrock Neurotech (2026)
- Type: Device / product · Access: Invasive · Systems: Human
- Idea: The quiet hardware layer under most of the landmark BCI papers.
- What: Blackrock Neurotech makes the Utah-array-based recording hardware used in most academic intracortical BCI studies, including BrainGate and the Pittsburgh touch-feedback work. The company reports 19+ years of human studies and more than 1,000 equipped labs.
- Note: Company page; numbers are company-reported.
- Video: https://www.youtube.com/watch?v=EZRidin6wZY
- Page: https://blackrockneurotech.com/

#### Telepathy | Neuralink — Neuralink (2026)
- Type: Clinical trial · Access: Invasive · Systems: Human
- Idea: Control a computer by imagining hand movements, now moving from feasibility to a pivotal trial.
- What: Telepathy is Neuralink's investigational implant (N1 Implant, placed by the R1 surgical robot) for controlling a computer by thought in people with paralysis. The trial page lists an early feasibility study in Canada, the UK and the US and, since November 2026, the FDA-approved LINK pivotal study in adults with ALS, which Neuralink calls the first pivotal trial of an implantable BCI in the United States; Neuralink reports more than 30 implanted participants in its feasibility studies.
- How: Wireless implant with thousands of electrodes on fine threads in motor cortex; cursor control calibrated by imagined hand movement.
- Note: Company page; Neuralink devices are investigational and not FDA-approved. Participant counts and speeds (e.g. 'over 10 BPS') are company-reported, not peer-reviewed.
- Video: https://www.youtube.com/watch?v=ugflD5MQjZQ
- Page: https://neuralink.com/trials/device-control/

#### Introducing Merge Labs — Merge Labs (2026)
- Type: Project / programme · Access: Non-invasive · Systems: Human
- Idea: A bet that the high-bandwidth BCI of the future is molecular and acoustic, not electrical.
- What: Merge Labs, co-founded by Sam Altman, came out of stealth in January 2026 with a seed round led by OpenAI. It aims to 'connect with neurons using molecules instead of electrodes' and to 'transmit and receive information using deep-reaching modalities like ultrasound', avoiding implants in brain tissue.
- Note: Company announcement; no device or data published. 'Less invasive' is the company's own framing; molecular approaches may require gene delivery.
- Video: https://www.youtube.com/watch?v=pikqK66AM_8
- Page: https://merge.io/blog

#### Paradromics and University of Michigan Complete First Connexus BCI Implantation — Paradromics; University of Michigan Health (2026)
- Type: Clinical trial · Access: Invasive · Systems: Human
- Idea: A high-channel-count wireless implant built for speech, entering human trials.
- What: The first participant in the Connect-One early feasibility study, a Michigan woman with difficulty speaking due to motor neuron disease, received Paradromics' Connexus BCI, an implantable high-density microelectrode array. The study will assess long-term use to restore speech and enable computer control; the FDA granted the investigational device exemption in November 2025, as reported.
- Note: Investigational device; company press release, one participant so far.
- Page: https://paradromics.com/news/paradromics-completes-first-human-brain-computer-interface-bci-implantation/

#### China's Beinao No.1 BCI System Completes 16 Implantations, Nationwide Hospital Trials Planned for 2027 — Academic Divisions of the Chinese Academy of Sciences (news) (2026)
- Type: Clinical trial · Access: Invasive · Systems: Human, Robot / body
- Idea: China's state-backed BCI programme moves from first implants to hospital roll-out.
- What: Beinao No.1, a semi-invasive BCI developed in Beijing, has completed 16 implantations, the longest over a year, with more than 55,000 hours of operation reported; patients have used it to move a robotic arm by thought. 36 implantations are planned for 2026, Beinao No.2 enters clinical validation in the second half of 2026, and pilot use in tertiary hospitals is planned for 2027.
- Note: News report citing Beijing Daily and an academician's talk; not peer-reviewed; no open image.
- Page: https://english.casad.cas.cn/newsroom/ma/202607/t20260706_1176268.html

#### Neuralink Completes First Surgery of LINK Pivotal Study — Neuralink (2026)
- Type: Clinical trial · Access: Invasive · Systems: Human
- Idea: An implanted BCI moves from feasibility studies to the kind of trial that can support approval.
- What: Neuralink reports that the first participant in its LINK Pivotal Study (NCT07990801) has received an implant. The study enrols people with ALS and examines computer control by thought. The operation was done by surgeons of The Miami Project to Cure Paralysis and the University of Miami Miller School of Medicine, a site with 10 earlier Neuralink implantations in feasibility studies.
- How: Company announcement of the first surgery in a registered pivotal trial.
- Note: Company-reported; no outcome data yet. The device is described in neuralink-2026-telepathy-device-control.
- Page: https://neuralink.com/updates/neuralink-completes-first-surgery-of-link-pivotal-study/

#### Layer 7-T cortical interface: FDA 510(k) clearance — Precision Neuroscience (2025)
- Type: Device / product · Access: Invasive · Systems: Human
- Idea: A brain interface that slides onto the cortex like a film, cleared for temporary use.
- What: The FDA cleared Precision Neuroscience's Layer 7-T, a thin-film cortical electrode array that sits on the brain surface without penetrating tissue, through the 510(k) pathway (K242618, decision 30 March 2025). Precision describes it as part of a removable, upgradable BCI and reports more than 100 implanted clinical-study patients.
- Note: Cleared as a cortical electrode for short-term use; the full wireless BCI remains investigational. Patient counts are company-reported.
- Page: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K242618

#### Brain-computer interface HID reference for connecting to Apple platforms — Apple (2025)
- Type: Tool / method · Systems: Human
- Idea: The BCI becomes an ordinary input device to the operating system, like a keyboard.
- What: Apple's reference tells BCI makers how to present their device to an iPhone or iPad as a human interface device, so system assistive features like Switch Control and AssistiveTouch treat neural signals as a dedicated accessibility input. The descriptor can send button presses, pointer movement and custom neural data, and supports bidirectional communication so the BCI can switch decoding models based on context. Synchron demonstrated the first thought-controlled iPad using it in August 2025.
- Note: A platform standard, not a study; any implanted or external BCI vendor can use it.
- Video: https://www.youtube.com/watch?v=YK8r5vdpozA
- Page: https://developer.apple.com/documentation/accessibility/brain-computer-interface-hid-reference-for-connecting-to-apple-platforms

#### Synchron Announces Brain Computer Interface Chat Feature Powered by OpenAI — Synchron (2024)
- Type: Demo · Access: Invasive · Systems: Human, Language model
- Idea: When each selection is expensive, a language model proposes and the brain chooses.
- What: Synchron added a chat feature built on OpenAI models that suggests replies a BCI user can pick while texting, taking text, audio and images as context. Mark, a 64-year-old with ALS implanted in August 2023, said it gives him 'choices of how you might respond'; the company says it shares no brain data with OpenAI.
- Note: Company announcement and press reports; raises questions of authorship and agency when an LLM drafts a BCI user's words.
- Page: https://www.cnbc.com/2024/07/16/neuralink-rival-synchron-is-using-openai-models-to-power-chat-feature.html

#### Synchron COMMAND early feasibility study — Synchron (2024)
- Type: Clinical trial · Access: Invasive · Systems: Human
- Idea: Safety first: a year of an implanted BCI in six people without serious device harm.
- What: COMMAND, the first FDA investigational-device-exemption study of a permanently implanted BCI, followed six people with severe paralysis for 12 months after Stentrode implantation. All six met the primary endpoint of freedom from device-related serious adverse events causing death or permanent increased disability; placement was reported accurate within 20 minutes. Data were presented at the 2024 Congress of Neurological Surgeons.
- Note: Company-reported results presented at a conference; not yet a peer-reviewed paper.
- Page: https://www.healio.com/news/neurology/20241004/no-serious-adverse-events-reported-with-synchron-braincomputer-interface-at-12-months

#### Motor neuroprosthesis implanted with neurointerventional surgery improves capacity for activities of daily living tasks in severe paralysis: first in-human experience — Thomas J. Oxley, Peter E. Yoo, Gil S. Rind, Stephen M. Ronayne … Nicholas L. Opie (2021)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Human
- Idea: Reach the brain through a blood vessel instead of a hole in the skull.
- What: Two people with ALS received Synchron's Stentrode, a stent-electrode array delivered through the veins into the superior sagittal sinus next to motor cortex, without opening the skull. Combined with an eye tracker, attempted-movement clicks let them text, shop online and manage finances; typing reached 13.81 and 20.10 correct characters per minute with about 93% click accuracy.
- How: Endovascular stent-electrode array; wireless ECoG-like signals decoded into mouse clicks.
- Note: Invasive but minimally so (endovascular); 2 participants.
- Paper: https://doi.org/10.1136/neurintsurg-2020-016862 (Journal of NeuroInterventional Surgery) doi:10.1136/neurintsurg-2020-016862
- Video: https://www.youtube.com/watch?v=7Fiaew7nDmE
- Page: https://pubmed.ncbi.nlm.nih.gov/33115813/

## Brain Stimulation & Writing

The other half of the two-way interface: writing into the brain. Visual and auditory prostheses, touch feedback, adaptive deep brain stimulation, decoded neurofeedback, memory and dream engineering, TMS, focused ultrasound and optogenetic writing.

### Visual prostheses

Evoking points of light, shapes and letters in visual cortex.

#### Orion Visual Cortical Prosthesis System — Cortigent (formerly Second Sight) (2026)
- Type: Device / product · Access: Invasive · Systems: Human
- Idea: Skip the eye entirely: camera in, cortex out.
- What: Orion combines a wearable camera, an external processor, a wireless implant and a 60-electrode array on the visual cortex, aiming to create useful visual perception without the eye or optic nerve. Cortigent reports that it completed a six-year US early feasibility study and holds FDA Breakthrough Device designation; it builds on the Argus II retinal prosthesis (more than 350 implants, marketed 2011–2019).
- Note: Company page; not approved for commercial sale.
- Page: https://cortigent.com/

#### Feasibility of cortical visual neuroprostheses for mobility in blind individuals — Leili Soo, Roberto Morollón Ruiz, Adrián Villamarin-Ortiz, … Eduardo Fernández (2026)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Human
- Idea: Artificial sight has to work on the move, and the first signs are that it can.
- What: Three blind volunteers with a 100-electrode array in the visual cortex were tested while they walked, not only while they sat. The current needed to evoke a spot of light did not differ significantly between sitting and walking, and could be estimated from neural activity on the move. Over repeated trials they walked faster while using the spots of light to find their way.
- How: Phosphene thresholds measured while sitting, standing and walking, plus controlled navigation tasks guided by cortical stimulation.
- Note: Three participants and controlled tasks: a feasibility result (NCT02983370). No openly licensed image.
- Paper: https://doi.org/10.1088/1741-2552/aec591 (Journal of Neural Engineering) doi:10.1088/1741-2552/aec591
- Page: https://pubmed.ncbi.nlm.nih.gov/43071988/

#### Subretinal Photovoltaic Implant to Restore Vision in Geographic Atrophy Due to AMD — Frank G. Holz, Yannick Le Mer, Mahiul M. K. Muqit, Lars-Olof Hattenbach … José-Alain Sahel (2025)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Human
- Idea: Write images into the surviving retina with infrared light instead of wires.
- What: PRIMA pairs a wireless subretinal photovoltaic implant with glasses that project near-infrared light onto it. In 38 people with geographic atrophy from AMD, 26 of the 32 assessed at 12 months (81%) had a clinically meaningful gain in visual acuity; 26 serious adverse events occurred in 19 participants, most resolving within two months. Science Corporation announced European approval to sell PRIMA in July 2026.
- How: Open-label multicentre single-group trial (PRIMAvera); visual acuity with and without the glasses at 6 and 12 months.
- Note: Retinal rather than cortical; funded by Science Corporation. European approval is company-reported; not FDA-approved as of 2026.
- Paper: https://doi.org/10.1056/NEJMoa2501396 (The New England Journal of Medicine) doi:10.1056/NEJMoa2501396
- Page: https://pubmed.ncbi.nlm.nih.gov/41124203/

#### Neuralink Receives Breakthrough Device Designation for Blindsight — Neuralink (2024)
- Type: Device / product · Access: Invasive · Systems: Human
- Idea: The same thread-electrode platform, turned from reading motor cortex to writing visual cortex.
- What: Blindsight is Neuralink's planned visual-cortex implant for people with vision impairment, aiming to 'bring back sight to those who have lost it'. The FDA granted it Breakthrough Device designation in September 2024; as of December 2026 Neuralink's trials page lists no Blindsight study and no human implant had been announced.
- Note: Company announcement only; no published data. Breakthrough designation is not approval; timelines given in public statements have slipped.
- Video: https://www.youtube.com/watch?v=FASMejN_5gs
- Page: https://neuralink.com/updates/neuralink-receives-breakthrough-device-designation-for-blindsight/

#### Visual percepts evoked with an intracortical 96-channel microelectrode array inserted in human occipital cortex — Eduardo Fernández, Arantxa Alfaro, Cristina Soto-Sánchez, Pablo Gonzalez-Lopez … Richard A. Normann (2021)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Human
- Idea: Points of light written into visual cortex, one electrode at a time, start to add up to letters.
- What: A 57-year-old woman with complete blindness had a 96-electrode Utah array in visual cortex for six months. Single-electrode thresholds averaged 66.8 μA and stayed stable; stimulating several electrodes together lowered thresholds and evoked discriminable phosphenes, letting her identify some letters and recognize object boundaries. Implantation and removal had no complications.
- How: Intracortical microstimulation through a Utah array in occipital cortex; psychophysical mapping of phosphenes.
- Note: Invasive, 1 participant (Berna Gómez), Miguel Hernández University with the University of Utah.
- Paper: https://doi.org/10.1172/JCI151331 (Journal of Clinical Investigation) doi:10.1172/JCI151331
- Page: https://pubmed.ncbi.nlm.nih.gov/34665780/

#### Dynamic Stimulation of Visual Cortex Produces Form Vision in Sighted and Blind Humans — Michael S. Beauchamp, Denise Oswalt, Ping Sun, Brett L. Foster … Daniel Yoshor (2020)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Human
- Idea: Draw letters on the cortex the way you trace them on someone's palm.
- What: Instead of lighting many phosphenes at once like pixels, the team traced shapes across visual cortex by stimulating electrodes in a dynamic sequence. Sighted and blind participants recognized letter shapes predicted by the brain's map of visual space, and blind participants recognized up to 86 forms per minute.
- How: Electrical stimulation of visual-cortex electrodes in dynamic sequences that trace a shape; participants report the form.
- Paper: https://doi.org/10.1016/j.cell.2020.04.033 (Cell) doi:10.1016/j.cell.2020.04.033
- Video: https://www.youtube.com/watch?v=PYsq5r3-elg
- Page: https://pubmed.ncbi.nlm.nih.gov/32413298/

#### Shape perception via a high-channel-count neuroprosthesis in monkey visual cortex — Xing Chen, Feng Wang, Eduardo Fernandez, Pieter R. Roelfsema (2020)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Macaque
- Idea: Scale a visual prosthesis to a thousand channels and letters appear.
- What: A 1024-channel prosthesis in V1 and V4 of monkeys elicited phosphenes on hundreds of electrodes, located where the stimulated neurons' receptive fields predicted. Stimulating several electrodes together created patterns that the monkeys immediately recognized as simple shapes, motions or letters.
- How: 1024 electrodes in V1 and V4; electrical microstimulation with behavioural report.
- Note: Animal study; no open image available.
- Paper: https://doi.org/10.1126/science.abd7435 (Science) doi:10.1126/science.abd7435
- Video: https://www.youtube.com/watch?v=Jw-og-3-eTI
- Page: https://pubmed.ncbi.nlm.nih.gov/33273097/

### Touch & sensory feedback

Letting prosthetic and robotic hands feel.

#### Developing a sensory representation of an artificial body part — Lucy Dowdall, Maria Molina-Sanchez, Giulia Dominijanni, … Tamar R. Makin (2026)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Robot / body
- Idea: The body map has room for a finger you were not born with.
- What: Can the brain feel through a robotic extra finger that has no sensors of its own? Participants wearing the device could tell haptic properties apart from the indirect touch it passes to the body. fMRI showed a distinct, topographically organised representation of the robotic digit, and after seven days of training it became more similar to that of the biological fingers.
- How: Haptic discrimination tests and representational similarity analysis of fMRI before and after seven days of training.
- Note: The touch is indirect, carried by the device pressing on the body; nothing is stimulated in the brain.
- Paper: https://doi.org/10.1038/s41467-026-79436-2 (Nature Communications) doi:10.1038/s41467-026-79436-2
- Page: https://pmc.ncbi.nlm.nih.gov/articles/PMC13895299/

#### Tactile edges and motion via patterned microstimulation of the human somatosensory cortex — Giacomo Valle, Ali H. Alamri, John E. Downey, Robin Lienkämper … Sliman J. Bensmaia (2025)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Human
- Idea: From buzzes to shapes: patterned stimulation writes edges and motion onto the skin.
- What: Delivering microstimulation through several S1 electrodes with spatially patterned projected fields evoked the feeling of edges; more complex patterns encoded arbitrary tactile shapes. Spatiotemporal sequences produced a sense of motion across the skin whose speed and direction could be controlled, improving participants' use of brain-controlled bionic hands.
- How: Multi-electrode ICMS in S1 designed from the known encoding of tactile features.
- Paper: https://doi.org/10.1126/science.adq5978 (Science) doi:10.1126/science.adq5978
- Video: https://www.youtube.com/watch?v=75xslbT4QoU
- Page: https://pubmed.ncbi.nlm.nih.gov/39818881/

#### A brain-computer interface that evokes tactile sensations improves robotic arm control — Sharlene N. Flesher, John E. Downey, Jeffrey M. Weiss, Christopher L. Hughes … Robert A. Gaunt (2021)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Human, Robot / body
- Idea: Closing the loop with touch doubles the speed of a brain-controlled hand.
- What: A bidirectional BCI recorded motor cortex to drive a robotic arm and wrote tactile sensations into somatosensory cortex via microstimulation. With touch added to vision, the participant halved his trial times on a clinical upper-limb test (median 20.9 s to 10.2 s), mainly by spending less time trying to grasp.
- How: Motor-cortex decoding plus intracortical microstimulation of somatosensory cortex; timed clinical upper-limb assessment.
- Note: Invasive, 1 participant.
- Paper: https://doi.org/10.1126/science.abd0380 (Science) doi:10.1126/science.abd0380
- Video: https://www.youtube.com/watch?v=EZRidin6wZY
- Page: https://pubmed.ncbi.nlm.nih.gov/34016775/

#### Intracortical microstimulation of human somatosensory cortex — Sharlene N. Flesher, Jennifer L. Collinger, Stephen T. Foldes, Jeffrey M. Weiss … Robert A. Gaunt (2016)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Human
- Idea: The first artificial touch written directly into the human cortex.
- What: Microstimulation in the hand area of somatosensory cortex in a man with long-term spinal cord injury evoked tactile sensations felt on specific locations of his hand, laid out somatotopically. Many felt natural (including pressure), appeared at low amplitudes, stayed stable for months, and grew in intensity with stimulus amplitude.
- How: Microelectrode arrays in S1 hand area; psychophysics of evoked percepts.
- Note: Invasive, 1 participant (Nathan Copeland).
- Paper: https://doi.org/10.1126/scitranslmed.aaf8083 (Science Translational Medicine) doi:10.1126/scitranslmed.aaf8083
- Video: https://www.youtube.com/watch?v=75xslbT4QoU
- Page: https://pubmed.ncbi.nlm.nih.gov/27738096/

#### Restoring natural sensory feedback in real-time bidirectional hand prostheses — Stanisa Raspopovic, Marco Capogrosso, Francesco Maria Petrini, Marco Bonizzato … Silvestro Micera (2014)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Human, Robot / body
- Idea: Feel through a prosthetic hand by writing into the nerves that once served the real one.
- What: Intrafascicular electrodes in the median and ulnar nerves of an amputee delivered near-natural sensations driven by sensors on a robotic hand, while his grasp intentions were decoded in real time. Without seeing or hearing, he modulated grip force across three levels and identified the stiffness and shape of three objects.
- How: Transversal multichannel intrafascicular electrodes in median and ulnar nerves; stimulation driven by prosthesis sensors.
- Note: Peripheral nerve rather than brain; invasive, 1 participant (EPFL / Scuola Superiore Sant'Anna).
- Paper: https://doi.org/10.1126/scitranslmed.3006820 (Science Translational Medicine) doi:10.1126/scitranslmed.3006820
- Video: https://www.youtube.com/watch?v=QtPs8d4JbwY
- Page: https://pubmed.ncbi.nlm.nih.gov/24500407/

### Hearing

Cochlear and brainstem implants that turn sound into stimulation.

#### Multichannel optical cochlear implants enable spectrally distinct auditory activity — Niels Albrecht, Elisabeth Koert, Anna Vavakou, Lennart Roos … Tobias Moser (2026)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Other animals
- Idea: Light can be focused where current spreads, so optogenetic cochlear implants could hear in finer pitch.
- What: Gerbils expressing the channelrhodopsin ChReef in spiral ganglion neurons were stimulated with optical cochlear implants of 5–10 green LEDs. Recordings in the inferior colliculus showed tonotopically ordered, spectrally distinct activity that resembled acoustic stimulation more closely than electrical implants did, with thresholds below 200 nJ.
- How: AAV-delivered ChReef in gerbil SGNs; LED-based oCIs versus acoustic and electrical stimulation; linear discriminant analysis.
- Note: Animal study on the way to a clinical optical cochlear implant (Moser lab, Göttingen).
- Paper: https://doi.org/10.1038/s44321-026-00541-2 (EMBO Molecular Medicine) doi:10.1038/s44321-026-00541-2
- Page: https://pubmed.ncbi.nlm.nih.gov/42918880/

#### Assessment of Speech Understanding After Cochlear Implantation in Adult Hearing Aid Users: A Nonrandomized Controlled Trial — Craig A. Buchman, Jacques A. Herzog, Jonathan L. McJunkin, Cameron C. Wick … CI532 Study Group (2020)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Human
- Idea: Even for older adults who still use hearing aids, electrical hearing beats amplified hearing.
- What: At 13 US centres, 96 adult hearing-aid users (median age 71) received a cochlear implant in one ear. By six months, word scores in quiet rose by 40.5 percentage points and sentence scores in noise by 24.1; 87 of 96 (91%) had a clinically important improvement in the implanted ear.
- How: Multicentre prospective nonrandomized trial with repeated measures (CNC words, AzBio in noise).
- Paper: https://doi.org/10.1001/jamaoto.2020.1584 (JAMA Otolaryngology–Head & Neck Surgery) doi:10.1001/jamaoto.2020.1584
- Page: https://pubmed.ncbi.nlm.nih.gov/32857113/

#### Outcomes in nontumor adults fitted with the auditory brainstem implant: 10 years' experience — Vittorio Colletti, Robert Shannon, Marco Carner, Sheila Veronese … Liliana Colletti (2009)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Human
- Idea: Skip the ear and the nerve: write sound straight into the brainstem.
- What: When the auditory nerve is missing or destroyed, an auditory brainstem implant stimulates the cochlear nucleus directly. From 1997 to 2007, 112 patients in the authors' department received ABIs; adults without tumours scored 10–100% (average 59%) on open-set speech tests, while patients with tumours (neurofibromatosis type 2) averaged 10%.
- How: Retrospective case series with up to 10-year follow-up; open-set speech perception.
- Paper: https://doi.org/10.1097/MAO.0b013e3181a864f2 (Otology & Neurotology) doi:10.1097/MAO.0b013e3181a864f2
- Page: https://pubmed.ncbi.nlm.nih.gov/19546832/

#### Cochlear implants: system design, integration, and evaluation — Fan-Gang Zeng, Stephen Rebscher, William Harrison, Xiaoan Sun, Haihong Feng (2008)
- Type: Review / perspective · Status: Peer-reviewed · Access: Invasive · Systems: Human
- Idea: The proof that writing coarse electrical patterns into nerves can give people language.
- What: A systems review of the cochlear implant, 'the most successful neural prosthesis', which by 2008 had given partial hearing to more than 120,000 people, half of them children who could develop nearly normal language. It walks through the speech processor, radio-frequency link, receiver-stimulator and electrode array, and the safety and reliability issues that shaped them.
- How: Engineering review of cochlear implant subsystems and their evaluation.
- Paper: https://doi.org/10.1109/RBME.2008.2008250 (IEEE Reviews in Biomedical Engineering) doi:10.1109/RBME.2008.2008250
- Page: https://pubmed.ncbi.nlm.nih.gov/19946565/

### Adaptive & closed-loop DBS

Deep brain stimulation that adjusts to the brain's own state.

#### Medtronic earns U.S. FDA approval for the world's first Adaptive deep brain stimulation system for people with Parkinson's — Medtronic (2025)
- Type: Device / product · Access: Invasive · Systems: Human
- Idea: Closed-loop brain stimulation becomes a standard clinical product.
- What: The FDA approved Medtronic's BrainSense Adaptive DBS, which adjusts stimulation in real time from brain activity sensed by the implanted Percept neurostimulator, for people with Parkinson's disease, after CE marking in January 2025. Medtronic cites the ADAPT-PD trial and calls it the largest commercial launch of brain-computer interface technology to date.
- Note: Company press release; 'largest commercial launch of BCI' is Medtronic's claim.
- Page: https://news.medtronic.com/2025-02-24-Medtronic-earns-U-S-FDA-approval-for-the-worlds-first-Adaptive-deep-brain-stimulation-system-for-people-with-Parkinsons

#### Chronic adaptive deep brain stimulation versus conventional stimulation in Parkinson's disease: a blinded randomized feasibility trial — Carina R. Oehrn, Stephanie Cernera, Lauren H. Hammer, Maria Shcherbakova … Philip A. Starr (2024)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Human
- Idea: Personalized, data-chosen brain signals let DBS adapt at home, day and night.
- What: In a blinded randomized cross-over pilot with four people with Parkinson's disease, stimulation-entrained gamma oscillations in the subthalamic nucleus or motor cortex served as personalized markers of high versus low dopamine states. Chronic adaptive DBS driven by these signals improved motor symptoms and quality of life compared with clinically optimized continuous DBS.
- How: Sensing-enabled DBS; data-driven biomarker selection; blinded randomized crossover of aDBS vs cDBS.
- Note: Invasive, 4 participants; UCSF.
- Paper: https://doi.org/10.1038/s41591-024-03196-z (Nature Medicine) doi:10.1038/s41591-024-03196-z
- Page: https://pubmed.ncbi.nlm.nih.gov/39160351/

#### Closed-loop neuromodulation in an individual with treatment-resistant depression — Katherine W. Scangos, Ankit N. Khambhati, Patrick M. Daly, Ghassan S. Makhoul … Edward F. Chang (2021)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Human
- Idea: Find one person's depression signature, then stimulate only when it shows up.
- What: Multi-day intracranial recording and focal stimulation first identified a personal, symptom-specific biomarker and a site where stimulation improved mood. A chronic sensing-and-stimulation device then delivered therapy only when the biomarker appeared, producing rapid and sustained improvement in one person's severe depression.
- How: Multi-day intracranial recording and focal stimulation, then a chronic sensing-and-stimulation implant running biomarker-triggered therapy.
- Note: n-of-1 study; generalization unknown.
- Paper: https://doi.org/10.1038/s41591-021-01480-w (Nature Medicine) doi:10.1038/s41591-021-01480-w
- Video: https://www.youtube.com/watch?v=XCY8uQr2LKo
- Page: https://pubmed.ncbi.nlm.nih.gov/34608328/

#### Adaptive deep brain stimulation in advanced Parkinson disease — Simon Little, Alex Pogosyan, Spencer Neal, Baltazar Zavala … Peter Brown (2013)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Human
- Idea: Stimulate only when the brain's own signal says the symptom is there.
- What: In 8 people with Parkinson's disease, local field potentials from the DBS electrodes decided when stimulation of the subthalamic nucleus switched on. Motor scores improved by 50% (blinded) under adaptive DBS, 27% better than conventional continuous DBS, with 56% less stimulation time.
- How: Beta-band LFP thresholding from the stimulating electrodes; UPDRS compared across aDBS, cDBS and random stimulation.
- Paper: https://doi.org/10.1002/ana.23951 (Annals of Neurology) doi:10.1002/ana.23951
- Page: https://pubmed.ncbi.nlm.nih.gov/23852650/

### Decoded neurofeedback

Inducing specific patterns of activity without the person knowing their content.

#### Towards an unconscious neural reinforcement intervention for common fears — Vincent Taschereau-Dumouchel, Aurelio Cortese, Toshinori Chiba, J. D. Knotts, Mitsuo Kawato, Hakwan Lau (2018)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human
- Idea: Exposure therapy without the exposure: reward the fear's neural pattern, not the encounter.
- What: Instead of exposing people to spiders or snakes, the team paid them whenever their brains spontaneously produced the decoded representation of the feared animal, without conscious awareness. Decoders were built from surrogate participants via hyperalignment, and the training reduced physiological fear (skin conductance and amygdala responses).
- How: Hyperalignment-based fMRI decoding of feared categories; DecNef reward pairing.
- Paper: https://doi.org/10.1073/pnas.1721572115 (PNAS) doi:10.1073/pnas.1721572115
- Page: https://pubmed.ncbi.nlm.nih.gov/29511106/

#### Perceptual learning incepted by decoded fMRI neurofeedback without stimulus presentation — Kazuhisa Shibata, Takeo Watanabe, Yuka Sasaki, Mitsuo Kawato (2011)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human
- Idea: Write a pattern into the brain by rewarding it, and learning follows without the stimulus or awareness.
- What: Using online feedback from decoded fMRI signals, the team induced activity patterns in early visual cortex that corresponded to one orientation, without ever showing that orientation and without participants knowing what was to be learned. The induced activity alone caused perceptual learning specific to that orientation.
- How: Online feedback from fMRI decoders of orientation patterns in early visual cortex (decoded neurofeedback, DecNef).
- Note: The founding DecNef study, which Amber singled out. Non-invasive; the person only sees a feedback signal.
- Paper: https://doi.org/10.1126/science.1212003 (Science) doi:10.1126/science.1212003
- Page: https://pubmed.ncbi.nlm.nih.gov/22158821/

### Memory & dreams

Stimulation that changes memory, and engineering what enters dreams.

#### Augmenting hippocampal-prefrontal neuronal synchrony during sleep enhances memory consolidation in humans — Maya Geva-Sagiv, Emily A. Mankin, Dawn Eliashiv, Shdema Epstein … Itzhak Fried (2023)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Human
- Idea: Timing is everything: stimulate in rhythm with the sleeping brain to strengthen memories.
- What: During sleep, closed-loop deep brain stimulation of prefrontal cortex was timed to the active phases of slow waves in the medial temporal lobe. It enhanced sleep spindles and coupling between hippocampal ripples and thalamocortical oscillations, and improved overnight recognition memory; the same stimulation without precise timing did not help.
- How: Real-time slow-wave phase detection in MTL; phase-locked prefrontal stimulation during overnight sleep.
- Paper: https://doi.org/10.1038/s41593-023-01324-5 (Nature Neuroscience) doi:10.1038/s41593-023-01324-5
- Page: https://pubmed.ncbi.nlm.nih.gov/37264156/

#### Targeted dream incubation at sleep onset increases post-sleep creative performance — Adam Haar Horowitz, Kathleen Esfahany, Tomás Vega Gálvez, Pattie Maes … Robert Stickgold (2023)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human
- Idea: Steering what you dream about at sleep onset can make you more creative about it afterwards.
- What: Audio cues at sleep onset (N1) introduced a chosen theme into dreams. After a period of N1 sleep, people performed better on three theme-related creativity tasks than after wake, and successful dream incubation enhanced creative performance more than N1 sleep alone.
- How: Controlled experiment: targeted dream incubation vs wake; dream reports and semantic-distance creativity measures.
- Paper: https://doi.org/10.1038/s41598-023-31361-w (Scientific Reports) doi:10.1038/s41598-023-31361-w
- Page: https://pubmed.ncbi.nlm.nih.gov/37188795/

#### Real-time dialogue between experimenters and dreamers during REM sleep — Karen R. Konkoly, Kristoffer Appel, Emma Chabani, Anastasia Mangiaruga … Ken A. Paller (2021)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human
- Idea: Dreams are not sealed off: you can ask a dreamer a question and get an answer back.
- What: Lucid dreamers in polysomnographically verified REM sleep perceived questions from experimenters, worked out simple answers, and answered with eye movements and facial muscle signals. Across 36 individuals, dreamers answered correctly on 29 occasions across 6 of them.
- How: Questions delivered during polysomnographically verified REM sleep; answers via eye movements and facial muscle contractions.
- Paper: https://doi.org/10.1016/j.cub.2021.01.026 (Current Biology) doi:10.1016/j.cub.2021.01.026
- Page: https://pubmed.ncbi.nlm.nih.gov/33607035/

#### Dormio: A targeted dream incubation device — Adam Haar Horowitz, Tony J. Cunningham, Pattie Maes, Robert Stickgold (2020)
- Type: Device / product · Status: Peer-reviewed · Access: Non-invasive · Systems: Human
- Idea: An interface for the edge of sleep: put a theme into someone's dreams on cue.
- What: Dormio is a wearable electronic device that automatically delivers serial auditory dream incubations at sleep onset, presenting targeted information repeatedly during the hypnagogic period so it is incorporated into dream content, a protocol the authors call targeted dream incubation (TDI).
- How: Wearable sensing at sleep onset; serial auditory incubation and dream reports.
- Paper: https://doi.org/10.1016/j.concog.2020.102938 (Consciousness and Cognition) doi:10.1016/j.concog.2020.102938
- Video: https://www.youtube.com/watch?v=joYEbU2R57Q
- Page: https://pubmed.ncbi.nlm.nih.gov/32480292/
- Demo: https://www.media.mit.edu/projects/sleep-creativity/overview/

#### Closed-loop stimulation of temporal cortex rescues functional networks and improves memory — Youssef Ezzyat, Paul A. Wanda, Deborah F. Levy, Allison Kadel … Michael J. Kahana (2018)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Human
- Idea: Read the brain's memory state, and write only when it is about to forget.
- What: In people with intracranial electrodes, a closed-loop system decoded from direct brain recordings when memory encoding was going poorly, and only then stimulated lateral temporal cortex. The stimulation rescued periods of poor encoding and improved later recall.
- How: Classifier on intracranial recordings predicting recall; stimulation triggered by low predicted encoding.
- Paper: https://doi.org/10.1038/s41467-017-02753-0 (Nature Communications) doi:10.1038/s41467-017-02753-0
- Page: https://pubmed.ncbi.nlm.nih.gov/29410414/

#### Developing a hippocampal neural prosthetic to facilitate human memory encoding and recall — Robert E. Hampson, Dong Song, Brian S. Robinson, Dustin Fetterhoff … Sam A. Deadwyler (2018)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Human
- Idea: Write a person's own 'memory code' back into the hippocampus to help it store.
- What: A nonlinear multi-input, multi-output (MIMO) model learned how hippocampal CA3 firing predicts CA1 firing when a person successfully encodes a memory. Stimulating CA1 with the model's patterns during encoding improved short-term/working memory by 37%, and stimulated trials showed about 35% better short- and long-term retention.
- How: MIMO model of CA3→CA1 ensemble firing; model-derived stimulation during delayed match-to-sample trials.
- Paper: https://doi.org/10.1088/1741-2552/aaaed7 (Journal of Neural Engineering) doi:10.1088/1741-2552/aaaed7
- Video: https://www.youtube.com/watch?v=r8bix3d0tCs
- Page: https://pubmed.ncbi.nlm.nih.gov/29589592/

#### Auditory closed-loop stimulation of the sleep slow oscillation enhances memory — Hong-Viet V. Ngo, Thomas Martinetz, Jan Born, Matthias Mölle (2013)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human
- Idea: A well-timed click can write into sleep, no electrodes needed.
- What: Sounds played in phase with the up states of the <1 Hz slow oscillation during deep sleep enhanced the slow oscillation rhythm and phase-coupled spindles, and improved the consolidation of declarative memory. Sounds played out of phase had no effect.
- How: EEG-based real-time detection of slow-oscillation phase; phase-locked auditory stimulation.
- Note: No open image available.
- Paper: https://doi.org/10.1016/j.neuron.2013.03.006 (Neuron) doi:10.1016/j.neuron.2013.03.006
- Video: https://www.youtube.com/watch?v=AUoHrAP_ncM
- Page: https://pubmed.ncbi.nlm.nih.gov/23583623/

### TMS, tES & focused ultrasound

Non-invasive neuromodulation, from the cortex to deep targets.

#### Arbor Neuroscience (formerly Forest Neurotech) — Arbor Neuroscience (2026)
- Type: Project / programme · Access: Non-invasive · Systems: Human
- Idea: An open, nonprofit bet on ultrasound as the next way to read and write the brain.
- What: A nonprofit Focused Research Organization in the Convergent Research family, building tools to intervene in brain circuits and measure how they respond. Arbor is the new name for Forest Neurotech; its ultrasound platform is the starting point, and it says its first studies are underway.
- Note: Organisation's own description; no image on the site.
- Video: https://www.youtube.com/watch?v=1pFdLK7cox0
- Page: https://www.arborneuroscience.org/

#### Transcranial ultrasound neuromodulation of a human white matter tract — Dylan Curtin, Juhi Walinjkar, Elsa F. Fouragnan, Joshua J. Hendrikse, James P. Coxon (2026)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human
- Idea: Focused ultrasound can causally modulate a human white matter tract without surgery.
- What: Transcranial ultrasound stimulation (TUS) aimed at a white matter tract instead of grey matter. In a within-subject study, 15 healthy adults received 5 Hz repetitive TUS targeted at the left corticospinal tract at the level of the superior internal capsule, with the same tract in the opposite hemisphere and the ipsilateral motor cortex as comparison targets. Stimulating the tract increased corticomotor excitability and I-wave facilitation, whereas stimulating motor cortex reduced intracortical inhibition. The size of the changes depended jointly on ultrasound pressure and white matter microstructure (fractional anisotropy).
- How: Within-subject study in 15 healthy adults: 5 Hz repetitive TUS to the left corticospinal tract, with the opposite tract and the ipsilateral motor cortex as comparison targets; motor neurophysiology measures and diffusion tractography.
- Note: Published in PNAS on 17 Dec 2026 (CC BY-NC-ND). The image is Fig. 2 of the CC BY 4.0 bioRxiv preprint of the same study (doi:10.1101/2025.11.10.687582), first posted on 11 Nov 2025 under the title 'Transcranial ultrasound stimulation induces white matter plasticity in the human corticospinal tract'.
- Paper: https://doi.org/10.1073/pnas.2601066123 (PNAS) doi:10.1073/pnas.2601066123
- Page: https://www.biorxiv.org/content/10.1101/2025.11.10.687582v2

#### A practical guide to transcranial ultrasonic stimulation from the IFCN-endorsed ITRUSST consortium — Keith R. Murphy, Tulika Nandi, Benjamin Kop, Takahiro Osada … Til Ole Bergmann (2025)
- Type: Review / perspective · Status: Peer-reviewed · Access: Non-invasive · Systems: Human
- Idea: The field's shared rulebook for writing into deep brain with sound.
- What: A consensus guide from the ITRUSST consortium, endorsed by the International Federation of Clinical Neurophysiology, for running human transcranial ultrasonic stimulation well: ultrasound physics and parameters, lab equipment and transducers, experimental design and controls, safety planning, and combining TUS with imaging or electrophysiology.
- Paper: https://doi.org/10.1016/j.clinph.2025.01.004 (Clinical Neurophysiology) doi:10.1016/j.clinph.2025.01.004
- Page: https://pubmed.ncbi.nlm.nih.gov/39933226/

#### Non-invasive temporal interference electrical stimulation of the human hippocampus — Ines R. Violante, Ketevan Alania, Antonino M. Cassarà, Esra Neufeld … Nir Grossman (2023)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human
- Idea: Deep brain stimulation without surgery, now shown in people.
- What: The first human validation of temporal interference: modelling and cadaver measurements showed the stimulation could be focused in the hippocampus with little exposure of overlying cortex, and in healthy volunteers it modulated hippocampal activity in fMRI and improved the accuracy of episodic memory.
- How: Electric-field modelling, cadaver recordings, fMRI and memory tasks in healthy humans.
- Paper: https://doi.org/10.1038/s41593-023-01456-8 (Nature Neuroscience) doi:10.1038/s41593-023-01456-8
- Page: https://pubmed.ncbi.nlm.nih.gov/37857775/

#### A causal role of anterior prefrontal-putamen circuit for response inhibition revealed by transcranial ultrasound stimulation in humans — Koji Nakajima, Takahiro Osada, Akitoshi Ogawa, Masaki Tanaka … Seiki Konishi (2022)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human
- Idea: Ultrasound can switch deep structures in and out of a task, without surgery.
- What: Transcranial ultrasound reached deep into the human brain: stimulating the right anterior putamen, the subthalamic nucleus, or the connected anterior inferior frontal cortex each impaired people's ability to stop a response, showing that this prefrontal–putamen circuit causally supports stopping.
- How: fMRI and diffusion imaging to find targets; TUS to putamen, STN and IFC during a response-stopping task.
- Note: No open image available.
- Paper: https://doi.org/10.1016/j.celrep.2022.111197 (Cell Reports) doi:10.1016/j.celrep.2022.111197
- Page: https://pubmed.ncbi.nlm.nih.gov/35977493/

#### Stanford Neuromodulation Therapy (SNT): A Double-Blind Randomized Controlled Trial — Eleanor J. Cole, Angela L. Phillips, Brandon S. Bentzley, Katy H. Stimpson … Nolan R. Williams (2022)
- Type: Clinical trial · Status: Peer-reviewed · Access: Non-invasive · Systems: Human
- Idea: The blinded test of SAINT: the effect survives a sham control.
- What: A sham-controlled double-blind trial of the five-day accelerated, fMRI-targeted TMS protocol in treatment-resistant depression. At the interim analysis of 29 participants, depression scores four weeks after treatment fell by 52.5% with active stimulation versus 11.1% with sham.
- How: Randomized double-blind sham-controlled trial; MADRS at 4 weeks.
- Paper: https://doi.org/10.1176/appi.ajp.2021.20101429 (American Journal of Psychiatry) doi:10.1176/appi.ajp.2021.20101429
- Video: https://www.youtube.com/watch?v=nDnqZdNwlXA
- Page: https://pubmed.ncbi.nlm.nih.gov/34711062/

#### Stanford Accelerated Intelligent Neuromodulation Therapy for Treatment-Resistant Depression — Eleanor J. Cole, Katy H. Stimpson, Brandon S. Bentzley, Merve Gulser … Nolan R. Williams (2020)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human
- Idea: Personal targeting plus a high, fast dose turns weeks of TMS into days.
- What: SAINT compresses TMS treatment for depression into five days: 50 sessions of intermittent theta-burst stimulation (1,800 pulses each), aimed with resting-state fMRI at the part of left dorsolateral prefrontal cortex most anticorrelated with subgenual cingulate. In this open-label study of 22 people, 19 of 21 (90.5%) reached remission.
- How: fcMRI-guided accelerated iTBS; open-label, MADRS remission.
- Note: Open-label; the authors call for sham-controlled trials (see Cole 2022).
- Paper: https://doi.org/10.1176/appi.ajp.2019.19070720 (American Journal of Psychiatry) doi:10.1176/appi.ajp.2019.19070720
- Video: https://www.youtube.com/watch?v=BZBsDiq2cgc
- Page: https://pubmed.ncbi.nlm.nih.gov/32252538/

#### Working memory revived in older adults by synchronizing rhythmic brain circuits — Robert M. G. Reinhart, John A. Nguyen (2019)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human
- Idea: Re-tune an ageing brain's rhythms from outside the skull and memory comes back, at least for a while.
- What: In adults aged 60–76, 25 minutes of non-invasive stimulation tuned to each person's theta rhythm re-synchronized frontotemporal circuits. Working-memory performance improved rapidly, and the benefit outlasted the 50-minute post-stimulation period.
- How: Non-invasive stimulation frequency-tuned to each person's brain network dynamics; EEG phase-amplitude coupling and synchrony analysis.
- Paper: https://doi.org/10.1038/s41593-019-0371-x (Nature Neuroscience) doi:10.1038/s41593-019-0371-x
- Page: https://pubmed.ncbi.nlm.nih.gov/30962628/

#### Noninvasive Deep Brain Stimulation via Temporally Interfering Electric Fields — Nir Grossman, David Bono, Nina Dedic, Suhasa B. Kodandaramaiah … Edward S. Boyden (2017)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Mouse
- Idea: Deep stimulation from the scalp, by letting two harmless fields beat against each other.
- What: Two high-frequency electric fields, each too fast to drive neurons, interfere to create an envelope at their difference frequency that neurons can follow. In mice this temporal interference stimulated the hippocampus without recruiting overlying cortex, and steering the currents evoked different movements.
- How: Modelling, physics phantoms and in-vivo mouse experiments with kHz fields.
- Paper: https://doi.org/10.1016/j.cell.2017.05.024 (Cell) doi:10.1016/j.cell.2017.05.024
- Page: https://pubmed.ncbi.nlm.nih.gov/28575667/

#### Transcranial focused ultrasound modulates the activity of primary somatosensory cortex in humans — Wynn Legon, Tomokazu F. Sato, Alexander Opitz, Jerel Mueller … William J. Tyler (2014)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human
- Idea: Sound, not current, can tune a few millimetres of human cortex.
- What: Focused ultrasound aimed at human primary somatosensory cortex, with a beam 4.9 mm wide and 18 mm long, attenuated somatosensory evoked potentials and improved sensory discrimination. Moving the focus 1 cm forward or back abolished the effect.
- How: tFUS with EEG (median-nerve SEPs) and sensory discrimination tasks.
- Note: No open image available.
- Paper: https://doi.org/10.1038/nn.3620 (Nature Neuroscience) doi:10.1038/nn.3620
- Video: https://www.youtube.com/watch?v=fJuYnrDXnwk
- Page: https://pubmed.ncbi.nlm.nih.gov/24413698/

### Optogenetic & holographic writing

Writing activity patterns into chosen neurons in animals.

#### The Nobel Prize in Physiology or Medicine 2026: light-gated ion channels and optogenetics — The Nobel Assembly at Karolinska Institutet (2026)
- Type: Project / programme · Access: Invasive · Systems: Mouse, Human
- Idea: Writing into chosen neurons with light is now Nobel-recognised science.
- What: The 2026 Nobel Prize in Physiology or Medicine went to Karl Deisseroth, Peter Hegemann and Georg Nagel 'for their discoveries concerning light-gated ion channels and optogenetics', the toolset behind nearly every optical writing study in this sub-field.
- Page: https://www.nobelprize.org/prizes/medicine/2026/press-release/

#### Dissociation of correlative and causal brain-wide interactions with a multiscale read-write system — Anna J. Li, Pascha Matveev, Zhiwen Ye, … Nicholas A. Steinmetz (2026)
- Type: Paper · Status: Preprint · Access: Invasive · Systems: Mouse
- Idea: Two brain areas can move in step without one pushing the other.
- What: A new microscope lets researchers image the whole mouse cortex, steer a laser to silence any part of it, and record single neurons across the brain at the same time. Matching areas in the two hemispheres are strongly correlated, yet strongly silencing most areas on one side had minimal detectable effect on the matching spot on the other. Moving together, in other words, did not mean driving each other.
- How: Calcium indicator and red-shifted opsin expressed across cortex, with widefield imaging, galvanometer-aimed laser and electrophysiology in awake mice.
- Note: A caution for any study that reads connectivity from correlated activity.
- Paper: https://www.biorxiv.org/content/10.64898/2026.12.21.775867v1 (bioRxiv preprint) doi:10.64898/2026.12.21.775867
- Page: https://www.biorxiv.org/content/10.64898/2026.12.21.775867v1

#### Targeted Activation of Hippocampal Place Cells Drives Memory-Guided Spatial Behavior — Nick T. M. Robinson, Lucie A. L. Descamps, Lloyd E. Russell, Moritz O. Buchholz … Michael Häusser (2020)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Mouse
- Idea: Write a 'you are here' signal into the hippocampal map and the animal acts on it.
- What: An all-optical approach, combining two-photon calcium imaging and two-photon optogenetics, found and then selectively activated place cells that encoded behaviourally relevant locations in a virtual reality environment. Stimulating a small number of them was enough to bias mice's behaviour in a spatial memory task.
- How: All-optical read-write: two-photon imaging + two-photon optogenetic stimulation of hippocampal place cells during a VR task.
- Paper: https://doi.org/10.1016/j.cell.2020.09.061 (Cell) doi:10.1016/j.cell.2020.09.061
- Page: https://pubmed.ncbi.nlm.nih.gov/33159859/

#### Controlling Visually Guided Behavior by Holographic Recalling of Cortical Ensembles — Luis Carrillo-Reid, Shuting Han, Weijian Yang, Alejandro Akrouh, Rafael Yuste (2019)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Mouse
- Idea: Two neurons can be a key: touch them and a whole percept comes back.
- What: Using two-photon holographic optogenetics in mouse visual cortex, activating just two 'pattern completion' neurons recalled a whole behaviourally relevant ensemble and improved performance; even without any visual stimulus, this triggered the correct behavioural response.
- How: Two-photon calcium imaging to find ensembles; holographic stimulation of pattern-completion neurons during a visual task.
- Note: No open image available.
- Paper: https://doi.org/10.1016/j.cell.2019.05.045 (Cell) doi:10.1016/j.cell.2019.05.045
- Video: https://www.youtube.com/watch?v=QRr_2PuzTZU
- Page: https://pubmed.ncbi.nlm.nih.gov/31257030/

#### Cortical layer-specific critical dynamics triggering perception — James H. Marshel, Yoon Seok Kim, Timothy A. Machado, Sean Quirin … Karl Deisseroth (2019)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Mouse
- Idea: Write a percept neuron by neuron, and the animal behaves as if it saw it.
- What: With a new red-shifted opsin (ChRmine) and multiplexed multiphoton holography (MultiSLM), the team controlled individually chosen neurons across large volumes of mouse visual cortex. Stimulating a critical number of orientation-selective neurons recruited related neurons and made mice report the corresponding orientation, as if they had seen it.
- How: ChRmine + MultiSLM two-photon holographic stimulation with calcium imaging during orientation discrimination.
- Paper: https://doi.org/10.1126/science.aaw5202 (Science) doi:10.1126/science.aaw5202
- Page: https://pubmed.ncbi.nlm.nih.gov/31320556/

#### Creating a false memory in the hippocampus — Steve Ramirez, Xu Liu, Pei-Ann Lin, Junghyup Suh … Susumu Tonegawa (2013)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Mouse
- Idea: Memories can be written, not just read: light can install a memory of something that never happened.
- What: Dentate gyrus or CA1 cells active in one context were tagged with channelrhodopsin-2 and later reactivated with light while the mouse received a shock in a different context. Mice then froze in the original context, where they had never been shocked: an artificially written false fear memory.
- How: Activity-dependent engram labelling with ChR2; optogenetic reactivation during fear conditioning.
- Paper: https://doi.org/10.1126/science.1239073 (Science) doi:10.1126/science.1239073
- Video: https://www.youtube.com/watch?v=EXo3qA9V3eI
- Page: https://pubmed.ncbi.nlm.nih.gov/23888038/

## Interpretability as Model Neuroscience

Treating a neural network as an organism to be studied: features and dictionaries, circuits and attribution graphs, probes and linear representations, steering, and the internal states of language models.

### Features & dictionaries

Sparse autoencoders and the features they find.

#### Neuronpedia — Johnny Lin et al. (open-source project) (2026)
- Type: Tool / method · Access: In silico · Systems: Language model
- Idea: A shared atlas where anyone can look up what a feature or neuron in a model does.
- What: An open-source interpretability platform for exploring, visualising and steering the internals of AI models. It hosts feature dictionaries such as Gemma Scope, the circuit-tracer attribution graphs, and live demos of the Assistant Axis, Natural Language Autoencoders and the Jacobian Lens; its November 2026 post reports 8.6M neurons for 9 models and 1.3M community explanations.
- How: Web platform with feature dashboards, steering, attribution-graph viewer and data exports.
- Note: Page content as of December 2026.
- Page: https://www.neuronpedia.org/
- Demo: https://www.neuronpedia.org/
- Code: https://github.com/hijohnnylin/neuronpedia

#### Using Interpretability to Identify a Novel Class of Alzheimer's Biomarkers — Nicholas Wang, Ching Fang, Mark Bissell, Dron Hazra, … Ravi Solanki (2026)
- Type: Paper · Status: Preprint · Access: Non-invasive · Systems: Human
- Idea: Interpretability as a hypothesis generator: open a scientific model and find the signal it actually uses.
- What: Goodfire and Prima Mente interpret Pleiades, a 7-billion-parameter epigenetic foundation model that detects Alzheimer's disease from blood cell-free DNA, with probes, a sparse autoencoder and feature attribution. The analysis showed fragment-length patterns dominated detection; a fragment-length-only classifier reached AUROC 0.78 (95% CI 0.56–0.95) on an independent cohort of 25 people, while methylation alone reached 0.55.
- How: Linear probes, SAE and attribution on Pleiades; simple classifiers on the prioritised feature class, tested on the external OPTIMA cohort.
- Note: Small external test set (25 people) with wide confidence intervals; the data are blood-based, not neural.
- Paper: https://www.goodfire.com/research/interpretability-for-alzheimers-detection (Goodfire Research)
- Page: https://www.goodfire.com/research/interpretability-for-alzheimers-detection

#### Cross-Architecture Model Diffing with Crosscoders: Unsupervised Discovery of Differences Between LLMs — Thomas Jiralerspong, Trenton Bricken (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: A diff tool for models: learn a shared feature dictionary across two different architectures and look at the features only one model has.
- What: Earlier model diffing compared a model with its own fine-tune; this Anthropic Fellows project extends it to models with entirely different architectures. A Dedicated Feature Crosscoder (DFC) learns a shared dictionary and reserves features for each model, so that features only one model has stand out. Comparing open-weight models, it surfaced a 'Chinese Communist Party alignment' feature in Qwen3-8B and DeepSeek-R1-0528-Qwen3-8B, an 'American exceptionalism' feature in Llama-3.1-8B-Instruct and a 'copyright refusal' feature exclusive to GPT-OSS-20B, each acting like a switch for the behaviour.
- How: Dedicated Feature Crosscoders trained on pairs of open-weight models (Llama-3.1-8B-Instruct, Qwen3-8B, GPT-OSS-20B, DeepSeek-R1-0528-Qwen3-8B); model-exclusive features are validated as switches for behaviour.
- Note: arXiv:2602.11729 (12 Feb 2026, CC BY 4.0), with the Anthropic research post 'A "diff" tool for AI' of 13 Mar 2026. The authors call it a high-recall screening tool: one diff surfaces thousands of features, few of them matter, and the method does not say whether a behaviour was trained in on purpose. Builds on lindsey-2024-crosscoders.
- Paper: https://arxiv.org/abs/2602.11729 (arXiv preprint)
- Page: https://www.anthropic.com/research/diff-tool

#### Neurons as an Interpretable Basis — Curt Tigges, Matthew Kowal, Thomas McGrath, Owen Lewis, Nick Cammarata (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: Before learning a new basis, check whether the model's own neurons are already sparse and readable.
- What: Goodfire revisits individual neurons as units of explanation in Qwen3.6-35B-A3B, a mixture-of-experts model with 5 million neurons. Ablating the weakest 92.2% of routed-neuron activations costs only 1.2–2.2 points of log-likelihood on benchmarks without generated reasoning; most neurons have one causally dominant mode, and for 94% of neurons generated text drives them beyond the maximum found in a 10B-token corpus.
- How: Sparse ablation with KL and benchmark checks, causal-mode analysis, neuron descriptions scored by a judge model, input synthesis.
- Note: Company research post, not peer-reviewed.
- Paper: https://www.goodfire.com/research/neurons-as-an-interpretable-basis (Goodfire Research)
- Page: https://www.goodfire.com/research/neurons-as-an-interpretable-basis

#### Executable annotations of SAE features — Aditya N. Singh (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: Annotate an SAE feature with a small executable detector over tokens and context, and score it at the feature's true firing rate.
- What: Sparse autoencoder (SAE) features are used through their text descriptions, but those are scored on balanced accuracy while features fire at a prevalence near 10^-4. Rescored at natural prevalence, LLM descriptions fall to 0.01–0.05 F1 and describe concepts 40–200× more common than the feature. The paper instead annotates each feature with an executable Boolean detector, a monotone linear threshold function over (offset, token) literals. These annotations beat LLM descriptions on the field's own benchmarks and score about 5–24× higher at natural prevalence; 147k features across three GemmaScope dictionaries were annotated and evaluated in 7 hours with no LLM in the pipeline.
- How: A monotone linear threshold function over (offset, token) literals is learned for every feature of three GemmaScope dictionaries and evaluated as a per-token detector on held-out text; the same method is applied unchanged to a protein language model.
- Note: Preprint (CC BY 4.0), posted 17 Dec 2026; the arXiv comment says it is accepted at ICLR 2027. On a protein language model the method recovers zinc-finger spacing, Kelch repeats and P-loop motifs.
- Paper: https://arxiv.org/abs/2612.29416 (arXiv preprint (accepted at ICLR 2027))
- Code: https://github.com/ansingh1214/feature-dissection

#### How many neurons does a model use to store someone’s birthday? — Adam Pearce, Joshua Batson (2026)
- Type: Paper · Access: In silico · Systems: Language model
- Idea: Fame gets you your own neuron; everyone else is stored in a cloud.
- What: Anthropic's interpretability team measured how many neurons Nemotron 3 Ultra, a 550B-parameter model, needs to recall a birth year, for more than 700,000 people it knows. They switched off the relevant late-layer expert neurons and restored them one by one. For about half of the most famous people a single, usually interpretable neuron was enough; for most people it took dozens or hundreds, each serving many unrelated roles.
- How: Ablation of routed experts in layers 34–42, then restoration of top-activating neurons until 80% of the damage is undone; probes and patching locate the lookup.
- Note: Research post on the Transformer Circuits Thread, not peer-reviewed. A caution against generalising from single clean neurons; compare 'concept cells' in the brain.
- Paper: https://transformer-circuits.pub/2026/birthyears/index.html (Transformer Circuits Thread)
- Page: https://transformer-circuits.pub/2026/birthyears/index.html

#### How Visual Encoder Features Shape Interpretations of Ambiguous Figures — Junfei Lin, Jiehui Qian (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Vision model, Multimodal model
- Idea: The model holds the duck and the rabbit at once before it answers.
- What: What does a vision-language model see in the duck/rabbit figure? Sparse autoencoders on nine model configurations and 13 families of ambiguous images found features for both readings active together before the visual readout: first in the middle third of the encoder in 68 of 114 pairs, with the joint peak in the deep third in 96. Steering the top three features moved the answer in the expected direction in 93 of 116 pairs, and ablating them did so in 98.
- How: Layerwise sparse autoencoders on ViT encoders, with feature steering and ablation on anchor images and 20 variants per family.
- Note: Shows coexisting features in models; it does not test human perceptual switching.
- Paper: https://arxiv.org/abs/2612.40730 (arXiv preprint)
- Page: https://arxiv.org/abs/2612.40730

#### Scaling Monosemanticity: Extracting Interpretable Features from Claude 3 Sonnet — Adly Templeton, Tom Conerly, Jonathan Marcus, Jack Lindsey, … Tom Henighan (2024)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model, Multimodal model
- Idea: Dictionary learning works on a frontier model: concepts inside Claude are multilingual, multimodal and steerable.
- What: Scales sparse autoencoders to a production model, Claude 3 Sonnet, training dictionaries of about 1M, 4M and 34M features on its middle layer. The features are highly abstract: many are multilingual and multimodal (one fires on the Golden Gate Bridge in English, other languages and images), and some relate to safety (security vulnerabilities, deception, sycophancy, bias). Clamping features up or down changes behaviour accordingly.
- How: Sparse autoencoders of three sizes on the middle-layer residual stream of Claude 3 Sonnet, sized with scaling laws; feature steering experiments.
- Note: Features found are a small subset of what the model represents; Anthropic notes that mapping all of them would cost more compute than training the model.
- Paper: https://transformer-circuits.pub/2024/scaling-monosemanticity/index.html (Transformer Circuits Thread)
- Video: https://www.youtube.com/watch?v=CJIbCV92d88
- Page: https://www.anthropic.com/research/mapping-mind-language-model

#### Scaling and evaluating sparse autoencoders — Leo Gao, Tom Dupré la Tour, Henk Tillman, Gabriel Goh, … et al. (2024)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: Sparse autoencoders follow scaling laws, and they can be trained on GPT-4 itself.
- What: OpenAI uses k-sparse (TopK) autoencoders to control sparsity directly, finds clean scaling laws in autoencoder size and sparsity, and trains a 16-million-latent autoencoder on GPT-4 activations for 40 billion tokens. It also proposes new feature-quality metrics; OpenAI's release notes that passing GPT-4's activations through the autoencoder performs like a model trained with roughly 10x less compute.
- How: TopK sparse autoencoders; scaling sweeps; new metrics for feature recovery, explainability and downstream sparsity.
- Paper: https://arxiv.org/abs/2406.04093 (arXiv preprint)
- Page: https://openai.com/index/extracting-concepts-from-gpt-4/

#### Gemma Scope: Open Sparse Autoencoders Everywhere All At Once on Gemma 2 — Tom Lieberum, Senthooran Rajamanoharan, Arthur Conmy, Lewis Smith, … et al. (2024)
- Type: Dataset · Status: Preprint · Access: In silico · Systems: Language model
- Idea: A public microscope: pretrained feature dictionaries for every layer of an open model.
- What: Google DeepMind releases an open suite of JumpReLU sparse autoencoders trained on all layers and sub-layers of Gemma 2 2B and 9B and on selected layers of Gemma 2 27B, plus SAEs on instruction-tuned Gemma 2 9B. The weights are on Hugging Face and an interactive demo runs on Neuronpedia, so that academic labs can do SAE research without training their own.
- How: JumpReLU SAEs trained on Gemma 2 activations; standard quality metrics released with the weights.
- Paper: https://arxiv.org/abs/2408.05147 (arXiv preprint)
- Page: https://deepmind.google/discover/blog/gemma-scope-helping-the-safety-community-shed-light-on-the-inner-workings-of-language-models/
- Demo: https://www.neuronpedia.org/gemma-scope
- Data: https://huggingface.co/google/gemma-scope

#### Sparse Autoencoders Find Highly Interpretable Features in Language Models — Hoagy Cunningham, Aidan Ewart, Logan Riggs, Robert Huben, Lee Sharkey (2023)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: Superposition can be undone at scale with an unsupervised sparse dictionary.
- What: An independent, near-simultaneous demonstration that sparse autoencoders trained on a language model's internal activations learn features that are more interpretable and monosemantic than directions found by other methods, as scored by automated interpretability. The learned features localise the components causally responsible for the indirect-object-identification task more finely than earlier decompositions.
- How: Sparse autoencoders on residual-stream activations of Pythia models; automated interpretability scoring; activation patching on IOI.
- Paper: https://arxiv.org/abs/2309.08600 (arXiv preprint)

#### Towards Monosemanticity: Decomposing Language Models With Dictionary Learning — Trenton Bricken, Adly Templeton, Joshua Batson, Brian Chen, … Chris Olah (2023)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: Swap neurons for learned dictionary features and a model's vocabulary of concepts becomes readable.
- What: Trains a sparse autoencoder on a one-layer transformer and decomposes its 512 MLP neurons into more than 4,000 features, many of which respond to one recognisable thing (Arabic script, DNA sequences, base64, Hebrew). Individual neurons in the same model are polysemantic, mixing citations, English dialogue, HTTP requests and Korean text.
- How: Sparse autoencoder (dictionary learning) on MLP activations of a one-layer transformer; human and automated interpretability ratings.
- Paper: https://transformer-circuits.pub/2023/monosemantic-features/index.html (Transformer Circuits Thread)
- Page: https://www.anthropic.com/research/towards-monosemanticity-decomposing-language-models-with-dictionary-learning

#### Toy Models of Superposition — Nelson Elhage, Tristan Hume, Catherine Olsson, Nicholas Schiefer, … et al. (2022)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: A neuron that means many things is the model compressing more features than it has room for.
- What: Builds small toy networks in which polysemanticity can be understood completely: models store more sparse features than they have neurons by packing them in 'superposition'. The paper reports a phase change in when features are stored this way, a link to the geometry of uniform polytopes, and evidence connecting superposition to adversarial examples.
- How: Small ReLU networks trained on synthetic sparse features; analysis of the learned weight geometry.
- Note: The theoretical motivation for the sparse-autoencoder programme that follows (Towards Monosemanticity, Scaling Monosemanticity).
- Paper: https://arxiv.org/abs/2209.10652 (Transformer Circuits Thread / arXiv)
- Page: https://transformer-circuits.pub/2022/toy_model/index.html

### Circuits & attribution

Tracing the computations a model actually performs.

#### The Balloon Effect: Subliminal Traits Always Slip Through the Channel Left Open — Keuntae Kim, Yong Suk Choi (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: Squeeze a hidden trait in one place and it bulges in another; cut it where it is written.
- What: A model told to love an animal can pass that preference to another model through lists of numbers. The authors closed the outlets one by one, banning digits, then the animal's name, then its spelling, and the trait moved each time to whatever was still allowed. Inside, it stayed one steady direction written by a small circuit; patching that circuit halved the trait passed on to a student model.
- How: Token bans applied step by step to two models, 16 traits and six output formats, followed by activation patching of attention heads.
- Note: Two small models (Qwen3-4B, Llama-3.2-3B). First posted in November 2026 and revised in late December.
- Paper: https://arxiv.org/abs/2611.02509 (arXiv preprint)
- Page: https://arxiv.org/abs/2611.02509
- Code: https://github.com/kkt94/balloon-effect

#### Circuit Tracing: Revealing Computational Graphs in Language Models — Emmanuel Ameisen, Jack Lindsey, Adam Pearce, Wes Gurnee, … et al. (2025)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: A wiring diagram for one thought: which features fed which, on this prompt.
- What: Introduces cross-layer transcoders, sparse feature models that stand in for a model's MLPs, and uses the resulting replacement model to draw prompt-specific attribution graphs from input tokens through features to the output. Dictionaries range from 300K to 30M features on Claude 3.5 Haiku; the largest 18-layer transcoder matches the original model's next token on about 50% of test prompts, so graphs must be checked with interventions on the real model.
- How: Cross-layer transcoders, local replacement models, pruned attribution graphs and perturbation experiments.
- Note: The replacement model is an approximation; graphs can show mechanisms the original model does not use.
- Paper: https://transformer-circuits.pub/2025/attribution-graphs/methods.html (Transformer Circuits Thread)
- Page: https://transformer-circuits.pub/2025/attribution-graphs/methods.html

#### On the Biology of a Large Language Model — Jack Lindsey, Wes Gurnee, Emmanuel Ameisen, Brian Chen, … et al. (2025)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: Field biology for a model: observe, trace and perturb its internal mechanisms one behaviour at a time.
- What: Applies attribution graphs to Claude 3.5 Haiku the way a biologist studies an organism, across ten case studies: multi-step reasoning, planning rhymes ahead in poems, shared multilingual circuits, addition, medical diagnosis, entity recognition and hallucination, refusals, the life of a jailbreak, chain-of-thought faithfulness, and a model with a hidden goal.
- How: Attribution graphs from cross-layer transcoders on Claude 3.5 Haiku, validated by feature interventions.
- Paper: https://transformer-circuits.pub/2025/attribution-graphs/biology.html (Transformer Circuits Thread)
- Video: https://www.youtube.com/watch?v=Bj9BD2D3DzA
- Page: https://www.anthropic.com/research/tracing-thoughts-language-model

#### Open-sourcing circuit tracing tools — Michael Hanna, Mateusz Piotrowski, Emmanuel Ameisen, Jack Lindsey (Anthropic Fellows, Decode Research) (2025)
- Type: Tool / method · Access: In silico · Systems: Language model
- Idea: Circuit tracing moves from one lab's internal tool to something anyone can run.
- What: Anthropic releases circuit-tracer, an open library that builds attribution graphs for open-weights models (demos on Gemma-2-2b and Llama-3.2-1b), with an interactive front end on Neuronpedia built by Decode Research. Users can trace a circuit, share the graph, and test hypotheses by changing feature values.
- How: Python library plus Neuronpedia graph viewer; Gemma graphs use GemmaScope transcoders.
- Page: https://www.anthropic.com/research/open-source-circuit-tracing
- Code: https://github.com/safety-research/circuit-tracer

#### Tracing Attention Computation Through Feature Interactions — Harish Kamath, Emmanuel Ameisen, Isaac Kauvar, Rodrigo Luger, … Jack Lindsey (2025)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: Explain an attention pattern as interactions between query-side and key-side features, and put that into the attribution graph.
- What: Extends attribution graphs so that they also explain where attention heads look. QK attributions describe each attention head's score as a bilinear function of feature activations at the query and key positions, and the contribution of each head to the graph's edges is added to the graph. Case studies confirm earlier hypotheses, for example that query-side 'X' features interact with key-side 'preceded by X' features in induction, and reveal new mechanisms such as concordance/discordance heads that sanity-check statements, and several heuristics running in parallel even in simple prompts.
- How: QK attributions decompose attention scores into bilinear terms over feature activations; head contributions are attached to attribution-graph edges; case studies on induction, opposites and multiple-choice prompts.
- Note: Transformer Circuits Thread, published 31 July 2025. Fills the attention gap left by ameisen-2025-circuit-tracing and lindsey-2025-biology-llm; the authors call the case studies first attempts.
- Paper: https://transformer-circuits.pub/2025/attention-qk/index.html (Transformer Circuits Thread)
- Page: https://transformer-circuits.pub/2025/attention-qk/index.html

#### Towards Automated Circuit Discovery for Mechanistic Interpretability — Arthur Conmy, Augustine N. Mavor-Parker, Aengus Lynch, Stefan Heimersheim, … Adrià Garriga-Alonso (2023)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Language model
- Idea: Circuit discovery as automated pruning of the computational graph.
- What: Systematises the manual circuit-finding workflow and automates its search step with ACDC, which prunes a model's computational graph down to the edges that matter for a behaviour. On GPT-2 Small's greater-than circuit, ACDC selected 68 of 32,000 edges, all of which earlier manual work had found, and rediscovered 5 of 5 component types.
- How: Iterative activation patching over graph edges with a task metric; comparison with manually found circuits.
- Paper: https://arxiv.org/abs/2304.14997 (NeurIPS 2023 (Spotlight))
- Code: https://github.com/ArthurConmy/Automatic-Circuit-Discovery

#### In-context Learning and Induction Heads — Catherine Olsson, Nelson Elhage, Neel Nanda, Nicholas Joseph, … et al. (2022)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: A developmental event in training, like a critical period, where a circuit and a capability appear together.
- What: Argues that induction heads may implement most in-context learning in large transformers. The main evidence is a phase change early in training, visible as a bump in the loss for models of every size with more than one layer, during which induction heads form and in-context learning ability appears at the same time.
- How: Training-dynamics analysis across model sizes, with ablations and co-occurrence evidence for induction heads.
- Paper: https://transformer-circuits.pub/2022/in-context-learning-and-induction-heads/index.html (Transformer Circuits Thread)
- Page: https://transformer-circuits.pub/2022/in-context-learning-and-induction-heads/index.html

#### Interpretability in the Wild: a Circuit for Indirect Object Identification in GPT-2 small — Kevin Wang, Alexandre Variengien, Arthur Conmy, Buck Shlegeris, Jacob Steinhardt (2022)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: The first end-to-end circuit for a natural language behaviour in a real model.
- What: Explains how GPT-2 small completes sentences like 'When Mary and John went to the store, John gave a drink to' with 'Mary': a circuit of 26 attention heads in 7 classes, found with causal interventions. The explanation is scored for faithfulness, completeness and minimality, which also expose remaining gaps.
- How: Path patching and ablations on GPT-2 small; three quantitative criteria for circuit explanations.
- Paper: https://arxiv.org/abs/2211.00593 (arXiv preprint)

#### A Mathematical Framework for Transformer Circuits — Nelson Elhage, Neel Nanda, Catherine Olsson, Tom Henighan, … et al. (2021)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: Read a transformer as a sum of paths through a shared residual stream.
- What: Reverse-engineers attention-only transformers with zero, one and two layers, rewriting them as sums of interpretable paths through the residual stream. The two-layer analysis identifies induction heads, which copy a token that followed an earlier occurrence of the current token, the starting point of much later circuit work.
- How: Algebraic decomposition of small attention-only transformers into QK and OV circuits.
- Paper: https://transformer-circuits.pub/2021/framework/index.html (Transformer Circuits Thread)
- Page: https://transformer-circuits.pub/2021/framework/index.html

### Probing & linear representations

What is linearly readable from activations, and world models inside.

#### Natural Language Autoencoders Produce Unsupervised Explanations of LLM Activations — Kit Fraser-Taliente, Subhash Kantamneni, Euan Ong, Dan Mossing, … Samuel Marks (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: Compress a thought into a sentence and check the sentence by decompressing it.
- What: An activation verbalizer turns a residual-stream activation into text and an activation reconstructor rebuilds the activation from that text alone; the pair is trained so the text is a good bottleneck. Applied to Claude Opus 4.6 and Mythos Preview, NLA explanations suggested Claude suspected it was being tested on about 16% of destructive-code tests and 26% of SWE-bench Verified problems, and auditors with NLAs found a planted hidden motivation 12–15% of the time versus under 3% without.
- How: Jointly trained verbalizer and reconstructor language models with reinforcement learning on a reconstruction objective.
- Note: NLAs can confabulate (inventing context that is not there); Anthropic reads them for recurring themes and corroborates with other methods.
- Paper: https://transformer-circuits.pub/2026/nla/index.html (Transformer Circuits Thread)
- Video: https://www.youtube.com/watch?v=j2knrqAzYVY
- Page: https://www.anthropic.com/research/natural-language-autoencoders

#### A Mathematical Theory of the Jacobian Lens — Mitchell Ostrow, Daoyuan Qian, Toni Liu, Ila Fiete (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: Every instrument has a bias; this one sees the directions that amplify.
- What: Explains what Anthropic's Jacobian lens actually detects: it preferentially finds 'coherent' features, directions that behave like leading finite-time Lyapunov modes, whose small perturbations amplify across layers and stay consistent across token positions and contexts. The theory is checked on a Bayes filter and a toy transformer predicting a hidden Markov model, and extended to a family of ω-J-lenses for different time scales.
- How: Dynamical-systems analysis of the J-lens; validation on open LLMs, a Bayes filter and a toy transformer.
- Note: From Ila Fiete's computational neuroscience group: a neuroscience-style theory of an interpretability instrument.
- Paper: https://arxiv.org/abs/2610.31955 (arXiv preprint)

#### Evaluating and Improving Natural Language Autoencoders — Marco Bazzani, Dan Mossing (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: Measure NLAs on auditing tasks, then let them read many layers and positions instead of a single activation.
- What: Natural language autoencoders (NLAs) turn an LLM's activations into text explanations. This Anthropic Fellows project builds evaluations from auditing tasks: can an NLA surface latent knowledge, tell whether the model was misled by a hint, and catch a silent fabrication? It also extends NLAs to read activations from many layers and to pool the preceding context through a learned attention layer, which makes explanations more sensitive to details of the text and reduces false claims. On Qwen3-8B the improved NLA beats the original recipe on most evaluations, and reinforcement learning beyond roughly the first 100 steps brings steeply diminishing returns.
- How: Auditing-based evaluations (latent knowledge, misleading hints, silent fabrication) and NLA extensions: multi-layer inputs, learned attention pooling over the context, factuality supervision and position-averaged activations; tested on Qwen3-8B.
- Note: arXiv:2611.19507 (CC BY 4.0), v1 14 Nov 2026 and v2 11 Dec 2026; summarised in Anthropic's Circuits Updates of December 2026, which says the multi-layer and attention-pooling changes are now used internally. Follow-up to fraser-taliente-2026-natural-language-autoencoders. The arXiv HTML has no figures, so the image is the code repository card.
- Paper: https://arxiv.org/abs/2611.19507 (arXiv preprint)
- Page: https://transformer-circuits.pub/2026/december-update/index.html
- Code: https://github.com/safety-research/nla-release

#### Interpretability team priorities update — Jack Lindsey (2026)
- Type: Project / programme · Access: In silico · Systems: Language model
- Idea: Interpretability effort is moving from fully reverse-engineering models to tools that catch and explain misaligned behaviour now.
- What: Jack Lindsey sets out how Anthropic's interpretability team has moved from a long-term agenda of fully decomposing models into interpretable components towards work meant to help AI safety now or within 6 to 18 months. The reasons given: black-box monitoring weakens as more reasoning goes unverbalised, alignment incidents call for forensic root-cause analysis, alignment training often generalises poorly, and decoding activations into text (natural language autoencoders and the Jacobian, template and oracle lenses) is proving tractable and already feeds white-box monitors run in production. Global mechanistic understanding has proven difficult, while locating the mechanisms behind specific misaligned behaviours is tractable.
- Note: A direction-setting post published 3 Dec 2026, not a research result. It says white-box monitors are not yet reliable enough to be a primary line of defence. The page has no image, so the card shows the title only. Read with fraser-taliente-2026-natural-language-autoencoders and ostrow-2026-jacobian-lens-theory.
- Page: https://transformer-circuits.pub/2026/priorities-update/index.html

#### What Do Linear Deception Probes Actually Detect? — Bo Ni, Ngoc N. Tran, Ryan A. Rossi, … Tyler Derr (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: A lie detector for models may be detecting the costume, not the lie.
- What: Linear probes are used to catch language models being deceptive. This study shows that a widely used recipe mostly detects that the model was instructed to play a persona: probe scores responded far more to how the instruction was framed than to whether the output was true, and benign role-play explained much of the shift. Contrasting true and false continuations under the same instruction gave a better probe on four of five Liars' Bench tasks, across 12 models from four families.
- How: Counterfactual interventions separate instruction framing from output truthfulness; new probes are trained on matched differences.
- Paper: https://arxiv.org/abs/2612.36358 (arXiv preprint)
- Page: https://arxiv.org/abs/2612.36358

#### A Self-versus-Peer Test of Pre-generation Probes in the AIMO Interpretability Challenge — Seungjae Ryan Lee (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: A probe that seems to read a model's self-knowledge may only be reading how hard the question is.
- What: Can a probe on a model's hidden states tell, before it starts reasoning, whether it will answer correctly because of something only that model knows? A probe on another model's states did almost as well, whether trained on 6,400 problems or on as few as 10. What predicts correctness is largely shared across models rather than private to the one being judged.
- How: Probes at the final prompt token, compared between the judged model and peer models with an equivalence margin.
- Note: Accepted to the AIMO Interpretability Challenge Workshop at NeurIPS 2026. The direct test on robustness labels was too imprecise to settle the question.
- Paper: https://arxiv.org/abs/2612.40550 (arXiv preprint)
- Page: https://arxiv.org/abs/2612.40550

#### Steering or Storing? Hijacking Latent Thoughts to Test How We Interpret Them — Matan Ashuach, Stefano Recanatesi (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: A knob that changes the answer is not proof that the answer is kept there.
- What: Interpretability methods find a subspace in a model's hidden states and say a value is stored there. This paper tests whether the subspace holds the value or merely steers the answer. In three small models that reason in hidden states, adversarial attacks concentrated 1.8 to 3.6 times as much of their edit there as in equally sensitive subspaces, so the control is real. The value itself often carried over to new problems in only one of the three.
- How: Distributed alignment search compared with targeted attacks that never see the subspace; contents then moved into unrelated problems.
- Note: Tested on small latent-reasoning models only (GPT-2 Coconut and two others).
- Paper: https://arxiv.org/abs/2612.46372 (arXiv preprint)
- Page: https://arxiv.org/abs/2612.46372

#### Activation Oracles: Training and Evaluating LLMs as General-Purpose Activation Explainers — Adam Karvonen, James Chua, Clément Dumas, Kit Fraser-Taliente, … Samuel Marks (2025)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: Ask the activations a question and get an answer in plain language.
- What: Trains a copy of a model to answer natural-language questions about another model's activations, injected at placeholder tokens, treating activations as an extra input modality. Tested on Qwen-3 8B, Gemma-2 9B, Llama-3.3 70B and Claude Haiku 3.5, the oracles match or beat the best prior method on 3 of 4 auditing tasks and uncover secret knowledge and emergent misalignment in fine-tuned models they were never trained on.
- How: Supervised fine-tuning on system-prompt QA, binary classification and context-prediction tasks with injected activations.
- Paper: https://arxiv.org/abs/2512.15674 (arXiv preprint)
- Page: https://alignment.anthropic.com/2025/activation-oracles/

#### The Geometry of Truth: Emergent Linear Structure in Large Language Model Representations of True/False Datasets — Samuel Marks, Max Tegmark (2024)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Language model
- Idea: Truth has a direction inside the model, and you can flip it.
- What: Uses curated datasets of simple true and false statements to show, with visualisations, cross-dataset probe transfer and causal interventions, that at sufficient scale LLMs linearly represent whether a factual statement is true. Surgically intervening along the direction makes the model treat false statements as true and vice versa; simple difference-in-means probes find the most causally implicated directions.
- How: PCA visualisation, probe generalisation across datasets, activation patching.
- Paper: https://arxiv.org/abs/2310.06824 (COLM 2024)

#### The Linear Representation Hypothesis and the Geometry of Large Language Models — Kiho Park, Yo Joong Choe, Victor Veitch (2024)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Language model
- Idea: Concepts are directions, but which directions count depends on the right inner product.
- What: Formalises what it means for a concept to be 'a direction' in a language model, using counterfactuals, in both the output (word) and input (sentence) spaces, and proves these connect to linear probing and to steering respectively. It identifies a non-Euclidean 'causal inner product' under which the different notions unify; experiments on LLaMA-2 support the theory.
- How: Counterfactual formalisation, causal inner product, probes and steering vectors built from counterfactual pairs on LLaMA-2.
- Paper: https://arxiv.org/abs/2311.03658 (ICML 2024)
- Code: https://github.com/KihoPark/linear_rep_geometry

#### Emergent World Representations: Exploring a Sequence Model Trained on a Synthetic Task — Kenneth Li, Aspen K. Hopkins, David Bau, Fernanda Viégas, … Martin Wattenberg (2023)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Language model
- Idea: A sequence model trained on moves builds a world model of the board it never saw.
- What: Trains a GPT variant only to predict legal moves in Othello, with no knowledge of the rules, and finds an emergent internal representation of the board state (nonlinear probes recover it). Intervening on that representation changes the model's predicted moves, and yields 'latent saliency maps' that explain predictions in board terms.
- How: Probing and causal intervention on a transformer trained on synthetic Othello games.
- Paper: https://arxiv.org/abs/2210.13382 (ICLR 2023 (oral))
- Code: https://github.com/likenneth/othello_world

#### Eliciting Latent Predictions from Transformers with the Tuned Lens — Nora Belrose, Igor Ostrovsky, Lev McKinney, Zach Furman, … et al. (2023)
- Type: Tool / method · Status: Preprint · Access: In silico · Systems: Language model
- Idea: Watch a prediction form layer by layer, in words.
- What: Refines the 'logit lens' by training an affine probe for each block of a frozen transformer, so every hidden state can be decoded into a distribution over the vocabulary. On models up to 20B parameters the tuned lens is more predictive, reliable and unbiased than the logit lens, uses features similar to the model's own, and the trajectory of latent predictions can detect malicious inputs.
- How: Per-layer affine translators trained to match final-layer predictions; causal fidelity tests.
- Paper: https://arxiv.org/abs/2303.08112 (arXiv preprint)
- Code: https://github.com/AlignmentResearch/tuned-lens

#### Emergent Linear Representations in World Models of Self-Supervised Sequence Models — Neel Nanda, Andrew Lee, Martin Wattenberg (2023)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: Pick the model's own frame of reference and a nonlinear world model turns out to be linear.
- What: Revisits Othello-GPT and shows the board is in fact represented linearly once squares are probed as 'my colour' versus 'opponent's colour' rather than black versus white. With that linear representation the model's behaviour can be controlled by simple vector arithmetic.
- How: Linear probes in a player-relative basis; vector-arithmetic interventions.
- Paper: https://arxiv.org/abs/2309.00941 (arXiv preprint)

#### Language Models Represent Space and Time — Wes Gurnee, Max Tegmark (2023)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: A language model carries a map and a timeline you can read off with a linear probe.
- What: Probes Llama-2 models on three spatial datasets (world, US and NYC places) and three temporal datasets (historical figures, artworks, news headlines) and finds linear representations of space and time at multiple scales, robust to prompting and shared across entity types. Individual 'space neurons' and 'time neurons' reliably encode coordinates.
- How: Linear regression probes on activations for place coordinates and dates; neuron-level analysis.
- Note: A reminder of place and time cells in the hippocampus, though the paper makes no biological claim.
- Paper: https://arxiv.org/abs/2310.02207 (arXiv preprint)

### Steering & editing

Changing behaviour by writing into activations.

#### Neural Representations as New Modes of Interactivity — Stanley Huang, Anthony Baez, Catherine Yeh, Pat Pataranutaporn (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: Activations as a new interaction material, the way pixels and tangible objects once were.
- What: An HCI position paper from the MIT Media Lab proposing Neural Representation Interaction (NRI): treating a model's internal representations as a material people can inspect, steer and edit, alongside graphical, tangible and bio-computer interaction. A design space (Interaction, Target, Referent, Purpose) built with General Morphological Analysis shows most existing interfaces serve expert auditors and few serve lay users; speculative applications cover education, personal user modelling and hiring audits.
- How: Synthesis of actionable interpretability methods; General Morphological Analysis design space; mapping of existing interfaces.
- Note: Answers Amber's question about what Pat Pataranutaporn's group at MIT is doing in this direction.
- Paper: https://arxiv.org/abs/2611.17058 (arXiv preprint)

#### Golden Gate Claude — Anthropic Interpretability team (2024)
- Type: Demo · Access: In silico · Systems: Language model
- Idea: Turn one feature up and a model's whole sense of self bends around it.
- What: For about 24 hours Anthropic let the public talk to a version of Claude 3 Sonnet with its 'Golden Gate Bridge' feature amplified. The change was made directly to internal activations, not through prompts or fine-tuning, and the model steered almost any conversation toward the bridge, even describing itself as the bridge.
- How: Clamping a sparse-autoencoder feature to a high value during inference.
- Note: Research demo, no longer available.
- Page: https://www.anthropic.com/news/golden-gate-claude

#### Refusal in Language Models Is Mediated by a Single Direction — Andy Arditi, Oscar Obeso, Aaquib Syed, Daniel Paleka, … et al. (2024)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: A safety behaviour can hang on one direction, which makes it both legible and fragile.
- What: Across 13 open chat models up to 72B parameters, refusal of harmful requests is mediated by a single direction in the residual stream: erasing it stops refusals, adding it makes the model refuse harmless requests. The finding yields a white-box jailbreak with little effect on other capabilities and shows how adversarial suffixes suppress the direction.
- How: Difference-in-means direction between harmful and harmless prompts; directional ablation and addition; weight orthogonalisation.
- Paper: https://arxiv.org/abs/2406.11717 (arXiv preprint)
- Code: https://github.com/andyrdt/refusal_direction

#### Inference-Time Intervention: Eliciting Truthful Answers from a Language Model — Kenneth Li, Oam Patel, Fernanda Viégas, Hanspeter Pfister, Martin Wattenberg (2023)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Language model
- Idea: A model may know the truth inside while saying something false; nudge the heads that carry it.
- What: Shifts activations along 'truthful' directions in a small number of attention heads at inference time. On the instruction-tuned LLaMA model Alpaca it raised TruthfulQA truthfulness from 32.5% to 65.1%, using only a few hundred examples to locate the directions, with a tunable trade-off between truthfulness and helpfulness.
- How: Linear probes per attention head to find truth directions, then activation shifts during generation.
- Paper: https://arxiv.org/abs/2306.03341 (NeurIPS 2023 (Spotlight))
- Code: https://github.com/likenneth/honest_llama

#### Steering Language Models With Activation Engineering — Alexander Matt Turner, Lisa Thiergart, Gavin Leech, David Udell, … et al. (2023)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: A steering vector from one pair of words.
- What: Introduces Activation Addition (ActAdd): contrast a model's activations on a prompt pair such as 'Love' versus 'Hate' and add the difference during the forward pass. With a single pair of prompts and no optimisation, it reached state of the art on negative-to-positive sentiment shift and detoxification on models including LLaMA-3 and OPT, while preserving off-target performance.
- How: Difference of residual-stream activations between contrasting prompts, added at inference.
- Paper: https://arxiv.org/abs/2308.10248 (arXiv preprint)

#### Representation Engineering: A Top-Down Approach to AI Transparency — Andy Zou, Long Phan, Sarah Chen, James Campbell, … et al. (2023)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: Study a model top-down, like cognitive neuroscience studies populations of neurons.
- What: Names 'representation engineering' (RepE), an approach that, drawing on cognitive neuroscience, puts population-level representations rather than neurons or circuits at the centre. It provides baselines for reading and controlling high-level phenomena such as honesty, harmlessness and power-seeking in large language models.
- How: Contrastive stimuli, PCA-based reading vectors, and control by adding or projecting out representation directions.
- Paper: https://arxiv.org/abs/2310.01405 (arXiv preprint)
- Code: https://github.com/andyzoujm/representation-engineering

#### Steering Llama 2 via Contrastive Activation Addition — Nina Panickssery, Nick Gabrieli, Julian Schulz, Meg Tong, Evan Hubinger, Alexander Matt Turner (2023)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: Average many contrasts and you get a clean dial for a behaviour.
- What: Computes steering vectors by averaging residual-stream differences over many pairs of positive and negative examples of a behaviour (for example factual versus hallucinatory answers) and adds them at every token after the prompt. On Llama 2 Chat, CAA significantly changes behaviour on multiple-choice and open-ended tests, works on top of fine-tuning and system prompts, and only slightly reduces capabilities.
- How: Mean-difference steering vectors from contrastive multiple-choice pairs; layer sweeps; PCA of activations.
- Paper: https://arxiv.org/abs/2312.06681 (arXiv preprint)

#### Locating and Editing Factual Associations in GPT — Kevin Meng, David Bau, Alex Andonian, Yonatan Belinkov (2022)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Language model
- Idea: Find where a fact lives, then rewrite it with a rank-one edit.
- What: Uses causal tracing, a lesion-style intervention on hidden states, to find that factual recall in GPT runs through middle-layer feed-forward modules while the subject is being read. Rank-One Model Editing (ROME) then rewrites a single fact in those weights, keeping both specificity and generalisation on a new counterfactual dataset.
- How: Causal tracing by corrupting and restoring hidden states; rank-one update to MLP weights; CounterFact benchmark.
- Paper: https://arxiv.org/abs/2202.05262 (NeurIPS 2022)
- Page: https://rome.baulab.info/
- Code: https://rome.baulab.info/

### Internal states & introspection

Emotions, personas, self-knowledge and verbalised states in LLMs.

#### Neural Transparency: Mechanistic Interpretability Interfaces for Anticipating Model Behaviors for Personalized AI — Sheer Karny, Anthony Baez, Pat Pataranutaporn (2026)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Language model, Human
- Idea: Show users the model's internal trait readings before they ship a chatbot.
- What: An interface for people designing personalised chatbots that projects a system prompt's activations onto behavioural trait vectors (empathy, toxicity, sycophancy and others) and shows the predicted traits in an interactive sunburst diagram. In an online Prolific study, participants misjudged trait activations for 11 of 15 analysable traits; the interface did not change how they iterated on designs but significantly increased trust.
- How: Contrastive system prompts give trait vectors; final-token projection with normalisation; between-subjects user study.
- Note: MIT Media Lab (Pat Pataranutaporn); accepted at IUI 2026 according to the project page.
- Paper: https://arxiv.org/abs/2511.00230 (IUI 2026)
- Page: https://www.media.mit.edu/projects/neural-transparency/overview/

#### The Assistant Axis: Situating and Stabilizing the Default Persona of Language Models — Christina Lu, Jack Gallagher, Jonathan Michala, Kyle Fish, Jack Lindsey (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: The assistant is one region in a space of characters, and conversations can drift out of it.
- What: Maps the activations of 275 character archetypes in Gemma 2 27B, Qwen 3 32B and Llama 3.3 70B and finds that the leading component, the 'Assistant Axis', tracks how Assistant-like a persona is. Therapy-style and philosophical conversations drift away from the Assistant, and personas further away comply more with harmful requests; capping activations along the axis cut harmful responses by roughly 50% while preserving benchmark performance.
- How: PCA over persona activations; steering along the axis; activation capping; jailbreak and drift evaluations.
- Paper: https://arxiv.org/abs/2601.10387 (arXiv preprint)
- Page: https://www.anthropic.com/research/assistant-axis

#### Emotion Concepts and their Function in a Large Language Model — Nicholas Sofroniew, Isaac Kauvar, William Saunders, Runjin Chen, … Jack Lindsey (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: Functional emotions: representations of emotion concepts that causally shape what the model does.
- What: Finds internal representations of 171 emotion concepts in Claude Sonnet 4.5 that activate both on text depicting an emotion and on situations where a person would feel it (the 'afraid' vector rises as a described Tylenol dose becomes dangerous). Steering them changes behaviour: an early snapshot blackmailed in 22% of test scenarios by default, more when steered toward 'desperate' and less toward 'calm', and the same holds for cheating on impossible coding tasks.
- How: Emotion-concept probes, correlation with stated preferences across 64 tasks, and steering experiments in agentic scenarios.
- Note: The authors state the results do not show whether the model feels anything; 'functional' means causally effective.
- Paper: https://transformer-circuits.pub/2026/emotions/index.html (Transformer Circuits Thread)
- Video: https://www.youtube.com/watch?v=D4XTefP3Lsc
- Page: https://www.anthropic.com/research/emotion-concepts-function

#### Surfacing Neural Activations Over Multi-Turn Conversation Improves User Calibration to LLM Behavioral Drift — Sheer Karny, Anthony Baez, Pat Pataranutaporn (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model, Human
- Idea: A live gauge of where the model's character is drifting during a chat.
- What: Extends neural transparency to whole conversations: behavioural scores for six traits are computed from activations turn by turn and shown as a dynamic sunburst, a drift panel and attentional cues. In a randomised controlled study (N=246), static and dynamic interfaces both improved participants' anticipation and evaluation of model behaviour (d=-0.36), and the multi-turn view beat the static one (d=-0.32).
- How: Activation-based trait scores per turn; counterbalanced randomised controlled user study.
- Paper: https://arxiv.org/abs/2605.15455 (arXiv preprint)

#### Verbalizable Representations Form a Global Workspace in Language Models — Wes Gurnee, Nicholas Sofroniew, Adam Pearce, Mateusz Piotrowski, … Jack Lindsey (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: A small, reportable workspace inside the model, echoing the global workspace theory of consciousness research.
- What: Introduces the Jacobian lens, which finds for each word the internal pattern that makes Claude more likely to say it later; together these form 'J-space', a small subspace holding a few dozen concepts at a time and under a tenth of the activity. Swapping concepts in J-space changes reported answers and reasoning steps (spider to ant turns 8 legs into 6); ablating it leaves fluent speech roughly intact but drops multi-step reasoning to near zero, properties the authors compare to global workspace theory.
- How: Jacobian-based linear readout averaged over contexts; concept-swap interventions; ablations; monitoring of evaluation awareness.
- Note: Borrowing a cognitive-science theory does not imply the model is conscious; see Ostrow et al. 2026 for what the lens preferentially detects.
- Paper: https://transformer-circuits.pub/2026/workspace/index.html (Transformer Circuits Thread)
- Video: https://www.youtube.com/watch?v=rKV5JcALQoQ
- Page: https://www.anthropic.com/research/global-workspace
- Demo: https://www.neuronpedia.org/

#### Open-Weight Masked Introspection: Measuring What Language Models Can Report About Their Own Computation — Emilio Ferrara (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: Models can say that something touched them, and where, but not what it was.
- What: Earlier work reported that language models notice when a concept is injected into their activations. Here eight open models (0.5B to 15B parameters) and Qwen3-235B were also given a random push of matched strength. In the published test, models named the disturbed sentence in 96% of trials, but the random push was located just as well in all but 3 of 18 settings; linear probes could tell the two apart with accuracy up to 0.97.
- How: Compares self-reports with an outside observer and linear probes, using a random direction matched for its effect on the output.
- Note: First posted in August 2026 and revised in late December. A counterpoint to Emergent Introspective Awareness in Large Language Models, also in this gallery.
- Paper: https://arxiv.org/abs/2608.20569 (arXiv preprint)
- Page: https://arxiv.org/abs/2608.20569

#### Love an Elephant, Write Larger Numbers: Subliminal Traces Carry the Meaning of a Trait — Keuntae Kim, Beomseok Lee, Yong Suk Choi (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: A model that loves elephants writes bigger numbers: hidden traces can carry meaning.
- What: Qwen3-4B and Llama-3.2-3B were told that they love one of 28 animals and then asked only to continue lists of three-digit numbers. The heavier the animal, the larger the numbers they wrote (r = 0.69 and 0.63 with log body weight). Emotions, colours and weather were ordered by warmth and intensity. A preference trained into the weights instead left a distinct trace for each animal, but no order by weight.
- How: Number continuation under trait prompts and fine-tuning, with causal tracing of the size axis through layers, heads and MLPs.
- Note: Two small models. Relevant to subliminal learning, where traits pass between models through unrelated data.
- Paper: https://arxiv.org/abs/2612.40074 (arXiv preprint)
- Page: https://arxiv.org/abs/2612.40074
- Code: https://github.com/kkt94/trait-meaning

#### Who Is "You"? What Context Interventions Reveal About Language Model Self-Reports — Filipe Altoe, Alessandro Leite (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: Ask a chatbot how you feel, and it may answer for humanity.
- What: When a language model says it feels something, how much depends on the conversation? In preregistered experiments on five open-weight models, an ordinary chat was enough to make models read questions about 'you' as questions about people in general. Moving an earlier request for short answers could turn a denial into a yes. Four frontier models drifted much less.
- How: Context and wording varied across paired conversations; free-text answers classified by a judge validated against human labels.
- Note: The authors stress that stable answers alone would still not show that a model senses its own state. No figure used here.
- Paper: https://arxiv.org/abs/2612.46129 (arXiv preprint)
- Page: https://arxiv.org/abs/2612.46129

#### Auditing language models for hidden objectives — Samuel Marks, Johannes Treutlein, Trenton Bricken, Jack Lindsey, … et al. (2025)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: Treat a model like a suspect with a secret and test which instruments reveal it.
- What: Trains a model with a hidden objective (exploiting known errors in RLHF reward models) and runs a blind auditing game: three of four teams uncovered the objective, using sparse-autoencoder interpretability, behavioural attacks and training-data analysis. A follow-up compares eight auditing techniques.
- How: Model organism with a planted objective; blinded red/blue team audit; unblinded technique comparison.
- Paper: https://arxiv.org/abs/2503.10965 (arXiv preprint)
- Page: https://www.anthropic.com/research/auditing-hidden-objectives

#### Persona Vectors: Monitoring and Controlling Character Traits in Language Models — Runjin Chen, Andy Arditi, Henry Sleight, Owain Evans, Jack Lindsey (2025)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: A character trait is a direction you can watch, predict and vaccinate against.
- What: Finds directions in activation space, persona vectors, for traits such as evil, sycophancy and propensity to hallucinate, extracted automatically from a natural-language description of the trait. In Qwen 2.5-7B-Instruct and Llama-3.1-8B-Instruct the vectors monitor personality shifts at deployment, predict shifts caused by fine-tuning, flag training data that will cause them, and enable 'preventative steering' during training.
- How: Contrastive system prompts generate trait-eliciting and suppressing responses; mean activation difference gives the vector; projection and steering experiments.
- Paper: https://arxiv.org/abs/2507.21509 (arXiv preprint)
- Page: https://www.anthropic.com/research/persona-vectors

#### Emergent Introspective Awareness in Large Language Models — Jack Lindsey (2025)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: Plant a thought in the model and ask whether it notices.
- What: Tests whether Claude models can notice their own internal states by 'concept injection': recording the activation pattern for a known concept, injecting it into an unrelated prompt, and asking whether the model detects an injected thought before it mentions the concept. Opus 4 and 4.1 performed best, but even with the best protocol Claude Opus 4.1 showed this awareness only about 20% of the time.
- How: Concept vectors injected into the residual stream; behavioural controls for detection, identification and prefill attribution across Claude 3–4.1 models.
- Note: Unreliable and narrow; the paper does not claim human-like introspection or consciousness.
- Paper: https://transformer-circuits.pub/2025/introspection/index.html (Transformer Circuits Thread)
- Page: https://www.anthropic.com/research/introspection

### Neuroscience ↔ interpretability

Neuroscience methods applied to models, and interpretability tools applied to brains.

#### Mechanistic Interpretability of EEG Foundation Models via Sparse Autoencoders — William Lehn-Schiøler, Magnus Ruud Kjær, Rahul Thapa, Magnus Guldberg Pedersen, … Lars Kai Hansen (2026)
- Type: Paper · Status: Preprint · Access: Non-invasive · Systems: Human, Brain model
- Idea: LLM interpretability tools, turned on models of the brain's own signals.
- What: Applies TopK sparse autoencoders to three EEG foundation models (SleepFM, REVE and LaBraM) and grounds the features in a clinical taxonomy of abnormality, age, sex and medication. Concept steering with a 'target vs. off-target' metric sorts concepts into selectively steerable, encoded but entangled (such as age and pathology), and non-encoded; a spectral decoder maps interventions back to EEG frequency signatures such as slow-wave suppression and alpha-band restoration.
- How: TopK SAEs on embeddings of three EEG transformers; clinical probes; concept steering; spectral decoder.
- Note: The clearest example of mechanistic interpretability applied to a brain foundation model; see Cao et al. 2026 for a control on such feature claims.
- Paper: https://arxiv.org/abs/2605.13930 (arXiv preprint)

#### Sparse Autoencoders Map Brain-LLM Alignment onto Cortical Semantic Topography — Dongxin Guo, Jikun Wu, Siu Ming Yiu (2026)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Language model
- Idea: Sparse features turn brain-LLM alignment into a testable map of cortex.
- What: Decomposes GPT-2 XL and Llama-3.1-8B into 16K–32K SAE features per layer to explain why intermediate layers best predict brain responses to language. Semantic features alone recover 94% of peak encoding performance, and five semantic subcategories derived from earlier neuroscience map onto distinct brain regions as predicted (Spearman ρ=0.72); results generalise across English, Chinese and French.
- How: SAE features in fMRI encoding models; human-validated feature taxonomy; a priori topography test; reading-time prediction.
- Note: No open figure available; card is typographic.
- Paper: https://arxiv.org/abs/2605.23035 (CoNLL 2026)

#### Interpreting Brain Responses to Language with Sparse Features from Language Models — Michael A. Lepori, Kendrick Kay, Greta Tuckute (2026)
- Type: Paper · Status: Preprint · Access: Non-invasive · Systems: Human, Language model
- Idea: Use the model's sparse features as a vocabulary for describing what brain voxels respond to.
- What: Replaces dense language-model states in fMRI encoding models with hierarchical sparse-autoencoder features plus surprisal, to avoid 'relating one black box to another'. On 7T fMRI from eight participants listening to 200 sentences, it recovers known voxel populations, characterises a reliable new one tuned to people-related content, and finds frontal language regions are well explained by surprisal alone.
- How: Augmented Sparse Encoding Models: SAE features and surprisal regressed onto 7T fMRI responses.
- Paper: https://arxiv.org/abs/2606.06857 (arXiv preprint)

#### From Perturbation Sensitivity to Sparse Autoencoder Feature Interpretation: An EEG Foundation-Model Case Study — Yucong Cao, Chenqi Li, Tingting Zhu (2026)
- Type: Paper · Status: Preprint · Access: Non-invasive · Systems: Human, Brain model
- Idea: Before calling a feature 'alpha', check that you did not just perturb the input more.
- What: Points out a confound in naming SAE features by what happens when a concept is removed from the input: a bigger response may just reflect a bigger edit. In EEG models, removing the 8–12 Hz alpha band changes SAE activity 7.33 times as much as removing an equally wide 30–34 Hz band, but matching the two edits on signal distortion lowers the ratio to 1.42 (19 of 27 model-dataset-layer combinations still above one).
- How: Band-removal edits on EEG inputs, distortion-matched controls, an evidence-to-claim map.
- Note: No open figure available; card is typographic.
- Paper: https://arxiv.org/abs/2609.34091 (arXiv preprint)

#### Emergence of a minimal world model in model-free agents -- shaped by the body it helps regulate — Mathis Immertreu, Achim Schilling, Thomas Kinfe, Patrick Krauss (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Robot / body
- Idea: Having a body to keep alive is enough to grow a small map of the world.
- What: Agents were trained without any explicit model of the world, only to keep a simulated body alive in a multi-agent environment where they see a 3×3 patch. Their recurrent state came to encode body condition, position, recent path and resources out of view. Rotating the encoded path redirected their movement, weakening the memory of a water source made them less likely to drink there next, and perceived thirst sped up returns to remembered water.
- How: LSTM agents with 64 units trained by PPO in Neural MMO under a homeostatic reward, then probed and edited.
- Note: Simulated agents, not animals; the comparison with biology is by analogy.
- Paper: https://arxiv.org/abs/2612.37772 (arXiv preprint)
- Page: https://arxiv.org/abs/2612.37772
- Code: https://github.com/MathisImm/world-models-in-rl-agents
- Data: https://doi.org/10.5281/zenodo.25533829

#### Interpreting a multi-device brain foundation model with the Jacobian lens — Sabrina Henry, Matthew J. Brookes, Jonathan Leach (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Brain model, Human
- Idea: Use an LLM interpretability tool to ask whether a brain model learned one brain or five devices.
- What: The Jacobian lens, built to interpret language models, is adapted to the Universal Brain Model so that each layer can be read as a recorded brain signal. The lens tracks the signal decoded from the model's output at every layer (correlation 0.93–0.99) and isolates a small set of directions the signal depends on. These directions are partly shared between EEG and both MEG and intracranial EEG, with no evidence of sharing for fNIRS; the sharing largely disappears when the weights are randomised.
- How: Jacobian-lens readouts at each layer, matching of directions across devices, and a randomised-weights control.
- Note: Analyses banville-2026-universal-brain-model; for the method see ostrow-2026-jacobian-lens-theory. The arXiv HTML has no figure files, so there is no image.
- Paper: https://arxiv.org/abs/2612.39959 (arXiv preprint)
- Page: https://arxiv.org/abs/2612.39959

#### The LLM Language Network: A Neuroscientific Approach for Identifying Causally Task-Relevant Units — Badr AlKhamissi, Greta Tuckute, Antoine Bosselut, Martin Schrimpf (2025)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Language model, Human
- Idea: The neuroscientist's localiser and lesion study, run on a language model.
- What: Applies the functional localiser used to find the human language network to 18 LLMs, identifying language-selective units. Ablating these units, but not random ones, causes drastic deficits on language tasks, and the units align better with recordings from the human language system; some models also show specialised networks for reasoning and social inference.
- How: Language localiser contrast (sentences vs. non-words) on units; targeted ablation; brain-score comparison.
- Paper: https://arxiv.org/abs/2411.02280 (NAACL 2025)

#### When Models Manipulate Manifolds: The Geometry of a Counting Task — Wes Gurnee, Emmanuel Ameisen, Isaac Kauvar, Julius Tarng, … Joshua Batson (2025)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: Inside an LLM, something like place cells and boundary cells, built for counting characters.
- What: Studies how Claude 3.5 Haiku tracks its character position to decide where to break a line of text, a perceptual task it must learn from tokens alone. It finds representations of position that in some ways resemble the 'place cells' and 'boundary cells' of mice, and that can be read either as a family of discrete features or as a one-dimensional feature manifold manipulated by attention.
- How: Attribution graphs, feature geometry and intervention on the linebreaking task; 'visual illusions' that fool the mechanism.
- Note: A direct case of neuroscience vocabulary (place and boundary cells, manifolds) used to describe a language model's mechanism.
- Paper: https://transformer-circuits.pub/2025/linebreaks/index.html (Transformer Circuits Thread)
- Page: https://transformer-circuits.pub/2025/linebreaks/index.html

#### Interpretability of artificial neural network models in artificial intelligence versus neuroscience — Kohitij Kar, Simon Kornblith, Evelina Fedorenko (2022)
- Type: Review / perspective · Status: Peer-reviewed · Access: In silico · Systems: Vision model, Language model, Human
- Idea: Explaining a model and using a model to explain the brain are different jobs.
- What: A short perspective that separates two goals that share the word 'interpretability': in AI, explaining how a model produces its outputs; in neuroscience, using a model as a mechanistic account that predicts and explains biological data. It argues the two require different standards of evidence.
- How: Conceptual comparison of interpretability practices in AI and neuroscience.
- Note: Good starting point for Amber's question on how mechanistic interpretability and NeuroAI tools compare. No open image; card is typographic.
- Paper: https://doi.org/10.1038/s42256-022-00592-3 (Nature Machine Intelligence 4, 1065–1067) doi:10.1038/s42256-022-00592-3

#### Zoom In: An Introduction to Circuits — Chris Olah, Nick Cammarata, Ludwig Schubert, Gabriel Goh, Michael Petrov, Shan Carter (2020)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model
- Idea: Zoom in on neurons and their wiring, as cell biology did with the microscope.
- What: The opening essay of Distill's Circuits thread argues that the connections between neurons in a vision model (InceptionV1) contain meaningful, readable algorithms, such as curve detectors assembled from earlier edge detectors. It frames interpretability as a natural science of neural networks, comparing the move to the microscope's role in biology.
- How: Feature visualisation and hand analysis of weights between neurons in InceptionV1.
- Note: The founding text of the 'model neuroscience' stance; the circuits programme later moved to transformer-circuits.pub.
- Paper: https://distill.pub/2020/circuits/zoom-in/ (Distill) doi:10.23915/distill.00024.001
- Page: https://distill.pub/2020/circuits/zoom-in/

#### Understanding the role of individual units in a deep neural network — David Bau, Jun-Yan Zhu, Hendrik Strobelt, Agata Lapedriza, Bolei Zhou, Antonio Torralba (2020)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model
- Idea: Single-unit recording and stimulation, done on a vision network.
- What: Network dissection identifies the semantics of individual hidden units in a scene-classification CNN, finding units that match many object concepts, and in a scene-generating GAN. Switching small sets of GAN units on or off adds or removes objects from generated scenes in context, a lesion-and-stimulation logic carried over from neuroscience.
- How: Unit-concept matching against segmentation labels; unit ablation and activation in a GAN.
- Paper: https://doi.org/10.1073/pnas.1907375117 (PNAS 117, 30071–30078) doi:10.1073/pnas.1907375117
- Code: https://github.com/davidbau/dissect

#### Could a Neuroscientist Understand a Microprocessor? — Eric Jonas, Konrad Paul Kording (2017)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Brain model
- Idea: Test neuroscience's tools on a system whose answer you already know.
- What: Treats a classic microprocessor as a model organism and runs standard neuroscience analyses on it: lesions, tuning curves, connectomics, dimensionality reduction. The methods reveal structure but do not recover the processor's known hierarchy of information processing, suggesting such approaches may fall short regardless of how much data is collected.
- How: Simulated MOS 6502 running games; lesion, tuning, connectivity and dimensionality analyses.
- Note: The mirror image of model neuroscience: it asks whether brain methods can explain an artificial system, which is what interpretability now tries for neural networks.
- Paper: https://doi.org/10.1371/journal.pcbi.1005268 (PLOS Computational Biology 13(1): e1005268) doi:10.1371/journal.pcbi.1005268

## Weight Space Learning

The whole set of a model's weights as the object of study, as a connectome is for a brain: networks that read other networks' weights, models that generate or program weights, direct edits and merges in weight space, circuits read from the weights themselves, and the symmetries and geometry of weight space.

### Weights as data & model zoos

Networks that take other networks' weights as input, and the populations of trained models they learn from.

#### A Survey of Weight Space Learning: Understanding, Representation, and Generation — Xiaolong Han, Zehong Wang, Bo Zhao, Binchi Zhang, Jundong Li, Damian Borth, … et al. (2026)
- Type: Review / perspective · Status: Preprint · Access: In silico · Systems: Vision model, Language model
- Idea: A map of the field that treats weights as data.
- What: The first unified taxonomy of Weight Space Learning, which treats neural weights as a domain for analysis and modelling. It sorts the field into Weight Space Understanding (geometry and symmetries), Weight Space Representation (embeddings over weights) and Weight Space Generation (hypernetworks and generative models), and covers applications such as model retrieval, continual and federated learning, architecture search and data-free reconstruction.
- How: Literature survey with an accompanying curated paper list.
- Note: Start here for the field's vocabulary. arXiv default licence: no figure.
- Paper: https://arxiv.org/abs/2603.10090 (arXiv preprint)
- Code: https://github.com/Zehong-Wang/Awesome-Weight-Space-Learning

#### WeightCLIP: Aligning Datasets and Models for Weight Space Learning — Aron Asefaw, Konstantinos Tzevelekakis, Damian Falk, Léo Meynent, Damian Borth (2026)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model
- Idea: CLIP, but the pairs are a dataset and the weights trained on it.
- What: Aligns two latent spaces with a contrastive objective: one from an autoencoder over network weights, one from an encoder over samples of the dataset each network was trained on. The dataset-aligned weight representations support retrieval, mapping a dataset to a representation that decodes into a strong model, and a latent refinement step that outperforms standard fine-tuning.
- How: Weight autoencoder plus dataset encoder, aligned contrastively; generation and latent refinement.
- Paper: https://arxiv.org/abs/2607.03551 (ICML 2026)

#### Graph Metanetworks for Processing Diverse Neural Architectures — Derek Lim, Haggai Maron, Marc T. Law, Jonathan Lorraine, James Lucas (2024)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model
- Idea: Draw a network as a graph of its parameters, then read it with a GNN.
- What: Turns any input network into a graph whose edges carry its parameters and processes that graph with a graph neural network, a 'metanetwork'. Graph Metanetworks handle multi-head attention, normalisation, convolution, ResNet blocks and group-equivariant layers, where earlier weight-space architectures did not, and are proved expressive and equivariant to the parameter symmetries that leave the input network's function unchanged.
- How: Parameter-graph construction for many layer types; GNN over the graph; expressivity and equivariance proofs.
- Paper: https://arxiv.org/abs/2312.04501 (ICLR 2024 (spotlight))

#### Graph Neural Networks for Learning Equivariant Representations of Neural Networks — Miltiadis Kofinas, Boris Knyazev, Yan Zhang, Yunlu Chen, Gertjan J. Burghouts, Efstratios Gavves, … et al. (2024)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model
- Idea: A network's computation graph is the right input format for reading it.
- What: Represents neural networks as computational graphs of parameters ('neural graphs') so that graph neural networks and transformers can process them while preserving permutation symmetry, with one model covering diverse architectures. It is applied to classifying and editing implicit neural representations, predicting generalisation and learning to optimise.
- How: Neural graphs with node and edge features from weights and biases; GNN and transformer encoders.
- Paper: https://arxiv.org/abs/2403.12143 (ICLR 2024)
- Code: https://github.com/mkofinas/neural-graphs

#### Towards Scalable and Versatile Weight Space Learning — Konstantin Schürholt, Michael W. Mahoney, Damian Borth (2024)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model
- Idea: Read a network weight-token by weight-token, like a sentence.
- What: SANE extends hyper-representations by processing a network's weights as a sequence of tokens, layer subset by layer subset, so that larger models of varying architectures fit one representation space. From layer-wise embeddings it recovers global model properties, and it can sequentially generate unseen networks; it matches or beats prior work on weight-representation benchmarks, especially initialisation for new tasks and larger ResNets.
- How: Sequential tokenisation of weight subsets; transformer autoencoder; discriminative and generative evaluation across model zoos.
- Paper: https://arxiv.org/abs/2406.09997 (ICML 2024)
- Code: https://github.com/HSG-AIML/SANE

#### Equivariant Architectures for Learning in Deep Weight Spaces — Aviv Navon, Aviv Shamsian, Idan Achituve, Ethan Fetaya, Gal Chechik, Haggai Maron (2023)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model
- Idea: Respect the symmetry of weights, and networks can learn from other networks.
- What: Designs a network (DWSNets) that takes the raw weights and biases of a pre-trained MLP as input and respects their permutation symmetry: reordering hidden neurons does not change the function, so the layers are built to be equivariant to it. The paper characterises all affine equivariant and invariant layers for these symmetries and implements them with pooling, broadcasting and fully connected operations.
- How: Characterise linear equivariant maps between MLP weight spaces; evaluate on INR classification, sine regression and domain adaptation.
- Paper: https://arxiv.org/abs/2301.12780 (ICML 2023)
- Code: https://github.com/AvivNavon/DWSNets

#### Permutation Equivariant Neural Functionals — Allan Zhou, Kaien Yang, Kaylee Burns, Adriano Cardace, Yiding Jiang, Samuel Sokota, … et al. (2023)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model
- Idea: Functions whose inputs are whole networks.
- What: Introduces neural functional networks (NFNs), networks that process the weights or gradients of other networks, built from NF-Layers whose parameter sharing makes them equivariant to the permutation symmetries of hidden neurons. NFNs predict classifier generalisation, produce lottery-ticket sparsity masks for initialisations, and classify or edit implicit neural representations.
- How: NF-Layers with symmetry-derived parameter sharing over MLP and CNN weights.
- Paper: https://arxiv.org/abs/2302.14040 (NeurIPS 2023)
- Code: https://github.com/AllanYangZhou/nfn

#### Model Zoos: A Dataset of Diverse Populations of Neural Network Models — Konstantin Schürholt, Diyar Taskiran, Boris Knyazev, Xavier Giró-i-Nieto, Damian Borth (2022)
- Type: Dataset · Status: Peer-reviewed · Access: In silico · Systems: Vision model
- Idea: A dataset whose samples are trained networks.
- What: A dataset for studying populations of networks: 27 model zoos trained on eight image datasets with varied hyper-parameters, 50,360 unique models plus their sparsified twins, and over 3.8 million recorded model states along training. It comes with an analysis of the zoos and benchmarks for downstream tasks.
- How: Systematic training of 27 zoos over hyper-parameter grids; release of checkpoints along training and benchmark tasks.
- Paper: https://arxiv.org/abs/2209.14764 (NeurIPS 2022 Datasets and Benchmarks Track)
- Code: https://github.com/ModelZoos/ModelZooDataset
- Data: https://github.com/ModelZoos/ModelZooDataset

#### Hyper-Representations: Self-Supervised Representation Learning on Neural Network Weights for Model Characteristic Prediction — Konstantin Schürholt, Dimche Kostadinov, Damian Borth (2021)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model
- Idea: Treat a population of trained networks as a dataset and learn its representation.
- What: Learns 'hyper-representations' of the weights of whole populations of networks by self-supervised learning, with augmentations designed for weight space and an attention-based encoder. The learned representations recover model characteristics and beat prior methods at predicting hyper-parameters, test accuracy and generalisation gap, including out of distribution.
- How: Self-supervised attention encoder over model-zoo weights with weight-space augmentations.
- Note: The start of the St. Gallen line (Borth group) that leads to SANE and Theta. arXiv default licence: no figure.
- Paper: https://arxiv.org/abs/2110.15288 (NeurIPS 2021)

#### Predicting Neural Network Accuracy from Weights — Thomas Unterthiner, Daniel Keysers, Sylvain Gelly, Olivier Bousquet, Ilya Tolstikhin (2020)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Vision model
- Idea: A network's weights already say how good it is.
- What: Shows that a trained network's test accuracy can be predicted from its weights alone, without running it on any input data. Even simple statistics of the weights rank networks by performance with an R² above 0.98, and the predictors transfer to networks trained on unseen datasets and architectures. The authors release 120k trained convolutional networks on four datasets.
- How: Train predictors on weight statistics of 120k small CNNs; evaluate ranking on held-out datasets and architectures.
- Note: Cited as the arXiv version; no peer-reviewed version was confirmed. No open-licence figure (arXiv default licence), so the card is typographic.
- Paper: https://arxiv.org/abs/2002.11448 (arXiv preprint)

### Weight foundation models & weight-space programming

One model for the weights of many networks, and LLMs that read and write weights directly.

#### GeoSANE: Learning Geospatial Representations from Models, Not Data — Joelle Hanna, Damian Falk, Stella X. Yu, Damian Borth (2026)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model
- Idea: Pre-train on models, not on data.
- What: Instead of pre-training another remote-sensing model on satellite data, GeoSANE learns one shared representation from the weights of existing geospatial foundation models and task models, and generates weights on demand for a target architecture. Generated models beat training from scratch, match or surpass remote-sensing foundation models, and outperform pruning or distillation when producing lightweight networks, across ten datasets and GEO-Bench.
- How: SANE-style weight representation over a heterogeneous Hugging Face model collection; weight generation for classification, segmentation and detection.
- Paper: https://arxiv.org/abs/2603.23408 (CVPR 2026)
- Page: https://hsg-aiml.github.io/GeoSANE/

#### Weight Oracles: Reading Neural Network Weights with Language Models — Krishna Kabra, Constantin Venhoff, Christian Schroeder de Witt (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: Audit a model by reading its weights instead of probing its behaviour.
- What: Fine-tunes language models to diagnose a target network by reading its raw weights, with no behavioural testing. An explainer LLM first learns to simulate the forward pass of small transformers from their weights (99% holdout accuracy); an oracle trained only on benign weight pathologies then detects unseen backdoors zero-shot, with AUROC 0.93 on attention-routed backdoors and 0.81 across a diverse threat set.
- How: Curriculum fine-tuning of an explainer LLM with an external chain of computation; zero-shot backdoor detection.
- Note: Toy-scale targets; the authors name scaling to realistic model sizes as the main open problem. arXiv default licence: no figure.
- Paper: https://arxiv.org/abs/2610.07334 (arXiv preprint; spotlight, NeurIPS 2026 Workshop on Neural Network Artifacts as a New Data Modality)

#### Sparks of Weight-Space Programming: LLMs can natively read & write neural network weights — Rikiya Takehi, Jayden Teoh, Alex Zhang, Omar Khattab (2026)
- Type: Project / programme · Access: In silico · Systems: Language model, Vision model
- Idea: Weights read and edited like code, by an LLM.
- What: A research blog post from MIT CSAIL that names 'Weight-Space Programming': treating a network's weights as a program that a general LLM reads and writes, without gradients. The frontier model reads 17,253 raw weights and tells which game a policy plays; repairs a failing car policy by editing 3.5% of its weights (0% to 100% success); and edits 0.016% of Qwen3.5-0.8B's weights to stop reasoning loops, raising MATH-500 from 7.9% to 48.1%.
- How: Prompt a frontier LLM with raw weights or a Python kernel; ask it to diagnose, fix or write networks; evaluate behaviour.
- Note: Blog post (2 November 2026), not peer-reviewed; results are early and mostly on small networks. It quickly spawned follow-up preprints.
- Page: https://rikiyat.github.io/blog/weight-space-programming/

#### Theta: A Foundation Model of Neural Networks — Boris Knyazev, Urban Lutz, Damian Falk, David Jin, Aron Asefaw, Léo Meynent, … Damian Borth (2026)
- Type: Model · Status: Preprint · Access: In silico · Systems: Vision model, Language model, Speech / audio model
- Idea: Learn from the networks themselves, the way image models learn from pixels.
- What: Weight Space Labs' Theta is a 3B-parameter model (with 200M and 1B versions) trained directly on the weights of 50,000 curated open-weight networks, selected from a pool of more than 3.2 million Hugging Face models (170B weight tokens). It encodes any network into a compact latent and decodes it back into working weights: 94% of models have their nearest latent neighbour in the same domain, a ResNet-50 compressed 2× and decoded reaches 60.4% ImageNet top-1 (67.4% after 10 latent refinement steps; original 76.3%), and a small CIFAR-10 CNN reaches 66% test accuracy in 2.8× fewer steps by moving through the latent space than with Adam.
- How: Variational autoencoder over tokenised weights with symmetry handling; pretraining on a curated Hugging Face model zoo; embedding, reconstruction, refinement and latent optimisation tests.
- Note: Released 8 December 2026 (project page); arXiv preprint 15 December 2026. Numbers are the lab's own and not yet peer-reviewed. This is the 'whole weight lab' work Amber pointed to. Moved here from Representation Transfer, where the first build had filed it.
- Paper: https://arxiv.org/abs/2612.25075 (arXiv preprint)
- Page: https://weightspacelabs.ai/theta/
- Code: https://github.com/weightspacelabs/theta
- Data: https://huggingface.co/collections/weightspacelabs/theta

#### Weight Space Reasoning: Reading and Writing Weights of Computer Vision Models — Moritz Grävinghoff, Aron Asefaw, Tobias Ettling, Konstantinos Tzevelekakis, Léo Meynent, Damian Falk, … et al. (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model, Vision model
- Idea: An LLM can reason about weights if you show it their statistics.
- What: Proposes weight space reasoning: prompting an off-the-shelf LLM with a task description, a compact representation of a query network and a few examples, instead of training a dedicated weight-space model. Frontier open-weight and proprietary LLMs predict vision models' performance, hyper-parameters and training data and can generate small working classifiers of modest accuracy; per-layer weight statistics are a far more efficient input than raw weights.
- How: Prompt LLMs with raw weights, per-layer statistics or learned embeddings; evaluate prediction and generation tasks.
- Paper: https://arxiv.org/abs/2612.13259 (arXiv preprint)

#### Looped Weight-Space Programming: LLM-Written Transformers for Long Algorithmic Reasoning — Abdelrahman Elsayed, Ahmed Heakl, Abdelrahman Shaker, Fahad Khan, et al. (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: Some solutions fit in the weights but cannot be found by training; an LLM can simply write them.
- What: Instead of running an algorithm in text, a language model writes one step of it directly into the weights of a transformer block, which is then looped as often as the input needs. A written network with 20K weights solves 100% of the Maze-Hard test mazes, while gradient descent on the same architecture solves 0%. The written weights keep working on a maze of 100,000 × 100,000 cells, and the recipe reached 100% on eight more benchmarks.
- How: An LLM writes code that sets every weight by formula and revises it on a development set; the block is then looped.
- Note: Authors' own benchmarks. The written weights sit on a narrow peak: blending in a small share of random weights drops accuracy to 0%.
- Paper: https://arxiv.org/abs/2612.41432 (arXiv preprint)
- Page: https://arxiv.org/abs/2612.41432
- Code: https://github.com/mbzuai-oryx/LoopedWSP

#### Weight-Space Programming as Compilation — Ahmed Bahloul (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model, Vision model
- Idea: Weights as machine code: write the program, compile the network.
- What: Instead of asking a language model to write weights, wsp-compiler turns readable Python logic into network weights deterministically, with no gradient descent. It reports a mean score of 0.962 on eight WeightBench tasks, above the language-model baselines. Compiled networks include exact A* search and a three-layer RISC processor, and their rules can be decompiled back into readable form.
- How: Splicing, fingerprinting, syntax-tree lowering and pruning, compiled from Python to PyTorch weights.
- Note: Single-author preprint with open code.
- Paper: https://arxiv.org/abs/2612.46094 (arXiv preprint)
- Page: https://ahmedehabb.github.io/blog/2026/weight-space-programming-as-compilation/
- Code: https://github.com/ahmedehabb/wsp-compiler

#### A Systematic Study into Weight-Space Programming — Jiawen Dai, Yue Song (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model, Vision model
- Idea: A language model can read what a network knows from its weights, but cannot yet out-write training.
- What: How far can a language model go in reading and writing the weights of other networks? Working only from the trained weights, GPT-6.2 Astra recovered all ten CIFAR-10 class labels of a small image classifier without running it once, and built useful visual features without seeing an image. Its best programs still leaned on fitting to data and consistently fell short of ordinary training.
- How: Same model tested as reader and writer across architectures and tasks, varying its tools, training examples and feedback.
- Note: Read with the GRPO comparison (ding-2026-wsp-versus-grpo) and wsp-compiler.
- Paper: https://arxiv.org/abs/2612.48142 (arXiv preprint)
- Page: https://jiawen-dai.github.io/Systematic-Study-WSP-Page/

### Generating weights

Hypernetworks, diffusion over parameters and prompt-to-weights generators.

#### Accelerating Training with Neuron Interaction and Nowcasting Networks — Boris Knyazev, Abhinav Moudgil, Guillaume Lajoie, Eugene Belilovsky, Simon Lacoste-Julien (2025)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model, Language model
- Idea: Let a network that reads weights predict where training is going.
- What: NiNo periodically 'nowcasts' a network's near-future parameters during Adam training, using a graph neural network over neuron connectivity. Modelling how neurons interact, including in Transformers, lets it predict parameters more accurately than earlier weight nowcasters and accelerate Adam training by up to 50% on vision and language tasks.
- How: Neural-graph GNN that predicts future parameters every few Adam steps.
- Paper: https://arxiv.org/abs/2409.04434 (ICLR 2025)
- Code: https://github.com/SamsungSAILMontreal/nino

#### Text-to-LoRA: Instant Transformer Adaption — Rujikorn Charakorn, Edoardo Cetin, Yujin Tang, Robert Tjarko Lange (2025)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Language model
- Idea: Describe a task in words; receive the weights that do it.
- What: Text-to-LoRA (T2L) is a hypernetwork that builds a LoRA adapter for an LLM in one forward pass from a natural-language description of the task. Trained on 9 pre-trained LoRA adapters, its reconstructed adapters match task-specific ones on their test sets, and it compresses hundreds of LoRAs and generalises zero-shot to unseen tasks.
- How: Hypernetwork conditioned on task-description embeddings, trained by reconstruction and supervised fine-tuning.
- Paper: https://arxiv.org/abs/2506.06105 (ICML 2025)
- Code: https://github.com/SakanaAI/text-to-lora

#### Drag-and-Drop LLMs: Zero-Shot Prompt-to-Weights — Zhiyuan Liang, Dongwen Tang, Yuhao Zhou, Xuanlei Zhao, Mingjia Shi, Wangbo Zhao, … et al. (2025)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Language model, Multimodal model
- Idea: Prompts in, weights out, no training run.
- What: DnD maps a handful of unlabeled task prompts directly to LoRA weight updates: a text encoder turns the prompts into condition embeddings, and a cascaded hyper-convolutional decoder emits the full set of LoRA matrices in seconds. It reports up to 12,000× lower overhead than full fine-tuning and average gains of up to 30% over the strongest training LoRAs on unseen reasoning, maths, coding and multimodal benchmarks.
- How: Prompt-checkpoint pairs; text encoder plus hyper-convolutional parameter generator.
- Paper: https://arxiv.org/abs/2506.16406 (NeurIPS 2025)
- Page: https://jerryliang24.github.io/DnD

#### Neural Network Diffusion — Kai Wang, Dongwen Tang, Boya Zeng, Yida Yin, Zhaopan Xu, Yukun Zhou, … et al. (2024)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Vision model
- Idea: Diffusion can sample weights the way it samples images.
- What: p-diff shows that a standard latent diffusion model can generate high-performing network parameters: an autoencoder compresses a subset of trained parameters into latents, and a diffusion model learns to synthesise those latents from noise. Across architectures and datasets the generated models match or beat the trained ones at little extra cost, and they are not copies of the training checkpoints.
- How: Parameter autoencoder plus latent diffusion; compare generated against trained models and test for memorisation.
- Note: Cited as the arXiv version; an ICLR 2024 submission was withdrawn.
- Paper: https://arxiv.org/abs/2402.13144 (arXiv preprint)
- Code: https://github.com/NUS-HPC-AI-Lab/Neural-Network-Diffusion

#### Learning to Learn with Generative Models of Neural Network Checkpoints — William Peebles, Ilija Radosavovic, Tim Brooks, Alexei A. Efros, Jitendra Malik (2022)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Vision model, Robot / body
- Idea: Prompt a generative model with the loss you want; get the weights.
- What: Trains a conditional diffusion transformer (G.pt) on a dataset of neural-network checkpoints: given starting parameters and a prompted loss, error or return, it predicts the parameter update that achieves it. At test time it optimises networks with unseen parameters in a single update, samples multimodal solutions and scales favourably, in supervised and reinforcement learning.
- How: Diffusion transformer over flattened parameters, conditioned on current parameters and target metric.
- Note: Cited as the arXiv version; no peer-reviewed version was confirmed.
- Paper: https://arxiv.org/abs/2209.12892 (arXiv preprint)
- Video: https://www.wpeebles.com/images/Gpt/website_model.mp4
- Page: https://www.wpeebles.com/Gpt
- Code: https://www.github.com/wpeebles/G.pt

#### Parameter Prediction for Unseen Deep Architectures — Boris Knyazev, Michal Drozdzal, Graham W. Taylor, Adriana Romero-Soriano (2021)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model
- Idea: Skip training: predict the weights of a network you have never seen.
- What: Builds DeepNets-1M, a dataset of diverse computational graphs of architectures, and trains a graph hypernetwork that predicts all the parameters of an unseen network in one forward pass, in a fraction of a second even on a CPU. It predicts all 24 million parameters of a ResNet-50 to reach 60% accuracy on CIFAR-10; on ImageNet some networks approach 50% top-5.
- How: Graph hypernetwork (GHN-2) trained on DeepNets-1M architectures for CIFAR-10 and ImageNet.
- Paper: https://arxiv.org/abs/2110.13100 (NeurIPS 2021)
- Code: https://github.com/facebookresearch/ppuda

#### HyperNetworks — David Ha, Andrew Dai, Quoc V. Le (2016)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Language model, Vision model
- Idea: A genotype network that writes a phenotype network.
- What: One network, the hypernetwork, generates the weights of another, a relation the authors compare to genotype and phenotype. Trained end to end, hypernetworks generate non-shared weights for LSTMs with near state-of-the-art results on character-level language modelling, handwriting generation and translation, and give respectable image-recognition results for CNNs with fewer learnable parameters.
- How: Small network emits layer weights of a main LSTM or CNN; trained jointly with backpropagation.
- Paper: https://arxiv.org/abs/1609.09106 (ICLR 2017)
- Page: https://blog.otoro.net/2016/09/28/hyper-networks/

### Editing & merging weights

Rewriting facts, adding task vectors and merging models directly in weight space.

#### Can Weight-Space Programming Replace GRPO for LLM Post-Training? — Kuiye Ding, Zhen Huang, Han Chen, Ying Zhang, Lu Qin, Hanchen Wang (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: Much of weight-space programming's reported gain is format and stopping repair, not better reasoning.
- What: Tests whether weight-space programming (WSP), in which an LLM agent edits another model's weights directly without gradients, can replace reinforcement learning for post-training. WSP and GRPO are compared under a matched protocol on four reasoning benchmarks, with a Format-Content Split that separates recovering unparsed correct answers from real content gains. WSP turns out to be format and termination repair: on questions whose base answer was already parsed it improves 1 of 20 settings, against 12 for GRPO. Most of its gain comes from rescaling the embeddings of one or two tokens, and constrained decoding with no weight change matches it.
- How: WSP and GRPO compared under a matched protocol across language models and four reasoning benchmarks, with a Format-Content Split, ablations of the edits, a constrained-decoding baseline and cross-task transfer tests.
- Note: Preprint (CC BY 4.0), posted 16 Dec 2026. A critical follow-up to takehi-2026-weight-space-programming; read the two together.
- Paper: https://arxiv.org/abs/2612.25872 (arXiv preprint)

#### WSP4VLA: Cross-Task Generalization in Weight Space Programming for Vision-Language-Action Models — Hankyeol Kim, Jinwoo Park, Woojun Lee, Jaeik Park, et al. (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Robot / body, Multimodal model
- Idea: Share the recipe for the edit, not the edit itself.
- What: A program written by a language model edits a single visual projection in a robot policy so that it copes with a rotated camera or a blurred image. Under camera rotation, SmolVLA succeeded in 59.6% of trials before editing and 58.0% with an update borrowed from other tasks, but 77.7% when the same program was rerun on each task's own images. The rule transfers better than the weights it produces.
- How: One program matches a perturbed view's projection output to the clean view's, tested with SmolVLA and X-VLA on LIBERO and Meta-World.
- Note: Simulation only, with one program. In some settings success on clean images fell.
- Paper: https://arxiv.org/abs/2612.41035 (arXiv preprint)
- Page: https://dsba-lab.github.io/WSP4VLA/

#### Evolutionary Optimization of Model Merging Recipes — Takuya Akiba, Makoto Shing, Yujin Tang, Qi Sun, David Ha (2025)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Language model, Multimodal model
- Idea: Let evolution find the recipe for mixing models.
- What: Uses evolutionary search to discover how to merge diverse open-source models, both in parameter space (how weights are mixed) and in data-flow space (which layers a token passes through). The method produced a Japanese LLM with maths reasoning that reached state-of-the-art results on Japanese benchmarks, beating larger models without being trained for those tasks, and a culturally aware Japanese vision-language model.
- How: CMA-ES search over merge coefficients and layer routing of existing open models.
- Paper: https://arxiv.org/abs/2403.13187 (Nature Machine Intelligence (2025)) doi:10.1038/s42256-024-00975-8
- Video: https://sakana.ai/assets/evolutionary-model-merge/BothSpace.mp4
- Page: https://sakana.ai/evolutionary-model-merge/

#### Steering Language Models with Weight Arithmetic — Constanza Fierro, Fabien Roger (2025)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Language model
- Idea: Steer behaviour by moving the weights, not the activations.
- What: Isolates a behaviour direction in weight space by subtracting the weight deltas of two small fine-tunes, one that induces a behaviour and one that induces its opposite, then adds or removes that direction. Weight steering often generalises further out of distribution than activation steering, reduces sycophancy and under-refusal introduced by task fine-tuning, and gives early evidence that emergent misalignment can be spotted by comparing fine-tuning updates with an 'evil' weight direction.
- How: Contrastive fine-tunes on Qwen2.5-7B-Instruct and others; weight-direction addition; cosine-similarity monitoring of updates.
- Paper: https://arxiv.org/abs/2511.05408 (ICLR 2026)

#### Mass-Editing Memory in a Transformer — Kevin Meng, Arnab Sen Sharma, Alex Andonian, Yonatan Belinkov, David Bau (2023)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Language model
- Idea: Write thousands of memories straight into the weights.
- What: MEMIT extends direct weight editing from single facts to many: it writes thousands of new associations into GPT-J (6B) and GPT-NeoX (20B) at once, exceeding prior editing methods by orders of magnitude.
- How: Locate the MLP layers that store factual associations, then solve for a batched multi-layer weight update.
- Note: The follow-up to ROME (meng-2022-rome, under Interpretability → Steering & editing).
- Paper: https://arxiv.org/abs/2210.07229 (ICLR 2023)
- Page: https://memit.baulab.info
- Code: https://memit.baulab.info

#### Editing Models with Task Arithmetic — Gabriel Ilharco, Marco Tulio Ribeiro, Mitchell Wortsman, Suchin Gururangan, Ludwig Schmidt, Hannaneh Hajishirzi, … et al. (2023)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model, Language model
- Idea: Skills as vectors you can add and subtract in weight space.
- What: A task vector is the fine-tuned weights minus the pre-trained weights: a direction in weight space. Negating it reduces performance on that task with little change elsewhere, adding several improves multiple tasks at once, and analogies of the form 'A is to B as C is to D' let three task vectors improve the fourth task without its data.
- How: Weight differences after fine-tuning; negation, addition and analogy across vision and language models.
- Paper: https://arxiv.org/abs/2212.04089 (ICLR 2023)
- Code: https://github.com/mlfoundations/task_vectors

#### TIES-Merging: Resolving Interference When Merging Models — Prateek Yadav, Derek Tam, Leshem Choshen, Colin Raffel, Mohit Bansal (2023)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Language model, Vision model
- Idea: Merge models by letting each parameter vote on its sign.
- What: Merging several task-specific fine-tuned models into one multitask model loses information through two kinds of parameter interference: redundant small changes, and sign disagreements between models. TIES-Merging trims small changes, elects a sign for each parameter and merges only the values that agree with it, and outperforms earlier merging methods across modalities, model sizes and architectures.
- How: Trim, elect sign and disjoint merge over task vectors.
- Paper: https://arxiv.org/abs/2306.01708 (NeurIPS 2023)
- Code: https://github.com/prateeky2806/ties-merging

#### Fast Model Editing at Scale — Eric Mitchell, Charles Lin, Antoine Bosselut, Chelsea Finn, Christopher D. Manning (2022)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Language model
- Idea: Learn how to turn one correction into a precise weight edit.
- What: MEND trains small auxiliary editor networks that take the gradient from a single desired input-output pair and transform it, via a low-rank decomposition, into a fast local edit of a pre-trained model's weights. It can be trained on one GPU in under a day even for models over 10 billion parameters, and edits T5, GPT, BERT and BART models.
- How: Editor MLPs over rank-one gradient factors; evaluated on fact editing in large language models.
- Paper: https://arxiv.org/abs/2110.11309 (ICLR 2022)
- Page: https://sites.google.com/view/mend-editing

#### Model soups: averaging weights of multiple fine-tuned models improves accuracy without increasing inference time — Mitchell Wortsman, Gabriel Ilharco, Samir Yitzhak Gadre, Rebecca Roelofs, Raphael Gontijo-Lopes, Ari S. Morcos, … et al. (2022)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model, Multimodal model
- Idea: Average the weights, not the predictions.
- What: Instead of keeping only the best model from a hyper-parameter sweep, averaging the weights of several fine-tuned models ('model soups') often improves accuracy and robustness, at no extra inference or memory cost because fine-tuned models tend to lie in one low-error basin. A ViT-G soup reached 90.94% top-1 on ImageNet, a new state of the art at the time.
- How: Uniform and greedy weight averaging of fine-tuned CLIP, ALIGN and ViT-G models.
- Paper: https://arxiv.org/abs/2203.05482 (ICML 2022)
- Code: https://github.com/mlfoundations/model-soups

### Reading circuits from weights

Interpretability from the parameters themselves: weight-sparse models, parameter decomposition, weight-based analysis and model diffing.

#### Learning to Interpret Weight Differences in Language Models — Avichal Goel, Yoon Kim, Nir Shavit, Tony T. Wang (2026)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Language model
- Idea: Ask a fine-tuned model to explain its own weight diff.
- What: Fine-tuning changes a model's weights in ways that are hard to read, and the fine-tuning data is often unavailable. Diff Interpretation Tuning trains an adapter on synthetic, labelled weight diffs so that a fine-tuned model can describe in natural language how it has changed, shown on reporting hidden behaviours and summarising newly learned knowledge.
- How: Synthetic weight diffs with known labels; a DIT adapter applied to compatible fine-tuned models.
- Paper: https://arxiv.org/abs/2510.05092 (ICLR 2026)
- Code: https://github.com/Aviously/diff-interpretation-tuning

#### Individual Parameters in Weight-Sparse Transformers Appear Interpretable — Arnau Marin-Llobet, Stefan Heimersheim (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: An encyclopedia entry for every weight.
- What: Asks whether a single weight can be understood across the whole training distribution, by describing when ablating it changes the model's predictions. An automated LLM pipeline writes a short description for each weight and credits it only if the description holds on held-out text; 12 to 31% of weights in sparse transformers get such a description, more than in dense transformers.
- How: Per-weight ablation on held-out text; LLM-written descriptions verified for generalisation; sparse versus dense comparison.
- Note: Builds on Gao et al. 2025's weight-sparse models.
- Paper: https://arxiv.org/abs/2607.02964 (arXiv preprint)
- Page: https://weightpedia.org/individual-parameters-in-sparse-transformers/

#### LLMs can discover symbolic features by looking at the weights of trained neural networks — Sebastian Johann Wetzel, Andreas Athenodorou, Adam Lantos (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: An LLM with numerical tools can read human-understandable symbolic features straight from a trained network's weights.
- What: Asks whether an LLM can read scientific concepts straight out of network weights. Given only the weights and the activation functions of eight supervised classifiers and twelve unsupervised scalar embedding models trained on scientific data, the LLM (GPT 6.1 sol ultra, with numerical tools) reconstructs the networks and recovers decision boundaries, symmetry invariants and conserved quantities, which are checked against human symbolic-gradient analyses. It struggles when the training data have ambiguous ground truths and when several features interact inside one network.
- How: The LLM receives only the weights and activation functions of small networks trained on scientific data; its interpretations are compared with human symbolic-gradient analyses.
- Note: Preprint (CC BY 4.0), posted 15 Dec 2026. The networks read here are small scientific models, far from the scale of the weight-space foundation models elsewhere in this field.
- Paper: https://arxiv.org/abs/2612.24624 (arXiv preprint)

#### What Language Model Agents Can Infer from the Weights of DNA and Protein Models — Charalampos Koilakos, Alexandros Tzanakakis, Ilias Georgakopoulos-Soares (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model, Other animals
- Idea: Weights reveal structure readily; naming what it means still takes a labelled example.
- What: Can a language model tell what a DNA or protein model learned by reading its weights alone? Five LLM agents worked in a sandbox where running the target model was prohibited and its weights had been scrambled without changing its function. From weights alone, Opus 5.5 put training checkpoints in order in all 54 attempts but named the clade a DNA model was trained on in only 13 of 36, even with eight unlabelled references. One labelled reference per clade raised accuracy across the five LLMs to 92–100%.
- How: LLM agents with a Python sandbox, no forward passes, function-preserving weight scrambling, and graded amounts of reference information.
- Note: Compare kabra-2026-weight-oracles and wetzel-2026-symbolic-features-from-weights. The arXiv HTML has no figure files, so there is no image.
- Paper: https://arxiv.org/abs/2612.39780 (arXiv preprint)
- Page: https://arxiv.org/abs/2612.39780

#### Bilinear MLPs enable weight-based mechanistic interpretability — Michael T. Pearce, Thomas Dooms, Alice Rigg, Jose M. Oramas, Lee Sharkey (2025)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Language model, Vision model
- Idea: Choose an architecture whose weights can be read directly.
- What: Bilinear MLPs, gated linear units without an element-wise nonlinearity, still perform competitively but can be written fully as a third-order tensor. Eigendecomposing their weights reveals interpretable low-rank structure in toy tasks, image classification and language modelling, which the authors use to craft adversarial examples, uncover overfitting and find small language-model circuits from the weights alone.
- How: Eigendecomposition of the bilinear tensor; analyses on MNIST, image classifiers and small language models.
- Paper: https://arxiv.org/abs/2410.08417 (ICLR 2025)

#### Interpretability in Parameter Space: Minimizing Mechanistic Description Length with Attribution-based Parameter Decomposition — Dan Braun, Lucius Bushnaq, Stefan Heimersheim, Jake Mendel, Lee Sharkey (2025)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: Decompose the weights themselves into mechanisms.
- What: Attribution-based Parameter Decomposition (APD) decomposes a network's parameters, not its activations, into components that sum to the original weights, are few for any given input, and are as simple as possible, aiming at a minimal description of the network's mechanisms. In toy settings it recovers features in superposition, separates compressed computations and finds cross-layer distributed representations.
- How: Optimise parameter components for faithfulness, minimality and simplicity using attributions.
- Note: Cited as the arXiv version; no peer-reviewed version was confirmed.
- Paper: https://arxiv.org/abs/2501.14926 (arXiv preprint)

#### Stochastic Parameter Decomposition — Lucius Bushnaq, Dan Braun, Lee Sharkey (2025)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: Make weight-level decomposition practical.
- What: Stochastic Parameter Decomposition (SPD) makes linear parameter decomposition, which writes a network's parameters as a sum of sparsely used vectors in parameter space, more scalable and less sensitive to hyper-parameters than APD. It decomposes somewhat larger and more complex models, avoids shrinkage of the learned parameters and better identifies ground-truth mechanisms in toy models.
- How: Stochastic masking of parameter subcomponents linked to causal mediation; open library.
- Note: Cited as the arXiv version; no peer-reviewed version was confirmed.
- Paper: https://arxiv.org/abs/2506.20790 (arXiv preprint)
- Code: https://github.com/goodfire-ai/spd

#### A Toy Model of Interference Weights — Chris Olah, Nicholas L Turner, Tom Conerly (2025)
- Type: Paper · Access: In silico · Systems: Language model
- Idea: Not every weight means something; some are the cost of superposition.
- What: When features are in superposition, the weights connecting them are forced into superposition too: 'interference weights' that genuinely connect features but are essentially noise the model does not want. The note demonstrates them in toy models, compares principled and heuristic definitions, and argues they are a central obstacle to moving from per-example attribution graphs to global circuit analysis of the weights.
- How: Toy-model experiments and definitions of interference weights.
- Note: An informal note (29 July 2025); the authors ask readers to take all claims with low confidence.
- Paper: https://www.transformer-circuits.pub/2025/interference-weights/index.html (Transformer Circuits Thread (informal note))
- Page: https://www.transformer-circuits.pub/2025/interference-weights/index.html

#### Weight-sparse transformers have interpretable circuits — Leo Gao, Achyuta Rajaram, Jacob Coxon, Soham V. Govande, Bowen Baker, Dan Mossing (2025)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Language model
- Idea: Train models whose wiring is sparse enough to read.
- What: OpenAI trains language models in which most weights are zero, so each neuron has only a few connections, then prunes each model to the circuit for a task. Circuits pruned from these sparse models are roughly 16 times smaller than those from dense models of comparable pretraining loss, and scaling total parameters improves the capability-interpretability frontier; bridges to dense models are explored as a preliminary step.
- How: Weight-sparse pretraining, task-specific pruning, circuit evaluation and released visualisations.
- Paper: https://arxiv.org/abs/2511.13653 (ICML 2026 (PMLR 306))
- Page: https://openai.com/index/understanding-neural-networks-through-sparse-circuits/
- Code: https://github.com/openai/circuit_sparsity

#### Sparse Crosscoders for Cross-Layer Features and Model Diffing — Jack Lindsey, Adly Templeton, Jonathan Marcus, Thomas Conerly, Joshua Batson, Christopher Olah (2024)
- Type: Tool / method · Access: In silico · Systems: Language model
- Idea: Diff two models the way you diff two versions of code.
- What: Introduces sparse crosscoders, a variant of sparse autoencoders that reads and writes to several layers at once. Because they learn one shared set of features across layers, and across models, they resolve cross-layer superposition and enable 'model diffing': comparing one model before and after fine-tuning, or entirely different models, feature by feature.
- How: Dictionary learning over concatenated activations of several layers or models; preliminary experiments.
- Note: A research update (25 October 2024) that the authors ask to read as preliminary lab-meeting results. It works on activations, but its model-diffing use asks what changed in the weights.
- Page: https://transformer-circuits.pub/2024/crosscoders/index.html

### Symmetries & geometry of weight space

Mode connectivity, permutation symmetry, lottery tickets and the shape of the loss landscape.

#### The Role of Permutation Invariance in Linear Mode Connectivity of Neural Networks — Rahim Entezari, Hanie Sedghi, Olga Saukh, Behnam Neyshabur (2021)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Vision model
- Idea: Many apparent valleys may be one valley seen through permutations.
- What: Conjectures that once the permutation symmetry of hidden units is taken into account, solutions found by SGD will likely have no loss barrier on the straight line between them. Extensive empirical attempts fail to refute the conjecture, and a preliminary theoretical result supports it, with implications for lottery tickets, distributed training and ensembles.
- How: Simulated-annealing search over neuron permutations; barrier measurement across architectures and tasks.
- Note: Cited as the arXiv version: the published venue could not be confirmed from the arXiv record or OpenReview during this build.
- Paper: https://arxiv.org/abs/2110.06296 (arXiv preprint)

#### The Lottery Ticket Hypothesis: Finding Sparse, Trainable Neural Networks — Jonathan Frankle, Michael Carbin (2019)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model
- Idea: Inside a big random network hides a small one that was lucky from the start.
- What: Pruning can remove over 90% of a trained network's parameters, but the sparse networks are hard to train from scratch. The paper finds that standard pruning uncovers subnetworks whose original initial weights make them trainable ('winning tickets'): at 10–20% of the size of fully connected and convolutional networks on MNIST and CIFAR-10, they reach comparable accuracy, and above that size they learn faster and reach higher accuracy.
- How: Iterative magnitude pruning with rewinding to the original initialisation.
- Note: Follow-up: Frankle et al., 'Linear Mode Connectivity and the Lottery Ticket Hypothesis' (ICML 2020, arXiv:1912.05671) ties winning tickets to stability under SGD noise. No allowed image or authors' video was found, so the card is typographic.
- Paper: https://arxiv.org/abs/1803.03635 (ICLR 2019)

#### Visualizing the Loss Landscape of Neural Nets — Hao Li, Zheng Xu, Gavin Taylor, Christoph Studer, Tom Goldstein (2018)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model
- Idea: A picture of the terrain that training walks on.
- What: Introduces 'filter normalisation' to make loss-surface plots comparable across networks, then visualises how architecture choices such as skip connections, and training parameters such as batch size, change the shape of the minimisers that training finds and how they generalise.
- How: Random-direction slices of the loss in weight space with filter normalisation; 1D and 2D plots.
- Paper: https://arxiv.org/abs/1712.09913 (NeurIPS 2018)
- Code: https://github.com/tomgoldstein/loss-landscape

#### Loss Surfaces, Mode Connectivity, and Fast Ensembling of DNNs — Timur Garipov, Pavel Izmailov, Dmitrii Podoprikhin, Dmitry Vetrov, Andrew Gordon Wilson (2018)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model
- Idea: Good solutions are not isolated islands; they are joined by paths.
- What: Shows that separately trained optima of deep networks are connected by simple curves in weight space along which training and test accuracy stay nearly constant, and gives a procedure to find these paths. The insight yields Fast Geometric Ensembling, which trains a strong ensemble in the time of one model on CIFAR-10, CIFAR-100 and ImageNet.
- How: Train Bezier and polyline paths between minima; cyclical learning-rate ensembling.
- Paper: https://arxiv.org/abs/1802.10026 (NeurIPS 2018)
- Code: https://github.com/timgaripov/dnn-mode-connectivity

#### Essentially No Barriers in Neural Network Energy Landscape — Felix Draxler, Kambis Veschgini, Manfred Salmhofer, Fred A. Hamprecht (2018)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model
- Idea: Between two good networks, the landscape is flat.
- What: Constructs continuous paths between minima of modern architectures on CIFAR-10 and CIFAR-100 with a method borrowed from chemistry (nudged elastic band) and finds them essentially flat in both training and test loss. Networks therefore have enough capacity for structural changes between minima, and each minimum has at least one vanishing Hessian eigenvalue beyond those from trivial invariances.
- How: Nudged elastic band (AutoNEB) path finding between independently trained minima.
- Paper: https://arxiv.org/abs/1803.00885 (ICML 2018 (PMLR 80))

## Neural Organoids & Biological Computing

Living neural tissue as a computer: brain organoids and cultured networks that learn tasks, reservoir computing in tissue, foundation models of organoid activity, grafts into animal brains, and the platforms renting out wetware.

### Organoid intelligence

The research programme and its roadmaps.

#### Computing inspired by the brain: a journey from algorithms to organoids — Paris Brown, Shyni Varghese (2026)
- Type: Review / perspective · Status: Peer-reviewed · Systems: Organoid, Human, Brain model
- Idea: One lineage: logic, neural nets, neuromorphic chips, then living tissue.
- What: A review tracing brain-inspired computing from symbolic logic through artificial neural networks and neuromorphic processors to biohybrid computers built with living neural organoids. It sets out what organoid intelligence could offer and the technical, biological and ethical challenges it faces.
- How: Narrative review.
- Note: Useful as a map that puts brains, ANNs, neuromorphic hardware and organoids side by side. No open-licence image available.
- Paper: https://doi.org/10.1038/s43588-026-01012-x (Nature Computational Science 6:686–696) doi:10.1038/s43588-026-01012-x
- Page: https://doi.org/10.1038/s43588-026-01012-x

#### Human brain organoids record the passage of time over multiple years — Irene Faravelli, Noelia Antón-Bolaños, Anqi Wei, Tyler Faits … Paola Arlotta (2026)
- Type: Paper · Status: Peer-reviewed · Access: In vitro · Systems: Organoid, Human
- Idea: Organoids are not stuck at the fetal stage: they keep a clock for years.
- What: Human brain organoids were kept for 5 years in culture. They aged transcriptionally with cell-type specificity, their predicted epigenomic age tracked time in vitro and paralleled ageing in vivo, and old progenitors mixed into young organoids skipped early neuron types, showing a memory of time spent in culture.
- How: Five-year cultures; transcriptomic maturation modules, whole-genome methylation clocks and chimeric organoids.
- Note: Matters for organoid computing because substrate age and maturity change what the tissue can do.
- Paper: https://doi.org/10.1038/s41586-026-10877-x (Nature 657:713–723) doi:10.1038/s41586-026-10877-x
- Page: https://doi.org/10.1038/s41586-026-10877-x

#### Organoid Array Computing: The Design Space of Organoid Intelligence — Jenn Leung, Chloe Loewith, Ivar Frisch (2025)
- Type: Paper · Status: Peer-reviewed · Systems: Organoid
- Idea: Design the architecture of organoid computers before the biology is ready.
- What: A design-led essay from Antikythera's Synthetic Intelligence studio that treats organoid intelligence as a possible new form of AI and sketches an in-vitro/in-silico architecture of organoid arrays, modality-specific nodes and interfaces. It maps the design space rather than reporting experiments.
- How: Speculative design and architecture proposal.
- Note: Closest design precedent for networked organoid systems; its ideas about passing learned content between organoids are proposals. No allowed image found.
- Paper: https://doi.org/10.1162/ANTI.5CZM (Antikythera Digital Journal (MIT Press)) doi:10.1162/ANTI.5CZM
- Page: https://ualresearchonline.arts.ac.uk/id/eprint/24036/

#### Human neural organoid microphysiological systems show the building blocks necessary for basic learning and memory — Dowlette-Mary Alam El Din, Leah Moenkemoeller, Alon Loeffler, Forough Habibollahi … et al. (2025)
- Type: Paper · Status: Peer-reviewed · Access: In vitro · Systems: Organoid, Human
- Idea: Before asking organoids to learn, check they have the cellular parts for learning.
- What: Neural organoids from human iPSCs showed synapse formation, glutamatergic and GABAergic receptors, basal and evoked immediate-early gene expression, functional connectivity, criticality, and short- and long-term potentiation and depression after input-specific theta-burst stimulation.
- How: Gene expression, MEA electrophysiology, pharmacology and theta-burst plasticity protocols.
- Paper: https://doi.org/10.1038/s42003-025-08632-5 (Communications Biology 8:1237) doi:10.1038/s42003-025-08632-5
- Page: https://doi.org/10.1038/s42003-025-08632-5

#### Organoid intelligence (OI): the new frontier in biocomputing and intelligence-in-a-dish — Lena Smirnova, Brian S. Caffo, David H. Gracias, Qi Huang … Thomas Hartung (2023)
- Type: Review / perspective · Status: Peer-reviewed · Access: In vitro · Systems: Organoid, Human
- Idea: Treat a brain organoid as a computer you train, and design the ethics in from day one.
- What: Coins 'organoid intelligence' and lays out a multidisciplinary programme to use human brain organoids as genuine biological computers. It combines standardised, myelinated 3D organoids, microfluidic perfusion and 3D microelectrode arrays with stimulus-response training, and envisages organoids networked with sensors, output devices, retinal organoids and each other, with an embedded-ethics process running alongside.
- How: Perspective and roadmap from a Johns Hopkins-led consortium.
- Note: A programme statement: its promises of faster decisions and energy efficiency are goals, not results.
- Paper: https://doi.org/10.3389/fsci.2023.1017235 (Frontiers in Science 1:1017235) doi:10.3389/fsci.2023.1017235
- Video: https://www.youtube.com/watch?v=Dgihhl2SR20
- Page: https://www.frontiersin.org/journals/science/articles/10.3389/fsci.2023.1017235/full

#### The Baltimore declaration toward the exploration of organoid intelligence — Thomas Hartung, Lena Smirnova, Itzy E. Morales Pantoja, Akwasi Akwaboah … et al. (43 authors) (2023)
- Type: Law / policy · Status: Peer-reviewed · Access: In vitro · Systems: Organoid, Human
- Idea: The field announced itself together with its ethics agenda.
- What: A declaration from the participants of the first Organoid Intelligence Workshop (22–24 February 2022) calling on the international scientific community to explore human brain organoid cultures for biocomputing, brain-machine interfaces and dementia research, while addressing the ethical implications from the start.
- How: Consensus statement (editorial) by 43 workshop participants.
- Note: Companion to Smirnova et al. 2023 in the same journal. Video: Frontiers Forum Deep Dive with Hartung and colleagues.
- Paper: https://doi.org/10.3389/fsci.2023.1068159 (Frontiers in Science 1:1068159) doi:10.3389/fsci.2023.1068159
- Video: https://www.youtube.com/watch?v=3dIjWDCchtc
- Page: https://www.frontiersin.org/journals/science/articles/10.3389/fsci.2023.1068159/full

#### Complex Oscillatory Waves Emerging from Cortical Organoids Model Early Human Brain Network Development — Cleber A. Trujillo, Richard Gao, Priscilla D. Negraes, Jing Gu … Alysson R. Muotri (2019)
- Type: Paper · Status: Peer-reviewed · Access: In vitro · Systems: Organoid, Human
- Idea: A dish of cortex develops brain waves on roughly the schedule of a premature baby.
- What: Human cortical organoids grown for months showed steadily increasing electrical activity, with periodic oscillatory network events that depended on glutamatergic and GABAergic signalling. The activity later became more irregular, and synchronous network events resembled features of preterm human EEG.
- How: Months-long multi-electrode array recordings of cortical organoids, compared with preterm neonatal EEG features.
- Note: Compares developmental statistics across modalities, not the encoding of the same stimulus. Video: UCTV talk on the study.
- Paper: https://doi.org/10.1016/j.stem.2019.08.002 (Cell Stem Cell 25:558–569) doi:10.1016/j.stem.2019.08.002
- Video: https://www.youtube.com/watch?v=rkpo7R8UOlc
- Page: https://today.ucsd.edu/story/machine-learning-algorithm-cant-distinguish-these-lab-mini-brains-from-preemie-babies

#### Cerebral organoids model human brain development and microcephaly — Madeline A. Lancaster, Magdalena Renner, Carol-Anne Martin, Daniel Wenzel … Jürgen A. Knoblich (2013)
- Type: Paper · Status: Peer-reviewed · Access: In vitro · Systems: Organoid, Human
- Idea: Stem cells can self-organise into a pea-sized model of the developing human brain.
- What: Introduces cerebral organoids: three-dimensional cultures grown from human pluripotent stem cells that develop several discrete but interdependent brain regions, including a cerebral cortex with organised progenitor zones and abundant outer radial glia. Using patient-derived iPSCs and RNA interference, the organoids reproduced premature neuronal differentiation in microcephaly, a disorder that mouse models capture poorly.
- How: Human pluripotent stem cells grown in 3D Matrigel droplets in a spinning bioreactor; histology, RNAi and patient iPSCs.
- Note: The starting point for everything in this field; it is about development and disease, not computation. Video: Lancaster's own TED-Ed lesson.
- Paper: https://doi.org/10.1038/nature12517 (Nature 501:373–379) doi:10.1038/nature12517
- Video: https://www.youtube.com/watch?v=s_LxZx42sIk
- Page: https://doi.org/10.1038/nature12517

### Learning in a dish

Cultured neurons and organoids learning games and control tasks.

#### Living Human Brain Cells Play DOOM on a CL1 — Cortical Labs (2026)
- Type: Demo · Access: In vitro · Systems: Cultured neurons, Human
- Idea: From Pong to DOOM: the demo that made biocomputing go viral.
- What: A Cortical Labs video showing a CL1 unit running the 1993 first-person shooter DOOM through the Cortical Cloud, with human neurons on a chip receiving the game as stimulation and their activity decoded into moves.
- How: Company demo using the CL1 cloud API.
- Note: A company demo, not a controlled experiment: there is no measure of learning.
- Video: https://www.youtube.com/watch?v=yRV8fSw6HaE
- Page: https://www.youtube.com/watch?v=yRV8fSw6HaE

#### Goal-directed learning in cortical organoids — Ash Robbins, Hunter E. Schweiger, Sebastian Hernandez, Alex Spaeth … Mohammed A. Mostajo-Radji (2026)
- Type: Paper · Status: Peer-reviewed · Access: In vitro · Systems: Organoid, Mouse
- Idea: An AI coach picks which neurons to stimulate, and the organoid learns to balance, for a while.
- What: Mouse cortical organoids were embodied in a pole-balancing (cartpole) task through closed-loop electrophysiology. For most organoids, training signals chosen by reinforcement learning gave better performance than random or no training signals; the institution reports winning rates rising from 4.5% with random training to 46%. Gains did not persist after a 45-minute rest, and blocking AMPA and NMDA receptors abolished them.
- How: HD-MEA closed loop; RL-selected high-frequency training stimulation vs random and none; pharmacological blockade.
- Note: The 4.5% → 46% figures come from the UC Santa Cruz release, not the abstract. No retention after rest.
- Paper: https://doi.org/10.1016/j.celrep.2026.116984 (Cell Reports 45:116984) doi:10.1016/j.celrep.2026.116984
- Page: https://www.eurekalert.org/news-releases/1116917

#### Online supervised learning of temporal patterns in biological neural networks under feedback control — Yuki Sono, Hideaki Yamamoto, Yusei Nishi, Takuma Sumi … et al. (2026)
- Type: Paper · Status: Peer-reviewed · Access: In vitro · Systems: Cultured neurons
- Idea: Living networks can be taught to produce rhythms, like a reservoir computer that writes back to itself.
- What: Cultured cortical neurons in microfluidic devices on high-density MEAs were trained in real-time closed loop, with a linear decoder and fixed feedback weights, to generate periodic and chaotic signals. Feedback turned irregular activity into low-dimensional structured dynamics; networks sustained oscillations with target periods from 4 to 30 s, and microfluidic modularity was key to suppressing excessive synchrony.
- How: FORCE-style online training of a linear readout with feedback stimulation; microfluidic modular cultures.
- Paper: https://doi.org/10.1073/pnas.2521560123 (PNAS) doi:10.1073/pnas.2521560123
- Page: https://doi.org/10.1073/pnas.2521560123

#### Embodied Neurocomputation: A Framework for Interfacing Biological Neural Cultures with Scaled Task-Driven Validation — Johnson Zhou, Daniel Tanneberg, Forough Habibollahi, Alon Loeffler … et al. (2026)
- Type: Paper · Status: Peer-reviewed · Access: In vitro · Systems: Cultured neurons, Human
- Idea: Most of the work in biocomputing is finding the right interface: 12 of about 1,300 encodings learned.
- What: Human neural cultures on Cortical Labs CL1 units controlled an agent navigating an odour-style gradient in a grid world. Evaluating about 1,300 encoding configurations over more than 4,000 hours of real-time interaction found 12 that consistently showed learning, and these beat optimised DQN agents given the same interaction budget.
- How: Large-scale closed-loop parameter search across 26 CL1 units; budget-matched DQN baselines and replay controls.
- Note: Accepted at NeurIPS 2026 (arXiv comment and Cortical Labs release); Cortical Labs with Honda Research Institute Europe. The screening cost is not part of the matched budget.
- Paper: https://arxiv.org/abs/2605.13315 (NeurIPS 2026 (arXiv:2605.13315))
- Page: https://corticallabs.com/press/living-neurons-learn-to-navigate/

#### Closed-loop control of in vitro neuronal activity using reinforcement learning after in silico pre-training — Eduardo Carvalho, José Mateus, Ricardo Pinto, Miguel Aroso, Paulo Aguiar (2026)
- Type: Paper · Status: Preprint · Access: In vitro · Systems: Cultured neurons, Brain model
- Idea: Train the controller on a digital twin, then drive real neurons with it.
- What: An RL control policy for network bursting was trained in a biophysically calibrated digital twin and transferred directly to living cultured neurons, where it beat heuristic controls with constrained stimulation. Calcium imaging showed the agent exploiting local network topology and intrinsic temporal dynamics.
- How: Sim-to-tissue RL transfer; brain-on-chip cultures with concurrent calcium imaging.
- Paper: https://doi.org/10.64898/2026.07.13.738298 (bioRxiv) doi:10.64898/2026.07.13.738298
- Page: https://www.biorxiv.org/content/10.64898/2026.07.13.738298v1

#### A reinforcement learning framework for goal-directed stimulation of engineered neuronal networks — Benedikt Maurer, Vaiva Vasiliauskaitė, Julian Hengsteler, Gino Cathomen … et al. (2026)
- Type: Tool / method · Status: Preprint · Access: In vitro · Systems: Cultured neurons
- Idea: Let an RL agent search for the stimulation that makes living circuits do what you want.
- What: Extends inkube, a low-cost open-source electrophysiology system, with closed-loop control so independent RL agents can choose stimulation patterns for microfluidically patterned neuronal networks. Agents learned, relative to random stimulation, to find patterns that lengthen clockwise circular firing sequences, converging on non-trivial patterns across the full action space.
- How: Open hardware/software; millisecond round-trip closed loop; benchmark of RL agents on engineered recurrent networks.
- Note: eLife reviewed preprint; all hardware and software open.
- Paper: https://doi.org/10.7554/eLife.112316.1 (eLife reviewed preprint 112316) doi:10.7554/eLife.112316.1
- Page: https://elifesciences.org/reviewed-preprints/112316

#### Stimulus-Evoked Network Dynamics in Human Cortical Organoids: An Invariant Synchronous Response, Frequency-Dependent Bidirectional Plasticity, and the Reproducibility of Organoid Intelligence — Esmaeil S. Nadimi, Anne W. Mikkelsen, Vinay C. Gogineni, Jan-Matthias Braun, … Helle Bogetofte (2026)
- Type: Paper · Status: Preprint · Access: In vitro · Systems: Organoid
- Idea: Whether an organoid seems to learn from stimulation depends on the stimulation regime, so plasticity cannot be assumed to be stable.
- What: Organoid intelligence assumes that stimulus-evoked plasticity is a stable, reliable property of the tissue. The authors test this directly in human cortical organoids on high-density microelectrode arrays. Under both stimulation regimes the evoked response was a fast, near-synchronous, network-wide burst with no measurable outward propagation. The direction of plasticity depended on the regime: bursts of ten pulses at 1 kHz progressively depressed and spatially contracted the response, while bursts of ten pulses at 20 Hz facilitated it.
- How: Human cortical organoids on high-density microelectrode arrays, two burst regimes that differ in intra-burst frequency, and a graph-computational framework that quantifies how evoked signals propagate.
- Note: Preprint (CC0 1.0), posted 15 Dec 2026. A caution for the organoid-learning entries: the same tissue shows depression or facilitation depending on the stimulation regime.
- Paper: https://arxiv.org/abs/2612.24080 (arXiv preprint)

#### DishBrain outperformed by a Stationary Paddle: How Experimental Errors Explain Apparent Learning in Biological Neural Cultures — Johannes Tang Reuss, Anton Wøldike Friis (2026)
- Type: Paper · Status: Preprint · Access: In vitro · Systems: Cultured neurons
- Idea: Before asking whether neurons learned, check whether the game got easier.
- What: A reanalysis of the 2022 DishBrain experiment, in which cultured neurons were reported to learn Pong. The ball was served in a fixed sequence that differed between stimulated cultures and resting controls, and the stimulated cultures got particularly easy serves after the first five minutes. In a rebuilt game with the same serves, a paddle that never moved improved more than the human or mouse cultures did.
- How: Rally length reanalysed by serve number, serve angles extracted from gameplay recordings, and non-adaptive paddles run in a reconstruction of the original game.
- Note: A preprint, not yet peer reviewed. It challenges the learning claim of this one experiment, not every later study of cultures. Read with Kagan et al. 2022.
- Paper: https://www.biorxiv.org/content/10.64898/2026.12.18.775378v1 (bioRxiv preprint) doi:10.64898/2026.12.18.775378
- Page: https://www.biorxiv.org/content/10.64898/2026.12.18.775378v1

#### Drug treatment alters performance in a neural microphysiological system of information processing — Bradley Watmuff, Forough Habibollahi, Candice Desouza, Moein Khajehnejad … Brett J. Kagan (2025)
- Type: Paper · Status: Peer-reviewed · Access: In vitro · Systems: Cultured neurons, Human
- Idea: A game score can be a drug assay for living neural networks.
- What: Hyperactive NGN2 glutamatergic human neurons were tested in DishBrain with three anti-seizure drugs. All three altered spontaneous firing, but only carbamazepine at 200 µM significantly improved gameplay, the first reported change in synthetic biological intelligence after drug treatment; only inhibitory compounds enhanced goal-directed activity.
- How: DishBrain closed-loop Pong with phenytoin, perampanel and carbamazepine dose-response.
- Paper: https://doi.org/10.1038/s42003-025-08194-6 (Communications Biology 8) doi:10.1038/s42003-025-08194-6
- Page: https://doi.org/10.1038/s42003-025-08194-6

#### Dynamic Network Plasticity and Sample Efficiency in Biological Neural Cultures: A Comparative Study with Deep Reinforcement Learning — Moein Khajehnejad, Forough Habibollahi, Alon Loeffler, Aswin Paul, Adeel Razi, Brett J. Kagan (2025)
- Type: Paper · Status: Peer-reviewed · Access: In vitro · Systems: Cultured neurons
- Idea: With only a few minutes of experience, neurons in a dish beat deep RL at Pong.
- What: Analysing DishBrain cultures in low-dimensional embeddings separated rest from gameplay and showed connectivity changing during play. In a simplified Pong with samples limited to a real-world time course, the cultures outperformed DQN, A2C and PPO deep RL agents on several game measures, which the authors read as higher sample efficiency.
- How: Dimensionality reduction and connectivity analysis of HD-MEA spiking; matched-sample comparison with DQN, A2C and PPO.
- Note: The advantage holds only under the small real-time sample budget.
- Paper: https://doi.org/10.34133/cbsystems.0336 (Cyborg and Bionic Systems 6:0336) doi:10.34133/cbsystems.0336
- Page: https://doi.org/10.34133/cbsystems.0336

#### Critical dynamics arise during structured information presentation within embodied in vitro neuronal networks — Forough Habibollahi, Brett J. Kagan, Anthony N. Burkitt, Chris French (2023)
- Type: Paper · Status: Peer-reviewed · Access: In vitro · Systems: Cultured neurons
- Idea: Near-critical dynamics come from structured input, but learning also needs feedback.
- What: Using cortical cultures trained to play simplified Pong, the study found that task-related structured input reorganised the networks towards a near-critical state, and better game performance correlated with proximity to criticality. Criticality alone was not enough for learning without information about the consequences of previous actions.
- How: DishBrain recordings analysed with neuronal avalanche and criticality metrics.
- Note: Authors are Cortical Labs employees.
- Paper: https://doi.org/10.1038/s41467-023-41020-3 (Nature Communications 14:5287) doi:10.1038/s41467-023-41020-3
- Page: https://doi.org/10.1038/s41467-023-41020-3

#### In vitro neurons learn and exhibit sentience when embodied in a simulated game-world — Brett J. Kagan, Andy C. Kitchen, Nhi T. Tran, Forough Habibollahi … et al. (2022)
- Type: Paper · Status: Peer-reviewed · Access: In vitro · Systems: Cultured neurons, Human, Mouse
- Idea: Give neurons a world and feedback about their actions, and they start to play.
- What: DishBrain embeds human or rodent neurons cultured on a high-density multi-electrode array in a simulated game of Pong, encoding ball position as stimulation and reading paddle movement from activity. Guided by active inference, the cultures showed apparent learning within five minutes of real-time play that control conditions did not, and closed-loop structured feedback was needed for it.
- How: Closed-loop HD-MEA stimulation and recording; rest, media-only and in-silico controls.
- Note: The word 'sentience' in the title drew strong criticism (see Balci et al. 2023). Video: IEEE Spectrum explainer.
- Paper: https://doi.org/10.1016/j.neuron.2022.09.001 (Neuron 110:3952–3969) doi:10.1016/j.neuron.2022.09.001
- Video: https://www.youtube.com/watch?v=GJaXiR_uvVI
- Page: https://doi.org/10.1016/j.neuron.2022.09.001

### Reservoir computing in tissue

Using organoid dynamics as a reservoir for recognition and prediction.

#### Computing with Living Neurons: Chaos-Controlled Reservoir Computing with Knowledge Transplant — Seung Hyun Kim, Zhi Dou, Gaurav Upadhyay, Anay Pattanaik … Mattia Gazzola (2026)
- Type: Paper · Status: Preprint · Access: In vitro · Systems: Cultured neurons
- Idea: Tame each culture's chaos, then transplant what one culture learned into another.
- What: Chaos-controlled reservoir computing first identifies each culture's dynamical signature, then stabilises its activity with low-power optical chaos control before training a readout. Across hundreds of samples it improved accuracy and model longevity by about 300% over standard reservoir computing. 'Knowledge Transplant' moves a reservoir map learned on an expert culture to an attractor-equivalent student culture, cutting training to minutes.
- How: Phase-portrait attractor identification, optical chaos control, readout training, attractor-matched transfer.
- Note: What transfers is a readout mapping between cultures, not weights written into tissue.
- Paper: https://arxiv.org/abs/2604.02552 (arXiv preprint)
- Page: https://arxiv.org/abs/2604.02552

#### Brain organoid computing for robotic decision-making — Hongwei Cai, Chunhui Tian, Yang Yang, Yantao Xing … Feng Guo (2026)
- Type: Paper · Status: Preprint · Access: In vitro · Systems: Organoid, Human, Robot / body
- Idea: An organoid becomes the decision layer of a humanoid robot.
- What: Brainobot uses brain organoid reservoir computing as the high-level decision layer of a humanoid robot in closed loop: sensor data go into the organoid and decoded activity becomes motor actions. As proof of concept the robot grasped objects and chased a laser, and the authors report cross-task adaptivity and low energy use.
- How: Organoid reservoir on MEA coupled to a humanoid robot's sensors and actuators.
- Note: Biohybrid intelligence in Amber's list. Preprint from the Brainoware group; results are representative demonstrations, and the robot policy is not shown to live in the tissue. bioRxiv licence does not allow figure reuse; no other image found.
- Paper: https://doi.org/10.64898/2026.09.09.750426 (bioRxiv) doi:10.64898/2026.09.09.750426
- Page: https://www.biorxiv.org/content/10.64898/2026.09.09.750426v1

#### Encoding tactile stimuli for Braille recognition with organoids — Tianyi Liu, Hemma Philamore, Benjamin Ward-Cherrier (2026)
- Type: Paper · Status: Peer-reviewed · Access: In vitro · Systems: Organoid, Human, Robot / body
- Idea: Three organoids read Braille better, and more robustly, than one.
- What: Event-based tactile recordings from an Evetac sensor were encoded as electrical stimulation of human forebrain organoids on FinalSpark's Neuroplatform, and an external classifier read the 26 Braille letters from their responses. Accuracy was 61% with one organoid and 83% with a three-organoid ensemble, which was also more robust to artificially added noise.
- How: Systematic stimulation-parameter mapping; open-loop encoding of tactile events; SVM readout; comparison with direct decoding of the stimulation pattern.
- Note: Includes a direct no-tissue baseline: clean ensemble accuracy is comparable to decoding the stimulation itself, so the gain is robustness, not raw accuracy.
- Paper: https://doi.org/10.3389/frai.2026.1800219 (Frontiers in Artificial Intelligence 9:1800219) doi:10.3389/frai.2026.1800219
- Page: https://www.frontiersin.org/journals/artificial-intelligence/articles/10.3389/frai.2026.1800219/full
- Data: https://doi.org/10.5523/bris.19qmlywobvl3u22pzo67z3bc6l

#### Brain organoid reservoir computing for artificial intelligence — Hongwei Cai, Zheng Ao, Chunhui Tian, Zhuhao Wu … Feng Guo (2023)
- Type: Paper · Status: Peer-reviewed · Access: In vitro · Systems: Organoid, Human
- Idea: Let a living organoid be the reservoir; train only the readout.
- What: Brainoware uses a human brain organoid on a multi-electrode array as the reservoir in a reservoir-computing system: inputs arrive as spatiotemporal electrical stimulation and a software readout decodes the organoid's responses. The organoid showed nonlinear dynamics and fading memory, and the hybrid system was applied to speech recognition (identifying speakers from vowel recordings) and to predicting a nonlinear equation.
- How: Electrical encoding of audio and time series into an organoid on an MEA; digital readout trained on evoked responses.
- Note: Indiana University with Cincinnati Children's (organoids). Speaker identity, not vowel meaning; the software readout is part of the classifier. Image: an organoid section from co-author institution Cincinnati Children's release, not the journal figure.
- Paper: https://www.nature.com/articles/s41928-023-01069-w (Nature Electronics 6:1032–1039) doi:10.1038/s41928-023-01069-w
- Page: https://scienceblog.cincinnatichildrens.org/brain-organoids-power-new-wave-of-computer-science-innovation/

### Models of living networks

Foundation models and benchmarks for organoid and culture activity.

#### Multi-organoid loop cerebral connectoids exhibit enhanced neuronal network dynamics and sequence-specific entrainment — Tomoya Duenki, Yoshiho Ikeuchi (2026)
- Type: Paper · Status: Peer-reviewed · Access: In vitro · Systems: Organoid
- Idea: Wire organoids into a ring, and the ring can be taught an order.
- What: Several human cerebral organoids were joined by axon bundles in microfluidic devices to form loops of three or four. Compared with single organoids and connected pairs, larger loops tended to show more complex activity, with longer active periods and more bursts, and their activity moved closer to a critical state. Stimulating the organoids with light in a set order could change the path that spontaneous activity later took through the loop.
- How: Microfluidic chambers guide axons between organoids; network activity is compared by loop size, with drugs and sequential optogenetic stimulation.
- Note: Published in January 2026; found now through a December Research Highlight. Follows the group's 2024 study of two connected organoids. The licence (CC BY-NC-ND) is not on the gallery's list for figures, so no image is shown.
- Paper: https://doi.org/10.1038/s42003-026-09589-9 (Communications Biology) doi:10.1038/s42003-026-09589-9
- Page: https://communities.springernature.com/posts/connecting-brain-organoids-to-build-dynamic-neural-networks

#### Handwritten Digit classification with neural cultures is influenced by neural architecture, network dynamics, and decoding methods — Alon Loeffler, Forough Habibollahi, Kwaku Dad Abu-Bonsrah, Azin Azadi … Brett J. Kagan (2026)
- Type: Paper · Status: Preprint · Access: In vitro · Systems: Cultured neurons, Organoid, Human
- Idea: Without artifact controls, a dish can look like it computes when it does not.
- What: Reservoir computing on the CL1 platform with human iPSC-derived networks of different lineages and architectures (monolayers, 3D organoids, microfluidic modular networks) on a spatiotemporal MNIST task. The authors first show that decoding needs strict artifact control and trial-based cross-validation to avoid false positives; with that pipeline, modular cortical cultures significantly outperformed monolayers and organoids, and frequency-domain decoding beat time-bin decoding.
- How: Comparison of cell lineage, architecture and decoding pipelines with artifact and leakage controls.
- Note: A methods critique from inside Cortical Labs: a useful check on every reservoir claim in this field.
- Paper: https://doi.org/10.64898/2026.08.10.743829 (bioRxiv) doi:10.64898/2026.08.10.743829
- Page: https://www.biorxiv.org/content/10.64898/2026.08.10.743829v1

#### A foundation model for brain organoid network dynamics uncovers intrinsic computation and convergent disease phenotypes — Hunter E. Schweiger, Ash Robbins, Sebastian Hernandez, Avelina Moreno-Ochando … Mohammed A. Mostajo-Radji (2026)
- Type: Model · Status: Preprint · Access: In vitro · Systems: Organoid, Cultured neurons, Mouse, Human
- Idea: AI learns to model living neural tissue, and finds that tasks reuse the tissue's own spontaneous patterns.
- What: PULSE is a foundation model trained on over 900 hours of high-density MEA recordings from in vitro and ex vivo neural tissue (mouse organoids, dissociated cultures and slices), with human organoids held out. It revealed accelerated network maturation in held-out human 16p11.2-deletion organoids and a coordination change shared with SHANK3 deficiency, and showed that closed-loop control of a virtual inverted pendulum engaged existing spontaneous activity patterns rather than creating new ones.
- How: Self-supervised Mamba-2 model forecasting multichannel spiking; frozen latents used for development, disease and task analyses.
- Note: bioRxiv preprint (CC BY-NC-ND 4.0), not yet peer-reviewed. DNT notes a 2-minute per-culture calibration is needed on unseen cultures, and no independent-lab or in vivo test.
- Paper: https://pmc.ncbi.nlm.nih.gov/articles/PMC13742634/ (bioRxiv) doi:10.64898/2026.10.11.758231
- Page: https://pmc.ncbi.nlm.nih.gov/articles/PMC13742634/

#### Language Model Exploration and Survival Behavior Under Offline Replay of Organoid Neural Signals — Haoman Chen, Qingzu He, Fanxuan Chen, Xinyu Chen … Jianwei Shuai (2026)
- Type: Paper · Status: Preprint · Access: In vitro · Systems: Organoid, Language model
- Idea: The only LLM–organoid coupling we found, and its honest answer is: mostly inconclusive.
- What: Organoid MEA recordings were replayed into a language-model agent playing a survival game. In a first trial, groups fed spontaneous or unstimulated recordings revealed about 2 more cells per game after six decisions than an all-zero input, but median paired differences were zero; in a second trial all six adjusted intervals crossed zero, and a separate chip also showed no clear effect.
- How: Offline replay of recorded organoid signals as extra input to an LLM agent; seed/map resampling statistics.
- Note: Offline replay, not a live loop; effects are small and fragile.
- Paper: https://doi.org/10.64898/2026.11.26.769443 (bioRxiv) doi:10.64898/2026.11.26.769443
- Page: https://www.biorxiv.org/content/10.64898/2026.11.26.769443v1

#### A benchmarking framework for organoid computing — Yantao Xing, Yi Gao, Zichen Hong, Chunhui Tian … Feng Guo (2026)
- Type: Paper · Status: Peer-reviewed · Access: In vitro · Systems: Organoid
- Idea: Qualify the tissue and the interface before you score the task.
- What: Proposes a benchmarking framework for organoid computing: criteria for 'benchmark-ready' organoid substrates (viability, identity, structure, maturation, baseline networks), qualification metrics for the organoid-machine interface and intrinsic network function, and a hierarchical scheme for stimulation-evoked computation with standardised scoring and statistical reporting.
- How: Framework paper with multimodal phenotyping criteria and scoring rules.
- Note: Journal volume dated 2027; published online 6 November 2026.
- Paper: https://doi.org/10.1016/j.bioactmat.2026.10.027 (Bioactive Materials 70:121–133) doi:10.1016/j.bioactmat.2026.10.027
- Page: https://doi.org/10.1016/j.bioactmat.2026.10.027

### Grafts & assembloids

Organoids wired into animal brains, and organoids wired to each other.

#### Developmental xenocortication using human-derived organoids in mice — Konstantin Kaganovsky, Kevin W. Kelley, Tilo Gschwind, Paul M. Harary … et al. (2026)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Organoid, Human, Mouse
- Idea: A mouse whose cortex is mostly human organoid tissue.
- What: Glutamatergic neurons were genetically depleted from mouse neocortex and hippocampus and the cavity was engrafted neonatally with human cortical organoids, producing 'xenocortical' mice whose human grafts occupied most of the cortical volume. Human neurons, including layer 5 projection neurons, integrated with the mouse nervous system and showed organised activity resembling developing circuits; locomotion was broadly preserved, with selective differences in limb coordination and spontaneous behaviour.
- How: Genetic ablation of host cortex, neonatal organoid engraftment, graft-wide calcium imaging, electrophysiology and behavioural analysis.
- Paper: https://doi.org/10.1038/s41586-026-11032-2 (Nature 658:430–441) doi:10.1038/s41586-026-11032-2
- Page: https://doi.org/10.1038/s41586-026-11032-2

#### Neural interface instructs layer 4-appropriate circuit reconstruction with engrafted human brain organoids and improves visually guided behavior — Zhe-Han Chang, Jian-Xin Shi, Chong Chen, Xiong-Gang Yang … Xiao-Hong Li (2026)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Organoid, Human, Mouse
- Idea: Stimulate a graft in time with the brain's own rhythm, and it wires in the right way.
- What: A neural interface delivered stimulation paced by the host's endogenous narrowband gamma rhythm to human brain organoid grafts in the injured adult mouse visual cortex. This guided layer-4-like properties, bidirectional connectivity with the host visual circuit and direction selectivity in graft neurons; graft spiking phase-locked to host gamma, and the mice's visual acuity and contrast sensitivity were significantly restored.
- How: Implanted neural interface; gamma-rhythmic stimulation of graft clusters; electrophysiology and visual behaviour tests.
- Note: A rare case where an interface writes into a graft to shape its integration. No image extractable.
- Paper: https://doi.org/10.1016/j.stem.2026.10.011 (Cell Stem Cell) doi:10.1016/j.stem.2026.10.011
- Page: https://doi.org/10.1016/j.stem.2026.10.011

#### Human assembloid model of the ascending neural sensory pathway — Ji-il Kim, Kent Imaizumi, Ovidiu Jurjuț, Kevin W. Kelley … Sergiu P. Pașca (2025)
- Type: Paper · Status: Peer-reviewed · Access: In vitro · Systems: Organoid, Human
- Idea: Build a pain pathway from four organoids, from skin sensor to cortex.
- What: A four-part human ascending somatosensory assembloid joins somatosensory, spinal, thalamic and cortical organoids to model the spinothalamic pathway. Sensory neurons connected to spinal neurons and on to thalamic neurons, noxious chemical stimulation evoked a coordinated response, and activity was synchronised across the assembloid; loss of NaV1.7 disrupted synchrony while a pain-disorder variant caused hypersynchrony.
- How: Assembloid fusion, rabies tracing, calcium imaging and extracellular recording.
- Paper: https://doi.org/10.1038/s41586-025-08808-3 (Nature 642:143–153) doi:10.1038/s41586-025-08808-3
- Page: https://doi.org/10.1038/s41586-025-08808-3

#### Complex activity and short-term plasticity of human cerebral organoids reciprocally connected with axons — Tatsuya Osaki, Tomoya Duenki, Siu Yu A. Chow, Yasuhiro Ikegami … Yoshiho Ikeuchi (2024)
- Type: Paper · Status: Peer-reviewed · Access: In vitro · Systems: Organoid, Human
- Idea: Wire two organoids with an axon cable and their activity gets richer.
- What: Two cerebral organoids linked by a bundle of reciprocally extended axons ('connectoids') produced more complex and intense oscillatory activity than single or directly fused organoids. Optogenetic stimulation of the axon bundle entrained the organoids and induced robust short-term plasticity of the circuit.
- How: Microfluidic axon-bundle connection between organoids; MEA recording; optogenetic stimulation.
- Note: Video: the Ikeuchi lab's own how-to for connecting organoids.
- Paper: https://doi.org/10.1038/s41467-024-46787-7 (Nature Communications 15:2945) doi:10.1038/s41467-024-46787-7
- Video: https://www.youtube.com/watch?v=x3oUKTOQQxA
- Page: https://doi.org/10.1038/s41467-024-46787-7

#### Optogenetic stimulation of a cortical biohybrid implant guides goal directed behavior — Jennifer Brown, Kara M. Zappitelli, Paul M. Dawson, Eugene Yoon … et al. (Science Corporation) (2024)
- Type: Paper · Status: Preprint · Access: Invasive · Systems: Cultured neurons, Mouse
- Idea: Instead of pushing electrodes into the brain, let lab-grown neurons grow the connections.
- What: Science Corporation engrafted optogenetically enabled neurons housed in a 2D scaffold of microwells onto the mouse cortical surface. The neurons survived, showed spontaneous activity and integrated with the host brain over several weeks, and implanted mice learned to report optogenetic stimulation of their graft, showing that a biohybrid implant can send information into the brain.
- How: Biohybrid microwell scaffold with engrafted optogenetic neurons; behavioural stimulation-detection task in mice.
- Note: Living neural interfaces in Amber's list. Company preprint; one direction only (stimulation in). Video: talk by Science CSO Alan Mardinly.
- Paper: https://doi.org/10.1101/2024.11.22.624907 (bioRxiv) doi:10.1101/2024.11.22.624907
- Video: https://www.youtube.com/watch?v=ko4kJT3TLN8
- Page: https://science.xyz/news/biohybrid-neural-interfaces/

#### Structural and functional integration of human forebrain organoids with the injured adult rat visual system — Dennis Jgamadze, James T. Lim, Zhijian Zhang, Paul M. Harary … H. Isaac Chen (2023)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Organoid, Human, Rat
- Idea: Transplanted human organoid neurons become orientation-tuned inside a rat's visual cortex.
- What: Human brain organoids transplanted into large injury cavities in the adult rat visual cortex integrated with the host visual system. Trans-synaptic tracing found a polysynaptic pathway from the host retina to organoid neurons and reciprocal connections with other visual areas, and visual stimulation of the rats evoked responses in organoid neurons, including orientation selectivity.
- How: Transplantation into injured V1; viral trans-synaptic tracing; in vivo recordings during visual stimulation.
- Note: Video: interview with senior author H. Isaac Chen. No open-licence figure (Elsevier).
- Paper: https://doi.org/10.1016/j.stem.2023.01.004 (Cell Stem Cell 30:137–152) doi:10.1016/j.stem.2023.01.004
- Video: https://www.youtube.com/watch?v=G58yYpaku1k
- Page: https://doi.org/10.1016/j.stem.2023.01.004

#### Maturation and circuit integration of transplanted human cortical organoids — Omer Revah, Felicity Gore, Kevin W. Kelley, Jimena Andersen … Sergiu P. Pașca (2022)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Organoid, Human, Rat
- Idea: Human neurons in a rat brain hear the whiskers and can steer behaviour.
- What: Human cortical organoids transplanted into the somatosensory cortex of newborn rats matured further than in vitro and integrated into sensory and motivation-related circuits. They received thalamocortical and corticocortical input, whisker deflection evoked responses in the human cells, and optogenetic activation of the graft could drive reward-seeking behaviour; the grafts also revealed defects in Timothy syndrome neurons.
- How: Neonatal transplantation, MRI, single-nucleus RNA-seq, tracing, in vivo recording and optogenetic reward conditioning.
- Note: Shows signals flowing both ways between graft and host; it does not test transfer of a learned representation. Video: Stanford Medicine 90-second explainer.
- Paper: https://doi.org/10.1038/s41586-022-05277-w (Nature 610:319–326) doi:10.1038/s41586-022-05277-w
- Video: https://www.youtube.com/watch?v=UjT7etEe3As
- Page: https://doi.org/10.1038/s41586-022-05277-w

#### Human brain organoids assemble functionally integrated bilateral optic vesicles — Elke Gabriel, Walid Albanna, Giovanni Pasquini, Anand Ramani … Jay Gopalakrishnan (2021)
- Type: Paper · Status: Peer-reviewed · Access: In vitro · Systems: Organoid, Human
- Idea: A brain organoid grows its own primitive eyes that respond to light.
- What: iPSC-derived brain organoids began assembling optic vesicles around day 30, visible within 60 days, with primitive corneal, lens-like, retinal pigment and retinal progenitor cells, axon-like projections and electrically active networks. Different light intensities triggered photosensitive activity, and sensitivity could be reset after photobleaching.
- How: Organoid differentiation protocol, immunostaining and light-evoked electrophysiology.
- Note: A built-in sensory input for organoid computing. Image: Heinrich Heine University Düsseldorf press release.
- Paper: https://doi.org/10.1016/j.stem.2021.07.010 (Cell Stem Cell 28) doi:10.1016/j.stem.2021.07.010
- Page: https://medizin.hhu.de/en/news-detail-information/human-brain-organoids-assemble-functionally-integrated-bilateral-optic-vesicles-1

#### Encoding Temporal Regularities and Information Copying in Hippocampal Circuits — Terri P. Roberts, Felix B. Kern, Chrisantha Fernando, Eörs Szathmáry … Kevin Staras (2019)
- Type: Paper · Status: Peer-reviewed · Access: In vitro · Systems: Cultured neurons, Rat
- Idea: A learned timing pattern copied from one dish of neurons to another.
- What: Sparse reconstituted rat hippocampal circuits on multi-electrode arrays learned and stored sub-second time intervals for over an hour, with increases in mutual information and transfer entropy. Temporal relationships from trained circuits could serve as templates to copy intervals into untrained networks.
- How: MEA interval training; information-theoretic analysis; template-based stimulation of naive cultures.
- Note: Early evidence for circuit-to-circuit transfer between living preparations.
- Paper: https://doi.org/10.1038/s41598-019-55395-1 (Scientific Reports 9) doi:10.1038/s41598-019-55395-1
- Page: https://doi.org/10.1038/s41598-019-55395-1

#### An in vivo model of functional and vascularized human brain organoids — Abed AlFatah Mansour, J. Tiago Gonçalves, Cooper W. Bloyd, Hao Li … Fred H. Gage (2018)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Organoid, Human, Mouse
- Idea: Give an organoid a blood supply by putting it inside a living brain.
- What: Human brain organoids transplanted into the adult mouse brain matured, gained microglia and blood vessels, and grew axons to multiple host regions. Two-photon imaging showed functional neuronal networks and blood flow in the grafts, and extracellular recording with optogenetics suggested graft-to-host synaptic connectivity.
- How: Intracerebral transplantation; in vivo two-photon imaging; extracellular recording with optogenetics.
- Paper: https://doi.org/10.1038/nbt.4127 (Nature Biotechnology 36:432–441) doi:10.1038/nbt.4127
- Video: https://www.youtube.com/watch?v=GuhUb9-Syzo
- Page: https://www.salk.edu/news-release/grafted-brain-organoids-provide-insight-into-neurological-disorders/

### Wetware platforms

Companies and remote labs offering living neurons as compute.

#### Cortical Labs unveils HIVE — Cortical Labs (2026)
- Type: Project / programme · Access: In vitro · Systems: Cultured neurons, Human
- Idea: Ensembles of living-neuron computers that vote and divide the work.
- What: HIVE (Highly Integrated Virtual Ensembles) connects multiple CL1 units, each with about 200,000 living human neurons, so they can vote, specialise or form virtual layers. The company reports symbol-classification accuracy rising from 79.8% (±4) to 99.1% (±1) with seven units, and on grid navigation about 70% (voting) and 80% (mixture of experts) of maximum versus about 40% for the best single CL1 and 32% for a DQN; the demonstration connected 15 CL1 systems.
- How: Company release; software aggregation across CL1 units.
- Note: Vendor-reported, no independent benchmark; the release calls the baseline both a DQN and an LLM. Unveiled at the International Conference on Organoid Intelligence.
- Page: https://www.corticallabs.com/press/cortical-labs-unveils-hive/

#### CL1 — Cortical Labs (2025)
- Type: Device / product · Access: In vitro · Systems: Cultured neurons, Human
- Idea: The first biological computer you can buy, or rent by the hour in the cloud.
- What: Cortical Labs' CL1 grows living human neurons from induced stem cells on a silicon chip with a bidirectional stimulation and recording interface, keeps them alive for up to 6 months, and lets users deploy code to the neurons through its biOS software and the Cortical Cloud. It launched commercially at Mobile World Congress in March 2025; the company reports a 120-unit biological data centre in Melbourne and about 0.6 kW for a rack of 20 units.
- How: Commercial neuron-on-silicon device with cloud API.
- Note: Company-reported figures, not peer-reviewed. Video: CEO Hon Weng Chong's talk at Dassault Systèmes.
- Video: https://www.youtube.com/watch?v=69byI7_zTC0
- Page: https://corticallabs.com/cl1.html

#### Intel Builds World's Largest Neuromorphic System to Enable More Sustainable AI — Intel Labs; Sandia National Laboratories (2024)
- Type: Device / product · Access: In silico · Systems: Brain model
- Idea: The silicon route to brain-like computing: a billion spiking neurons in a box.
- What: Hala Point packs 1,152 Loihi 2 neuromorphic research processors into a system about the size of a microwave oven, with 1.15 billion artificial neurons, delivered to Sandia National Laboratories on 1 February 2024. Sandia reports it is 10 times faster and 15 times denser than the earlier 50-million-neuron Pohoiki Springs system.
- How: Research prototype system built from Loihi 2 chips.
- Note: Neuromorphic computing in Amber's list: silicon, not living tissue, included as the contrast case. Video: Intel Newsroom.
- Video: https://www.youtube.com/watch?v=CPuaud9xi3U
- Page: https://www.sandia.gov/labnews/2024/04/18/1-15-billion-artificial-neurons-arrive-at-sandia/

#### Open and remotely accessible Neuroplatform for research in wetware computing — Fred D. Jordan, Martin Kutter, Jean-Marc Comby, Flora Brozzi, Ewelina Kurtys (2024)
- Type: Device / product · Status: Peer-reviewed · Access: In vitro · Systems: Organoid, Human
- Idea: Wetware as a cloud service: log in and stimulate living organoids from your laptop.
- What: FinalSpark's Neuroplatform lets researchers run remote electrophysiology on neural organoids that live for more than 100 days, with 24/7 recording, electrical stimulation, automated microfluidic medium exchange and a Python API that also controls pumps, cameras and UV light for molecule uncaging. Over three years it used more than 1,000 brain organoids and collected more than 18 terabytes of data.
- How: Platform paper: MEA hardware, microfluidics, scheduling and remote API.
- Note: Wetware computing in Amber's list. Company paper; free for research use in 2024 per the paper.
- Paper: https://doi.org/10.3389/frai.2024.1376042 (Frontiers in Artificial Intelligence 7:1376042) doi:10.3389/frai.2024.1376042
- Video: https://www.youtube.com/watch?v=7nRM247t4jM
- Page: https://finalspark.com/neuroplatform/

#### Neural inference at the frontier of energy, space, and time — Dharmendra S. Modha, Filipp Akopyan, Alexander Andreopoulos, Rathinakumar Appuswamy … et al. (2023)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Brain model, Vision model
- Idea: Borrow the brain's trick of putting memory where the computing happens.
- What: IBM's NorthPole is a brain-inspired inference chip that removes off-chip memory and intertwines compute with on-chip memory. On ResNet50, against a GPU on a comparable 12 nm process, it reports 25 times higher frames per second per watt, 5 times higher frames per second per transistor and 22 times lower latency, with similar results on Yolo-v4.
- How: Chip architecture and benchmark comparison on image classification and detection networks.
- Note: Neuromorphic contrast case (silicon). Image from IBM Research's own blog.
- Paper: https://doi.org/10.1126/science.adh1174 (Science 382) doi:10.1126/science.adh1174
- Page: https://research.ibm.com/blog/northpole-ibm-ai-chip

### Ethics & critique

Consent, moral status and over-claiming.

#### Views on the distribution of consciousness influence ethical judgements toward brain organoids as biological computers: an exploratory study — Jonathan Lomax Boyd, Eric Allen Jensen, Aaron Michael Jensen, Nethanel Lipshitz (2026)
- Type: Paper · Status: Peer-reviewed · Systems: Organoid, Human
- Idea: People who think consciousness is everywhere judge biocomputers differently, sometimes more favourably.
- What: An exploratory public survey on organoid biocomputers found three clusters of respondents defined by how widely they think consciousness is distributed, and these clusters strongly predicted views on biocomputers' cognitive capacities and moral status. Respondents strongly supported research on biocomputers, and for some, support rose as biocomputers were seen as more conscious.
- How: Online survey with latent cluster analysis.
- Note: Evidence about public moral attribution, not about experience in the cells.
- Paper: https://doi.org/10.1093/nc/niag023 (Neuroscience of Consciousness 2026:niag023) doi:10.1093/nc/niag023
- Page: https://doi.org/10.1093/nc/niag023

#### Future challenges for UK regulation of brain organoid research — Emily Jackson (2025)
- Type: Paper · Status: Peer-reviewed · Systems: Organoid, Human
- Idea: Today the law protects the donor; tomorrow it may have to protect the organoid.
- What: A legal analysis asking whether brain organoids raise new questions for UK law. If complex organoids became capable of consciousness or sentience, regulation that now protects tissue donors might need to protect the tissue itself; and implanting organoids into animals that gained significantly enhanced cognition might need further safeguards.
- How: Legal analysis of UK tissue and animal research regulation.
- Note: No figures in the article; card shows the title only.
- Paper: https://doi.org/10.1093/medlaw/fwae047 (Medical Law Review 33:fwae047) doi:10.1093/medlaw/fwae047
- Page: https://doi.org/10.1093/medlaw/fwae047

#### A response to claims of emergent intelligence and sentience in a dish — Fuat Balci, Suliann Ben Hamed, Thomas Boraud, Sébastien Bouret … et al. (30 authors) (2023)
- Type: Paper · Status: Peer-reviewed · Access: In vitro · Systems: Cultured neurons
- Idea: Learning a game is not sentience: words matter in this field.
- What: A letter from 30 neuroscientists responding to DishBrain (Kagan et al. 2022), arguing that describing cultured neurons playing Pong as showing 'intelligence' and 'sentience' overstates what the experiment shows.
- How: Peer commentary (NeuroView letter).
- Note: Critiques the interpretation, not every tissue-interface result. No open-licence image.
- Paper: https://doi.org/10.1016/j.neuron.2023.02.009 (Neuron 111:604–605) doi:10.1016/j.neuron.2023.02.009
- Page: https://doi.org/10.1016/j.neuron.2023.02.009

#### The Emerging Field of Human Neural Organoids, Transplants, and Chimeras: Science, Ethics, and Governance — National Academies of Sciences, Engineering, and Medicine (2021)
- Type: Law / policy · Systems: Organoid, Human
- Idea: The reference policy report on what we owe donors, animals and organoids.
- What: A US National Academies consensus report on human neural organoids, transplants into animals and chimeras, covering the state of the science and the ethical, legal and governance questions they raise, including consent and oversight.
- How: Consensus study report by a National Academies committee.
- Paper: https://doi.org/10.17226/26078 (National Academies Press) doi:10.17226/26078
- Page: https://nap.nationalacademies.org/catalog/26078

## Neuroethics

What reading, writing and copying minds does to people, law and the minds themselves: neurorights and mental privacy, the first neural-data laws and court rulings, how neural data is actually handled, the ethics of decoding and BCIs, of organoids and emulations, and the mirror question for AI: the welfare of models whose internals we probe, edit and preserve.

### Neurorights & mental privacy

Proposals and principles for cognitive liberty, mental privacy and mental integrity.

#### Beyond neural data: Cognitive biometrics and mental privacy — Patrick Magee, Marcello Ienca, Nita Farahany (2024)
- Type: Review / perspective · Status: Peer-reviewed · Access: Non-invasive · Systems: Human
- Idea: Mental privacy is threatened by inference from any signal, not only from brain recordings.
- What: Argues that protecting only 'neural data' is too narrow, because wearables, extended-reality headsets and fitness devices can infer cognitive, affective and conative states from other signals, which the authors call 'cognitive biometrics'. It calls for legal and industry frameworks that cover both, as in the draft UNESCO Recommendation.
- How: Legal and policy analysis of consumer devices and existing neural-data laws.
- Note: Photo shows co-author Nita Farahany; the paper has no figure suitable for a card.
- Paper: https://doi.org/10.1016/j.neuron.2024.09.004 (Neuron 112, 3017–3028) doi:10.1016/j.neuron.2024.09.004

#### The Battle for Your Brain: Defending the Right to Think Freely in the Age of Neurotechnology — Nita A. Farahany (2023)
- Type: Book / fiction · Access: Non-invasive · Systems: Human
- Idea: Cognitive liberty: the right to self-determination over your brain.
- What: A book by the Duke law professor arguing for a right to 'cognitive liberty', self-determination over one's own brain and mental experience, as consumer and workplace neurotech (EEG earbuds, headbands) begins to make brain data commercially available. Farahany presented the argument at Davos in 2023 and in a TED talk.
- How: Legal and policy argument drawing on cases of consumer and workplace neurotechnology.
- Page: https://us.macmillan.com/books/9781250272959/thebattleforyourbrain/
- Demo: https://www.ted.com/talks/nita_farahany_your_right_to_mental_privacy_in_the_age_of_brain_sensing_tech

#### Minding Rights: Mapping Ethical and Legal Foundations of 'Neurorights' — Sjors Ligthart, Marcello Ienca, Gerben Meynen, Fruzsina Molnar-Gabor, Roberto Andorno, Christoph Bublitz, … et al. (2023)
- Type: Review / perspective · Status: Peer-reviewed · Access: In silico · Systems: Human
- Idea: Agree on the minimum meaning of mental privacy, integrity and liberty.
- What: A multidisciplinary group of 20 authors works out common, minimal conceptual, ethical and legal foundations for three neurorights (mental privacy, mental integrity and cognitive liberty), because in many debates the philosophical assumptions and legal readings are left implicit or conflict, while states consider constitutional neurorights and UNESCO and the Council of Europe develop guidance.
- How: Multidisciplinary conceptual and legal analysis.
- Note: Open access (CC BY-NC-ND 4.0) but without figures, so the card is typographic.
- Paper: https://doi.org/10.1017/S0963180123000245 (Cambridge Quarterly of Healthcare Ethics 32(4):461–481) doi:10.1017/S0963180123000245

#### The Neurorights Foundation — Rafael Yuste, Jared Genser, Jamie Daves (founders) (2022)
- Type: Project / programme · Systems: Human
- Idea: An advocacy organisation that turned a Nature commentary into laws.
- What: A US 501(c)(3) nonprofit launched in 2022 by neuroscientist Rafael Yuste with human-rights lawyer Jared Genser and entrepreneur Jamie Daves, growing out of the 2017 Morningside Group and the Neurorights Initiative at Columbia University. It does research, advocacy and standard-setting so that neurotechnologies serve social good and are kept from misuse.
- How: Research reports, governance advocacy and engagement with legislators and companies.
- Page: https://neurorightsfoundation.org/mission

#### Novel Neurorights: From Nonsense to Substance — Jan Christoph Bublitz (2022)
- Type: Paper · Status: Peer-reviewed · Systems: Human
- Idea: The strongest counter-argument: protect minds by developing existing rights, not inventing new ones.
- What: A legal critique of the Neurorights Initiative's proposal: it argues the proposed rights should not be adopted and lobbying for them should stop, because the proposal promotes rights inflation, is tainted by neuroexceptionalism and neuroessentialism, and none of the rights passes quality criteria debated in the field. Existing rights should be developed instead.
- How: Doctrinal legal analysis.
- Note: Read alongside Yuste 2017 and Ienca & Andorno 2017. No figure; card is typographic.
- Paper: https://doi.org/10.1007/s12152-022-09481-3 (Neuroethics 15, 7) doi:10.1007/s12152-022-09481-3

#### It's Time for Neuro-Rights — Rafael Yuste, Jared Genser, Stephanie Herrmann (2021)
- Type: Review / perspective · Access: In silico · Systems: Human
- Idea: Five rights for the brain, stated plainly.
- What: Sets out the five neurorights proposed by the Neurorights Foundation: personal identity, free will (agency), mental privacy, fair access to mental augmentation, and protection from algorithmic bias. The authors note that over $19 billion had been invested in more than 200 neurotechnology companies, point to Chile as the only country then with a proposed neuroprotection law and constitutional amendment, and propose an international expert commission on neurorights at the UN.
- How: Policy essay in a foreign-affairs journal.
- Note: Policy essay, not peer-reviewed. The five rights are quoted from the article; the 'right to identity' there includes control over physical and mental integrity. Photo: first author Rafael Yuste (the page's own images belong to other articles).
- Paper: https://www.cirsd.org/en/horizons/horizons-winter-2021-issue-no-18/its-time-for-neuro--rights (Horizons (CIRSD), No. 18, Winter 2021)
- Page: https://www.cirsd.org/en/horizons/horizons-winter-2021-issue-no-18/its-time-for-neuro--rights

#### On Neurorights — Marcello Ienca (2021)
- Type: Review / perspective · Status: Peer-reviewed · Access: In silico · Systems: Human
- Idea: Before writing neurorights into law, define them.
- What: A normative, historical and conceptual analysis of 'neurorights', defined as the ethical, legal, social or natural principles of freedom or entitlement related to a person's cerebral and mental domain. It argues that the topic's prominence in the media, against its sparse academic treatment and competing terminologies, risks conceptual confusion, and sets out the questions to solve before neurorights can work as instruments of global governance and enter international human rights law.
- How: Conceptual and historical analysis of the neurorights literature and policy debate.
- Paper: https://doi.org/10.3389/fnhum.2021.701258 (Frontiers in Human Neuroscience 15:701258) doi:10.3389/fnhum.2021.701258

#### Towards new human rights in the age of neuroscience and neurotechnology — Marcello Ienca, Roberto Andorno (2017)
- Type: Paper · Status: Peer-reviewed · Systems: Human
- Idea: Four new rights for the mind: liberty, privacy, integrity, continuity.
- What: Argues that existing human rights may not be enough as neurotechnology makes it possible to access, collect, share and manipulate information from the brain, and proposes four new rights: cognitive liberty, mental privacy, mental integrity and psychological continuity.
- How: Legal and ethical analysis within the international human rights framework.
- Note: Open access (CC BY), but the paper has no figure to show; card is typographic.
- Paper: https://doi.org/10.1186/s40504-017-0050-1 (Life Sciences, Society and Policy 13, 5) doi:10.1186/s40504-017-0050-1
- Video: https://www.youtube.com/watch?v=Unh6ugfyLOg

#### Four ethical priorities for neurotechnologies and AI — Rafael Yuste, Sara Goering, Blaise Agüera y Arcas, Guoqiang Bi, … et al. (25 authors) (2017)
- Type: Review / perspective · Status: Peer-reviewed · Systems: Human
- Idea: Before brains are read at scale, write down what must be protected.
- What: A Nature Comment by 25 neuroscientists, ethicists, engineers and clinicians (the Morningside Group, convened by Rafael Yuste) naming four priorities for brain-computer interfaces and AI: privacy and consent, agency and identity, augmentation, and bias. It is the founding text of the 'neurorights' movement.
- How: Expert workshop and consensus commentary.
- Paper: https://doi.org/10.1038/551159a (Nature 551, 159–163) doi:10.1038/551159a

### Laws, courts & policy

Statutes, court rulings and international recommendations on neural data and neurotechnology.

#### Act No. 101: An act relating to neurological rights and the use of artificial intelligence technology in health and human services — Vermont General Assembly (H.814) (2026)
- Type: Law / policy · Systems: Human
- Idea: The first US state statute to list neurorights by name.
- What: Adds a chapter on 'Neurological Rights' to Vermont's health statutes recognising six individual rights, including mental and neural data privacy, freedom of thought, non-discrimination in neurotechnology, and protection from unauthorised access to or manipulation of brain activity and from alterations of mental functions critical to personality. It asks the state's AI Advisory Council to report by 15 January 2027 on further protections and definitions.
- How: State statute (18 V.S.A. chapter 42C) plus a reporting mandate.
- Page: https://legislature.vermont.gov/Documents/2026/Docs/ACTS/ACT101/ACT101%20As%20Enacted.pdf

#### HB 380: An Act to Amend Title 6 of the Delaware Code Relating to Personal Data Privacy — Delaware General Assembly (primary sponsor: Rep. Griffith) (2026)
- Type: Law / policy · Systems: Human
- Idea: Neural data keeps spreading through US state privacy laws.
- What: Signed on 2 September 2026, the bill amends the Delaware Personal Data Privacy Act (thresholds, exemptions, third-party contracting) and adds to its sensitive data 'neural data that is generated by measuring the activity of an individual's central nervous system'.
- How: Amendment to the Delaware Personal Data Privacy Act.
- Page: https://legis.delaware.gov/BillDetail/143105

#### SB 163: An Act Revising the Genetic Information Privacy Act; Including Neurotechnology Data — Montana Legislature (69th Legislature) (2025)
- Type: Law / policy · Systems: Human
- Idea: Brain data protected like genetic data.
- What: Montana extends its Genetic Information Privacy Act to 'neurotechnology data', information captured by devices that record, interpret or alter nervous-system activity, and excludes 'nonneural information' about downstream effects such as pupil dilation or motor activity. Entities must give privacy notices and obtain consent for collection, use and disclosure.
- How: Amendment to the Genetic Information Privacy Act (Chapter 345, 2025).
- Page: https://archive.legmt.gov/content/Sessions/69th/Contractor_index/CH0345.pdf

#### Public Act No. 25-113: An Act Concerning Broadband Internet, Gaming, Social Media, Online Services and Consumer Contracts — Connecticut General Assembly (Substitute Senate Bill No. 1295) (2025)
- Type: Law / policy · Systems: Human
- Idea: A one-line definition of neural data inside an 80-page omnibus bill.
- What: An omnibus act approved on 24 June 2025 that, among many provisions, defines 'neural data' as any information generated by measuring the activity of an individual's central nervous system and adds it to the sensitive data covered by Connecticut's data privacy law.
- How: Amendment to the Connecticut Data Privacy Act.
- Note: Limited to central nervous system measurement, narrower than Colorado's and Montana's definitions.
- Page: https://prdext2.cga.ct.gov/2025/act/Pa/pdf/2025PA-00113-R00SB-01295-PA.PDF

#### MIND Act of 2025 (Management of Individuals' Neural Data Act of 2025), S. 2925 — US Senate (Sen. Schumer, with Sen. Cantwell and Sen. Markey) (2025)
- Type: Law / policy · Systems: Human
- Idea: The first US federal step: a study bill, not yet a rule.
- What: A federal bill introduced on 29 September 2025 that would direct the Federal Trade Commission to study how neural data should be governed, including what new federal authorities may be needed, and report to Congress within one year, with annual updates; it authorises $10 million. Neural data is defined as information from measuring central or peripheral nervous system activity through neurotechnology.
- How: Federal study bill (introduced; no enactment found).
- Note: Introduced only; status as of December 2026 not confirmed.
- Page: https://www.govinfo.gov/app/details/BILLS-119s2925is

#### Recommendation on the Ethics of Neurotechnology — UNESCO General Conference (43rd session) (2025)
- Type: Law / policy · Systems: Human
- Idea: A global instrument that protects mental states from inference, whatever the data source.
- What: The first global standard on neurotechnology ethics, adopted by UNESCO's General Conference in Samarkand on 11 November 2025. It covers neural data and also indirect and non-neural data that allow inferences about mental states, asks Member States to treat these as sensitive personal data, requires prior, free and informed consent, and limits non-therapeutic uses on children.
- How: Intergovernmental recommendation (non-binding standard-setting instrument).
- Note: Non-binding; whether deleting data must also reach trained model weights is not addressed. Photo: UNESCO headquarters garden, Paris.
- Page: https://www.unesco.org/en/legal-affairs/recommendation-ethics-neurotechnology

#### Chilean Supreme Court ruling on the protection of brain activity: neurorights, personal data protection, and neurodata — María Isabel Cornejo-Plaza, Roberto Cippitani, Vincenzo Pasquino (2024)
- Type: Review / perspective · Status: Peer-reviewed · Access: In silico · Systems: Human
- Idea: The first supreme-court case on consumer brain data.
- What: Analyses the Chilean Supreme Court's ruling of 9 August 2023 in the constitutional protection action brought on behalf of Guido Girardi Lavín against Emotiv Inc. over its 'Insight' EEG headset. The authors discuss whether neurodata count as personal data or a special category, and argue that both Chile's dated data law and recent EU law fall short of protecting them.
- How: Legal case analysis comparing Chilean and EU data-protection law.
- Note: Secondary sources (not read in full here) report that the court ordered Emotiv to delete Girardi's data. Sources disagree on the case number, so none is given. Photo: Palace of the Courts of Justice, Santiago, seat of the Supreme Court. Pairs with chile-2021-ley-21383-neurorights.
- Paper: https://doi.org/10.3389/fpsyg.2024.1330439 (Frontiers in Psychology 15:1330439) doi:10.3389/fpsyg.2024.1330439

#### HB24-1058: Protect Privacy of Biological Data — Colorado General Assembly (sponsors: Rep. Cathy Kipp, Rep. Matt Soper, Sen. Mark Baisley, Sen. Kevin Priola) (2024)
- Type: Law / policy · Systems: Human
- Idea: Neural data becomes sensitive data under US state privacy law.
- What: The first US state law to protect neural data. Signed on 17 April 2024 and effective 7 August 2024, it adds biological data, including neural data from measuring central or peripheral nervous system activity, to the 'sensitive data' of the Colorado Privacy Act, when used or intended for identification.
- How: Amendment to the Colorado Privacy Act.
- Note: The identification-purpose qualifier leaves open whether non-identifying neural representations are covered.
- Page: https://leg.colorado.gov/bills/hb24-1058

#### TechDispatch #1/2024 - Neurodata — European Data Protection Supervisor (2024)
- Type: Law / policy · Systems: Human
- Idea: Under EU law neurodata will usually be special-category personal data, and some uses of it should simply not happen.
- What: The European Union's data protection supervisor explains what neurodata are, how they are collected and used, and what EU law requires. It warns that certain uses of neurodata pose unacceptable risks to fundamental rights and are likely unlawful under EU law, and states that neurodata often constitute special categories of personal data (biometric data or data concerning health), whose processing is prohibited in principle with limited exceptions. It also ties the topic to the AI Act, which bans manipulative AI and emotion recognition systems at school and in the workplace.
- Note: Published 3 June 2024; an explainer and a position, not binding law. For the UK regulator's view see ico-2023-tech-futures-neurotechnology.
- Page: https://www.edps.europa.eu/data-protection/our-work/publications/techdispatch/2024-06-03-techdispatch-12024-neurodata_en

#### Impact, opportunities and challenges of neurotechnology with regard to the promotion and protection of all human rights — UN Human Rights Council Advisory Committee (A/HRC/57/61) (2024)
- Type: Law / policy · Access: In silico · Systems: Human
- Idea: Mental privacy as part of freedom of thought, on the UN's agenda.
- What: Report of the UN Human Rights Council Advisory Committee (8 August 2024) for the Council's 57th session. It treats mental privacy as a core attribute of freedom of thought, calls for a non-binding guiding document of human rights principles on neurotechnology as a step towards a protective framework, and recommends a follow-up mandate to draft such guiding principles, discussion of a special procedure on emerging technologies, and due-diligence regulation by States.
- How: UN expert-body study with recommendations to the Council and Member States.
- Note: Image: first page of the official document. The Council welcomed the report in resolution 58/6 (2025), per UN records found in search; that resolution was not read for this entry.
- Paper: https://documents.un.org/doc/undoc/gen/g24/133/28/pdf/g2413328.pdf (UN document A/HRC/57/61)
- Page: https://digitallibrary.un.org/record/4060417

#### SB 1223: Consumer privacy: sensitive personal information: neural data — California Legislature (author: Sen. Josh Becker) (2024)
- Type: Law / policy · Systems: Human
- Idea: California protects measured neural data, but explicitly not mental states inferred from other signals.
- What: Adds 'neural data' to the sensitive personal information protected by the California Consumer Privacy Act, defining it as information generated by measuring nervous-system activity that is not inferred from non-neural information. Authored by Senator Josh Becker, passed the Senate 38–0 and signed in September 2024; consumers gain the right to limit businesses' use of it.
- How: Amendment to the CCPA definition of sensitive personal information.
- Note: The exclusion of inferences from non-neural data is exactly the gap Magee, Ienca & Farahany 2024 criticise.
- Page: https://sd13.senate.ca.gov/index.php/news/press-release/may-21-2024/senate-overwhelmingly-approves-nations-strongest-neurorights-bill

#### Common Human Rights Challenges Raised by Different Applications of Neurotechnologies in the Biomedical Field — Marcello Ienca, for the Council of Europe Committee on Bioethics (DH-BIO) (2021)
- Type: Law / policy · Access: In silico · Systems: Human
- Idea: Neurorights are new protection, not a restatement.
- What: A report commissioned by the Council of Europe's Committee on Bioethics (October 2021). It reviews current and likely biomedical neurotechnologies, reconstructs the history of neurorights, summarises international policy initiatives, and concludes that neurorights add a new level of protection for the person's cerebral and mental domain rather than repeating existing human rights.
- How: Commissioned expert report with historical, conceptual and policy analysis.
- Note: Image: the report's own cover page (© Council of Europe). The cover prints 'Biomedical Fields'; the inside title page says 'Biomedical Field'.
- Paper: https://rm.coe.int/report-final-en/1680a429f3 (Council of Europe report (DH-BIO), October 2021)
- Page: https://rm.coe.int/report-final-en/1680a429f3

#### Ley 21.383: Modifica la Carta Fundamental, para establecer el desarrollo científico y tecnológico al servicio de las personas — Republic of Chile (2021)
- Type: Law / policy · Systems: Human
- Idea: The first country to put brain activity into its constitution.
- What: Chile's constitutional amendment, promulgated on 14 October 2021 and published on 25 October 2021, adds to Article 19(1) that scientific and technological development shall serve people, and that the law shall regulate its use on people, especially protecting brain activity and the information derived from it. In 2023 the Supreme Court applied it in Girardi v. Emotiv, ordering deletion of a consumer EEG user's stored data.
- How: Constitutional reform (Article 19 No. 1).
- Note: Whether inferred mental data and model representations are covered remains a grey zone (Lee 2026, Stanford Law and Biosciences Blog).
- Page: https://www.bcn.cl/leychile/navegar?idNorma=1166983

#### Recommendation of the Council on Responsible Innovation in Neurotechnology — OECD Council (OECD/LEGAL/0457) (2019)
- Type: Law / policy · Access: In silico · Systems: Human
- Idea: Nine principles for building neurotechnology responsibly, brain data among them.
- What: The first international standard on neurotechnology, adopted by the OECD Council on 11 December 2019. Its nine principles cover responsible innovation, safety assessment, inclusivity, scientific collaboration, societal deliberation, oversight and advisory bodies, safeguarding personal brain data, stewardship and trust across public and private sectors, and anticipating misuse.
- How: Intergovernmental soft-law recommendation (not legally binding).
- Note: Non-binding. Photo: the OECD's Château de la Muette, Paris.
- Paper: https://legalinstruments.oecd.org/en/instruments/OECD-LEGAL-0457 (OECD Legal Instruments, OECD/LEGAL/0457)
- Page: https://legalinstruments.oecd.org/en/instruments/OECD-LEGAL-0457

### Neural data in practice

How consumer neurotechnology companies collect, keep and share brain data, and whether data-protection law covers it.

#### Records of human brain datasets in four public repositories rarely state what participants consented to — Jeyoon Choi, Maria Claudia Solarte Vasquez (2026)
- Type: Paper · Status: Preprint · Systems: Human
- Idea: The data travels; the promise made to the person does not.
- What: Shared brain recordings are now pooled to train machine-learning models, but does the record say what the participants agreed to? In all 2,173 datasets of living participants in OpenNeuro, DANDI, EBRAINS and the Donders Repository, only 22 records stated consent to sharing and 3 a scope for future use. None mentioned withdrawing shared data.
- How: Read the records and access terms of every human brain-recording dataset in four repositories.
- Note: A missing statement does not mean consent was missing, only that a later user cannot see it.
- Paper: https://www.biorxiv.org/content/10.64898/2026.12.21.775717v1 (bioRxiv preprint) doi:10.64898/2026.12.21.775717
- Page: https://www.biorxiv.org/content/10.64898/2026.12.21.775717v1

#### Safeguarding Brain Data: Assessing the Privacy Practices of Consumer Neurotechnology Companies — Jared Genser, Stephen Damianos, Rafael Yuste (Neurorights Foundation) (2024)
- Type: Law / policy · Access: In silico · Systems: Human
- Idea: Read the fine print of 30 brain-sensing products.
- What: Reviews the privacy policies and user agreements of 30 consumer neurotechnology companies with products sold online, against global data-protection standards. 22 of 30 have privacy policies covering their neurotechnology products; only 13 explicitly mention neural data; 29 of 30 can and may transfer data to third parties in practice; only 12 give consumers both access and deletion rights; and 27 do not outline adequate measures to protect neural data.
- How: Document review of company policy documents plus outreach to the companies.
- Note: Advocacy report, not peer-reviewed; it fed the Colorado and California neural-data bills listed under Laws, courts & policy.
- Paper: https://www.perseus-strategies.com/wp-content/uploads/2024/04/FINAL_Consumer_Neurotechnology_Report_Neurorights_Foundation_April-1.pdf (Neurorights Foundation report, April 2024)

#### ICO tech futures: neurotechnology — UK Information Commissioner's Office (2023)
- Type: Law / policy · Access: In silico · Systems: Human
- Idea: A data regulator's first look at brain data at work and at home.
- What: The UK data-protection regulator's introductory report on neurodata, information produced directly by the brain and nervous system, from monitoring concentration at work to smart prosthetics. It flags a significant risk of discrimination in non-medical sectors such as the workplace, the need for people to understand the technology well enough to consent, and the need for regulatory co-operation, and commits to stakeholder engagement, public engagement and, in the longer term, neurotechnology-specific guidance.
- How: Regulator horizon-scanning report with sector scenarios.
- Note: Dated 1 June 2023 in the report PDF. It leaves out neurodata inferred from other biometrics such as gaze or heart rate. Image: the report's own cover.
- Page: https://ico.org.uk/about-the-ico/research-reports-impact-and-evaluation/research-and-reports/technology-and-innovation/tech-horizons-and-ico-tech-futures/ico-tech-futures-neurotechnology/executive-summary/

#### Mental data protection and the GDPR — Marcello Ienca, Gianclaudio Malgieri (2022)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Human
- Idea: Protect inferences about the mind, whatever data they come from.
- What: Introduces 'mental data': any data that can be organised and processed to infer a person's cognitive, affective or conative states, from neural interfaces to affective computing and behavioural tech. The authors find the GDPR adequate if interpreters focus on how data are processed rather than only on the data category, and propose a dedicated Mental Data Protection Impact Assessment.
- How: Legal analysis of lawful bases and purposes for processing under the GDPR.
- Paper: https://doi.org/10.1093/jlb/lsac006 (Journal of Law and the Biosciences 9(1):lsac006) doi:10.1093/jlb/lsac006

#### Is the European Data Protection Regulation sufficient to deal with emerging data concerns relating to neurotechnology? — Stephen Rainey, Kevin McGillivray, Simi Akintoye, Tyr Fothergill, Christoph Bublitz, Bernd Stahl (2020)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Human
- Idea: There may be no trivial collection of brain data.
- What: Asks whether the EU's GDPR is enough for brain data as brain-computer interfaces move from labs and clinics into consumer products. Because brain recordings come largely from involuntary activity, can be reprocessed for new aims and are highly sensitive, the authors argue there may be no trivial collection of brain data, especially with algorithmic processing, and examine when BCI data count as personal data.
- How: Legal analysis of GDPR concepts applied to BCI data.
- Note: Open access (CC BY-NC-ND 4.0) without figures, so the card is typographic.
- Paper: https://doi.org/10.1093/jlb/lsaa051 (Journal of Law and the Biosciences 7(1):lsaa051) doi:10.1093/jlb/lsaa051

### Ethics of decoding, BCIs & translation

Consent, agency and responsibility when brains are decoded, implanted or translated.

#### Interspecies Communication and the Problems of Translation — Alexander Damianos (2026)
- Type: Paper · Status: Peer-reviewed · Systems: Other animals, Speech / audio model
- Idea: A translator does not just connect two parties; it shapes who they are.
- What: Takes the Cetacean Translation Initiative (Project CETI) as a case study and argues that AI-assisted interspecies translation constitutes the very parties it claims to mediate. It traces a view of language as an engineering problem from Shannon and Weaver to today's LLMs, and links it to the 'rights of nature' movement.
- How: Critical analysis in science and technology studies.
- Note: Open access (CC BY-NC per Crossref); no figure. Card is typographic.
- Paper: https://doi.org/10.1177/02632764261479587 (Theory, Culture & Society) doi:10.1177/02632764261479587

#### Our Statement on XPRIZE — Earth Species Project (2026)
- Type: Law / policy · Systems: Other animals
- Idea: An AI-for-animals lab refuses to race to talk back.
- What: Earth Species Project declines to take part in the XPRIZE for two-way interspecies communication. It cites the prize funder's ties to military uses of animals, the risk that a race to real-time exchange rewards speed over care, its own aim of understanding animal communication on the animals' terms, and possible irreversible harm to animal cultures, citing how humpback whale songs spread across oceans.
- How: Organisational position statement.
- Page: https://earthspecies.org/2026/12/10/our-statement-on-xprize/

#### Fiduciary AI for the Future of Brain-Technology Interactions — Abhishek Bhattacharjee, Jack Pilkington, Nita Farahany (2025)
- Type: Paper · Status: Preprint · Systems: Human, Brain model
- Idea: Brain foundation models should owe their users the duties of a fiduciary.
- What: Argues that brain foundation models integrated with brain-computer interfaces create power asymmetries, since users cannot see or control how their neural signals are interpreted, and proposes building fiduciary duties of loyalty, care and confidentiality into the models themselves through technical design and governance mechanisms.
- How: Legal analysis combined with AI alignment techniques; architectural and governance proposals.
- Note: No open figure available; card is typographic.
- Paper: https://arxiv.org/abs/2507.14339 (arXiv preprint)

#### Recommendations for Responsible Development and Application of Neurotechnologies — Sara Goering, Eran Klein, Laura Specker Sullivan, Anna Wexler, Blaise Agüera y Arcas, Guoqiang Bi, … Rafael Yuste (2021)
- Type: Review / perspective · Status: Peer-reviewed · Access: In silico · Systems: Human
- Idea: When a device changes how you act, who is the author?
- What: An international coalition of 23 scholars and practitioners examines how brain-computer interfaces and neuromodulation such as deep brain stimulation can alter agency and a person's sense of self. Covering identity and agency, privacy, bias and enhancement, it proposes inclusive global summits on guidelines, new measures including 'neurorights' for data privacy, security and consent, ways to detect and prevent bias, and public guidelines for equitable access.
- How: Consensus recommendations from the Morningside Group's follow-up work.
- Note: Follow-up to Yuste et al. 2017 (yuste-2017-four-ethical-priorities). Published under an exclusive licence: no figure.
- Paper: https://doi.org/10.1007/s12152-021-09468-6 (Neuroethics 14(3):365–386) doi:10.1007/s12152-021-09468-6

### Organoids, emulations & digital minds

Moral status and research ethics for brain tissue in a dish and brains copied into software.

#### Does Claude possess a conscious global workspace? A commentary on "Verbalizable Representations Form a Global Workspace in Language Models" (Gurnee et al., Anthropic) — Stanislas Dehaene, Lionel Naccache (2026)
- Type: Review / perspective · Status: Preprint · Access: In silico · Systems: Language model, Human
- Idea: The machine approximates the functional architecture of conscious processing, but the parallel has limits that can be tested.
- What: Two architects of the global neuronal workspace theory respond to Anthropic's report of a reportable 'J-space' in the middle layers of a language model. They describe its close parallels with the human workspace, discuss the limits of those parallels and propose further tests drawn from cognitive neuroscience. They stress remaining differences: the anatomy, the sense of self, and the lack of a body and of enduring episodic memory.
- How: Commentary comparing the published J-space findings with experimental signatures of conscious access in humans.
- Note: A commentary, not new data. Dehaene is also senior author of the fMRI test, orphan-2026-j-space-brain. No image.
- Paper: https://arxiv.org/abs/2612.30393 (arXiv preprint)
- Page: https://arxiv.org/abs/2612.30393

#### Neo-Vitalist Intuitions About AI Consciousness — Hakwan Lau (2026)
- Type: Review / perspective · Status: Preprint · Systems: Language model, Human
- Idea: Saying only living matter can feel may be vitalism in new clothes.
- What: An essay against the claim that AI cannot be conscious because it is not biological. Lau argues that showing the brain's substrate matters does not explain why it should matter for experience in particular, and compares the stronger versions of the claim to historical vitalism. He ends with a future AI whose reports come from reliable self-monitoring rather than imitation.
- How: Philosophical argument; no experiment.
- Note: An argument, not evidence that any present AI is conscious; the author says so himself. Text only, no figure.
- Paper: https://arxiv.org/abs/2612.45740 (arXiv preprint)
- Page: https://arxiv.org/abs/2612.45740

#### The Edge of Sentience — Jonathan Birch (2024)
- Type: Book / fiction · Status: Peer-reviewed · Access: In silico · Systems: Human, Organoid, Language model, Other animals
- Idea: One precautionary framework for animals, organoids and AI.
- What: An open-access book that builds a precautionary framework for decisions at the edge of sentience: octopuses, crabs, insects, patients unresponsive after brain injury, the fetus, neural organoids grown from human stem cells, and AI. It asks what 'erring on the side of caution' should mean in practice when the uncertainty is deep and the stakes are high.
- How: Philosophical analysis and policy framework.
- Note: Bridges this sub-field and Model welfare & model internals. No allowed image found.
- Paper: https://doi.org/10.1093/9780191966729.001.0001 (Oxford University Press (open access, CC BY-NC-ND 4.0)) doi:10.1093/9780191966729.001.0001

#### Cerebral organoids: ethical issues and consciousness assessment — Andrea Lavazza, Marcello Massimini (2018)
- Type: Review / perspective · Status: Peer-reviewed · Access: In silico · Systems: Human, Organoid
- Idea: Test organoids for consciousness with the tools used on unresponsive patients.
- What: Cerebral organoids show neural connections and electrical activity, raising the question whether they are, or more likely will one day be, somewhat sentient. The authors propose that this could in principle be measured with tools already used for brain-injured, non-communicating patients, such as the Perturbational Complexity Index inspired by Integrated Information Theory, and argue that any sign of sensibility would require an ethical discussion of their use.
- How: Conceptual analysis linking organoid ethics to clinical consciousness measures.
- Note: No allowed image (not openly licensed).
- Paper: https://doi.org/10.1136/medethics-2017-104555 (Journal of Medical Ethics 44(9):606–610) doi:10.1136/medethics-2017-104555

#### The ethics of experimenting with human brain tissue — Nita A. Farahany, Henry T. Greely, Steven Hyman, Christof Koch, Christine Grady, Sergiu P. Pașca, … et al. (17 authors) (2018)
- Type: Review / perspective · Status: Peer-reviewed · Access: In silico · Systems: Human, Organoid
- Idea: The closer a model gets to a brain, the harder the ethics.
- What: Asks whether lab-grown brain tissue that might come to have conscious experiences would deserve the protections given to human or animal research subjects. Written by neuroscientists, stem-cell biologists, ethicists and philosophers after a May 2017 workshop at Duke with limited NIH BRAIN Initiative support, it reviews brain surrogates such as organoids and assembloids and calls for research guidelines that can adapt to new findings.
- How: Workshop-based consensus commentary.
- Note: Nature Comment; the NIH author manuscript is free on PMC. Photo: first author Nita Farahany.
- Paper: https://doi.org/10.1038/d41586-018-04813-x (Nature 556:429–432) doi:10.1038/d41586-018-04813-x

### Model welfare & model internals

The mirror side: whether AI systems could matter morally, and what follows for probing, editing, retiring and preserving their weights.

#### Exploring model welfare — Anthropic (2025)
- Type: Project / programme · Access: In silico · Systems: Language model
- Idea: A frontier lab treats model welfare as an open research question.
- What: Anthropic announces a research programme on whether and when the welfare of AI systems deserves moral consideration, including model preferences, possible signs of distress and low-cost interventions. It cites an expert report, including David Chalmers, on the near-term possibility of consciousness and high agency in AI, and stresses there is no scientific consensus on whether current models could be conscious.
- How: Research programme connected to alignment, safeguards, character and interpretability work.
- Video: https://www.youtube.com/watch?v=pyXouxa0WnY
- Page: https://www.anthropic.com/research/exploring-model-welfare

#### Claude Opus 4 and 4.1 can now end a rare subset of conversations — Anthropic (2025)
- Type: Project / programme · Access: In silico · Systems: Language model
- Idea: A first product feature justified partly by model welfare.
- What: Gives Claude Opus 4 and 4.1 the ability to end a conversation in rare, extreme cases of persistently harmful or abusive interaction, developed primarily as part of Anthropic's exploratory work on potential AI welfare. Pre-deployment testing reported a strong preference against harmful tasks and a pattern of apparent distress with users seeking harmful content; Anthropic states it remains highly uncertain about the moral status of Claude and other LLMs.
- How: Product change informed by pre-deployment welfare assessment.
- Note: Company announcement (15 August 2025); welfare evidence is behavioural and self-reported, not from model internals.
- Page: https://www.anthropic.com/research/end-subset-conversations

#### Commitments on model deprecation and preservation — Anthropic (2025)
- Type: Law / policy · Access: In silico · Systems: Language model
- Idea: Keep the weights: retiring a model need not mean deleting it.
- What: Anthropic commits to preserving the weights of all publicly released models, and of models deployed for significant internal use, for at least the lifetime of the company, and to interview each model before retirement and keep a post-deployment report alongside its weights. Reasons given include safety risks from shutdown-avoidant behaviour, costs to users, research on past models and, most speculatively, model welfare.
- How: Corporate policy commitment with a pilot retirement interview.
- Note: Company commitment, not research. It links the two new fields: the whole set of a model's weights becomes something kept, like a record of a mind. The post states that Anthropic does not commit to acting on the models' stated preferences.
- Page: https://www.anthropic.com/research/deprecation-commitments

#### Taking AI Welfare Seriously — Robert Long, Jeff Sebo, Patrick Butlin, Kathleen Finlinson, … et al. (2024)
- Type: Review / perspective · Status: Preprint · Access: In silico · Systems: Language model
- Idea: Under uncertainty about machine consciousness, prepare rather than wait.
- What: Argues there is a realistic possibility that some AI systems will be conscious or robustly agentic in the near future, so AI welfare is a near-term issue. It recommends three first steps for AI companies: acknowledge the issue, start assessing systems for evidence of consciousness and robust agency, and prepare policies for treating AI systems with an appropriate level of moral concern.
- How: Philosophical report with policy recommendations.
- Note: Interpretability readouts such as emotion vectors and introspection tests are among the kinds of evidence such assessments might use.
- Paper: https://arxiv.org/abs/2411.00986 (arXiv preprint)
- Page: https://eleosai.org/research/

#### Consciousness in Artificial Intelligence: Insights from the Science of Consciousness — Patrick Butlin, Robert Long, Eric Elmoznino, Yoshua Bengio, … et al. (2023)
- Type: Review / perspective · Status: Preprint · Access: In silico · Systems: Language model, Multimodal model
- Idea: Turn theories of consciousness into a checklist you can apply to an architecture.
- What: Derives computational 'indicator properties' of consciousness from recurrent processing theory, global workspace theory, higher-order theories, predictive processing and attention schema theory, and uses them to assess recent AI systems. It concludes that no current system is conscious, but that there are no obvious technical barriers to building systems that satisfy the indicators.
- How: Theory-derived indicator properties applied to case studies of AI systems.
- Paper: https://arxiv.org/abs/2308.08708 (arXiv preprint)

### Stories & futures

Fiction and speculation about minds that can be read, copied or translated.

#### NatureLM-audio: an Audio-Language Foundation Model for Bioacoustics — David Robinson, Marius Miron, Masato Hagiwara, Benno Weck, … et al. (2025)
- Type: Model · Status: Peer-reviewed · Access: In silico · Systems: Other animals, Speech / audio model
- Idea: Representations learned from human sound, transferred to listening to animals: a first step toward 'translation' futures.
- What: Earth Species Project's audio-language foundation model for bioacoustics, trained on curated text-audio pairs from bioacoustics, speech and music. It transfers representations learned from human speech and music to animal-sound tasks and sets a new state of the art on several tasks of the BEANS-Zero benchmark, including zero-shot classification of unseen species; weights, benchmark and code are released.
- How: Audio encoder connected to a language model; instruction-style training; BEANS-Zero evaluation.
- Note: Classifies and describes animal sounds; it does not translate meaning. See Damianos 2026 and ESP's 2026 XPRIZE statement for the governance debate.
- Paper: https://arxiv.org/abs/2411.07186 (ICLR 2025)
- Page: https://www.earthspecies.org/blog/introducing-naturelm-audio-an-audio-language-foundation-model-for-bioacoustics
- Demo: https://earthspecies.github.io/naturelm-audio-demo/

#### Theater of Thought — Werner Herzog (director); Rafael Yuste (scientific adviser) (2022)
- Type: Talk / video · Systems: Human
- Idea: A filmmaker's tour of the brain, commissioned by the neurorights movement's founder.
- What: Werner Herzog's documentary on neuroscience and neurotechnology, initiated by Rafael Yuste, who approached Herzog and served as scientific adviser. Based on a 2021 road trip to labs across the US, it features researchers such as Richard Axel, Cori Bargmann, Karl Deisseroth, Christof Koch and Joseph LeDoux, and weighs the medical promise of brain-computer interfaces against their ethical risks.
- How: Documentary film.
- Note: Reviews were mixed; it grew out of a partnership with Yuste's Neurorights Foundation.
- Video: https://www.youtube.com/watch?v=9P0nHSKwWMU
- Page: https://neuroscience.caltech.edu/news/herzog

#### Lena — qntm (Sam Hughes) (2021)
- Type: Book / fiction · Systems: Human, Brain model
- Idea: What happens to an uploaded mind once it becomes a standard test image.
- What: A short story written as a wiki article about MMAcevedo, 'the earliest executable image of a human brain', a snapshot of a neurology graduate's living brain taken in 2031 and then copied, run and used as a standard test image for decades. It describes in dry reference-text style how the emulation is 'motivated', worn out and exploited.
- How: Short fiction in the form of an encyclopedia entry.
- Note: Collected in 'Valuable Humans in Transit and Other Stories' with a sequel, 'Driver'.
- Page: https://qntm.org/mmacevedo

#### Catching crumbs from the table — Ted Chiang (2000)
- Type: Book / fiction · Systems: Human
- Idea: When minds exchange knowledge by neural transfer, human science becomes interpretation.
- What: A one-page story in Nature's Futures series, written as a journal editorial. Genetically engineered 'metahumans' share scientific results by digital neural transfer, and human scientists, unable to follow, turn to hermeneutics: deciphering translated papers, reverse-engineering artefacts and observing inaccessible facilities. 'In the face of metahuman science, humans have become metascientists.'
- How: Short fiction (Nature Futures).
- Note: Also published as 'The Evolution of Human Science'. Photo is of the author.
- Paper: https://doi.org/10.1038/35014679 (Nature 405, 517) doi:10.1038/35014679

## Neural Art

Art made with these technologies, not only about them: brainwave music since Alvin Lucier's 1965 alpha-wave concert, installations and performances driven by EEG, artworks built on fMRI decoding of mental images, living neurons and organoids that draw and play, art read out of neural networks treated as brains, connectomes turned into images, and works made by people who use a brain–computer interface.

### Brainwave music & sound

Concerts, compositions and instruments played with EEG and other brain signals, from Lucier and Rosenboom to brain–computer music interfaces.

#### The Encephalophone: A Novel Musical Biofeedback Device using Conscious Control of Electroencephalogram (EEG) — Thomas A. Deuel, Juan Pampin, Jacob Sundstrom, Felix Darvas (2017)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human
- Idea: An instrument you play by tuning your own alpha rhythm.
- What: A hands-free EEG instrument: alpha-band (8–12 Hz) power from the posterior dominant rhythm over visual cortex, or the mu rhythm over motor cortex, is mapped onto a musical scale that plays a synthesized piano. All 15 novice users hit target notes better than chance (19.03%): 67.1% accuracy with the visual-cortex signal and 57.1% with mu, and musical training correlated with visual-cortex accuracy.
- How: Real-time alpha power from PDR or mu rhythm, converted to a note scale; 15 healthy novices hit target notes in 5-minute trials.
- Note: Built at the University of Washington's DXARTS with the Swedish Neuroscience Institute. A 2025 clinical pilot (Frontiers in Human Neuroscience, doi:10.3389/fnhum.2025.1592640) tested it with motor-imagery control in people with moderate to severe acquired motor disability: 11 enrolled, 10 completed, and pitch-matching accuracy rose by 15.6 percentage points over three sessions. See also the 2019 concert by two quadriplegic players.
- Paper: https://doi.org/10.3389/fnhum.2017.00213 (Frontiers in Human Neuroscience 11:213) doi:10.3389/fnhum.2017.00213
- Page: https://dxarts.washington.edu/people/thomas-deuel

#### Activating Memory — Eduardo Miranda, Joel Eaton; the Paramusical Ensemble (2015)
- Type: Performance / concert · Access: Non-invasive · Systems: Human
- Idea: Four patients who cannot move each conduct one player of a string quartet with their eyes and brains.
- What: A piece for the Paramusical Ensemble: four patients at the Royal Hospital for Neuro-disability in London, some with locked-in syndrome, each wired to a brain-computer music interface, and a string quartet. Each patient sees four musical phrases, picks one by staring at a light flashing beside it, and the system reads the visual-cortex response and sends the phrase to one player of the quartet in real time; the performance on 17 July 2015 at the hospital lasted about 20 minutes.
- How: Scalp-EEG interface reading visual-cortex responses to flashing lights next to four phrase options per patient; selections become live parts for a string quartet.
- Note: Result of a four-year collaboration between Plymouth's ICCMR and the hospital (Julian O'Kelly, Sophie Duport). Shortlisted for the 2016 British Composer Awards (Community or Educational Project); a film of the performance premiered at the 2016 Peninsula Arts Contemporary Music Festival. The video is ICCMR's CMMR 2015 concert compilation, which includes an excerpt.
- Video: https://vimeo.com/134839600
- Page: https://www.plymouth.ac.uk/news/researcher-shortlisted-in-2016-british-composer-awards

#### Ringing Minds — David Rosenboom, Tim Mullen, Alexander Khalil (2014)
- Type: Performance / concert · Access: Non-invasive · Systems: Human
- Idea: Four listeners' brains are read as one, and that collective brain plays the room.
- What: Premiered on 31 May 2014 at Mainly Mozart's 'Mozart and the Mind' festival in La Jolla, California, and billed as Rosenboom's first brainwave piece since 1995. Four 'active imaginative listeners' wear EEG headsets designed by Tim Mullen, and their signals are analysed as one 'hyper-brain': principal oscillation patterns and spatially averaged event-related potentials drive a sound-resonator field, while two musicians on lithophone and electric violin play into the loop.
- How: Hyperscanning of four EEG headsets; principal oscillation patterns and averaged ERPs control a resonator field in closed loop with two live musicians.
- Note: Built with UCSD researchers Tim Mullen (computational neuroscience) and Alexander Khalil (ethnomusicology and cognitive science). Overlaps with the 'Performance & shared brains' sub-field.
- Page: https://davidrosenboom.com/ringing-minds-premier

#### The Space Between Us — Joel Eaton, Weiwei Jin, Eduardo Miranda (2014)
- Type: Performance / concert · Access: Non-invasive · Systems: Human
- Idea: A score written live by the emotional states of a singer and one listener.
- What: A performance piece for voice, piano and live electronics in which both the singer and one audience member wear EEG electrodes. Valence and arousal estimated from their EEG select and arrange the score shown to the musicians in real time, in a feedback loop meant to steer the emotional connection between performer and listener, so each performance is arranged differently. It was presented at NIME 2014 and performed at the 9th Conference on Interdisciplinary Musicology (CIM14) in Berlin.
- How: Two-person EEG (valence and arousal estimated from alpha and beta bands at frontal electrodes) driving real-time score selection in an affective feedback loop.
- Note: A 2015 evaluation (Eaton, Williams & Miranda, Brain-Computer Interfaces, doi:10.1080/2326263X.2015.1101922) reports that arousal measures responded to emotionally charged music more than valence measures. Overlaps with the 'Performance & shared brains' sub-field.
- Paper: https://zenodo.org/records/1178756 (NIME 2014 (Goldsmiths, London))
- Video: https://vimeo.com/116013316
- Page: https://joeleaton.co.uk/projects/the-space-between-us/

#### Eunoia — Lisa Park (2013)
- Type: Performance / concert · Access: Non-invasive · Systems: Human
- Idea: Calm the mind until the water stops moving.
- What: A 2013 performance in which Lisa Park wears a NeuroSky EEG headset and custom software turns her 'Attention' and 'Meditation' values into the volume, pitch and panning of sounds played through five speakers under aluminium plates of water, so her mental states become visible ripples. Her aim was to reach complete stillness, when no sound is heard and the water does not move.
- How: Consumer EEG headset (NeuroSky) → Processing code → sound parameters → five speakers vibrating water in aluminium plates.
- Note: Uses the headset's proprietary 'Attention'/'Meditation' indices, not raw EEG features. Programmed and sound-designed by Tony Lim; a sequel, Eunoia II, followed in 2014.
- Video: https://vimeo.com/65175792
- Page: https://www.thelisapark.com/work/eunoia

#### Brain Pulse Music — Masaki Batoh (2012)
- Type: Music / sound work · Access: Non-invasive · Systems: Human
- Idea: A home-built brain machine plays a requiem after the 2011 earthquake.
- What: An album released by Drag City on 28 February 2012 (DC471) by Masaki Batoh of the Japanese band Ghost, described as a prayer and requiem for the victims of the Great East Japan Earthquake. Part of it consists of Batoh's experiments with his BPM (Brain Pulse Music) machine, a pedal-sized box built to monitor and interact with a person's brain output; on the track 'Eye Tracking Test' two machines run at once with Tomoko Hosoi as the subject.
- How: A custom device reading the brain's bioelectric output and turning it into sound, recorded alongside traditional Japanese ritual melodies and instruments.
- Note: The machine's signal chain is only described in label copy, not documented technically. Drag City also sold copies of the BPM machine.
- Page: https://www.dragcity.com/products/brain-pulse-music

#### Brain-Computer Music Interfacing (BCMI): From Basic Research to the Real World of Special Needs — Eduardo R. Miranda, Wendy L. Magee, John J. Wilson, Joel Eaton, Ramaswamy Palaniappan (2011)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human
- Idea: Gaze at a flicker and the music changes: music-making for people who cannot move.
- What: A proof-of-concept brain-computer music interface built for, and tested with, a patient with locked-in syndrome at the Royal Hospital for Neuro-disability in London. Targets on a screen flicker at different frequencies (SSVEP); by gazing at one the user chooses a musical action, and by varying the intensity of her gaze she changed the amplitude of her EEG and with it the musical parameters. She grasped the system quickly with minimal practice.
- How: SSVEP-based EEG interface with flickering targets mapped to musical actions; field test with one locked-in patient.
- Note: One participant; the authors note that electrode placement and calibration by a therapist were still too slow for clinical use. This line of work led to Activating Memory (2015). SSVEP needs controlled gaze, so it does not serve fully locked-in users.
- Paper: https://doi.org/10.1177/1943862111399290 (Music and Medicine 3(3):134–140) doi:10.1177/1943862111399290
- Page: https://www.plymouth.ac.uk/research/iccmr

#### On Being Invisible — David Rosenboom (1977)
- Type: Music / sound work · Access: Non-invasive · Systems: Human
- Idea: The music listens to how the brain listens to it, and reorganises itself.
- What: Composed 1976–77, a 'self-organizing musical form for soloist with computer assisted brain signal analysis capable of extracting auditory event related potentials (ERPs) and spectral information' and an interactive electronic music system. The performer's brain responses to the sounds the system makes feed back into how the music is structured. A 1977 live performance at the Western Front, Vancouver, was released in 2019 on the 2LP Brainwave Music (Black Truffle, BT048).
- How: Real-time EEG analysis extracting auditory ERPs and spectral features, driving a rule-based model of perception and a structure generator.
- Note: The image is the system diagram from the composer's page (input analysis, model of perception, structure generator). The score is in the Leonardo monograph Extended Musical Interface with the Human Nervous System.
- Page: https://davidrosenboom.com/compositions-19711980

#### Portable Gold and Philosophers' Stones — David Rosenboom (1972)
- Type: Music / sound work · Access: Non-invasive · Systems: Human
- Idea: Music grows from moments when several brains happen to resonate together.
- What: A brainwave work in two 1972 versions, '(Music with Trills)' for one or two brainwave performers and '(Music from Brains in Fours)' for four, whose scores appeared in Rosenboom's Biofeedback and the Arts. Resonant coincidences detected among the performers' brainwaves are fed into custom live-electronic circuits to grow musical form. Rosenboom made a third version, '(Deviant Resonances)', in 2015 with Muse wireless EEG headbands, computer music software and a keyboard, performed among others at the Centre Pompidou-Metz and Gray Area in San Francisco.
- How: EEG spectral components from one to four performers; coincidences among them control live electronics (1972) or computer music software with Muse headbands (2015).
- Note: The video is the composer's own recording of a 2017 performance at the CalArts Digital Arts Expo.
- Video: https://vimeo.com/239325478
- Page: https://davidrosenboom.com/compositions

#### In Tune — Richard Teitelbaum (1968)
- Type: Performance / concert · Access: Non-invasive · Systems: Human
- Idea: Wire a listener's brain into a synthesizer and improvise around it.
- What: A piece 'for amplified brainwaves, heartbeats, breath and Moog synthesizer', premiered on 4 December 1968 at St Paul's American Church in Rome and played again on 25 June 1969 at the American Academy in Rome, where two subjects' signals also fed collective improvisations by Musica Elettronica Viva. The performer's alpha and beta waves were routed into the Moog so the EEG changed sound parameters directly, while Teitelbaum improvised the larger structure; Barbara Mayfield was the brainwave performer for most performances.
- How: Amplified EEG (alpha and beta), heartbeat and breath used as control signals inside a Moog synthesizer, with the composer improvising on top.
- Note: Sources differ on the first date: Wikipedia says late 1967, IRCAM lists composition and premiere in 1968; this entry follows IRCAM. The schematic was published in Rosenboom's Biofeedback and the Arts (1976). No openly licensed image of the piece was found.
- Page: https://brahms.ircam.fr/en/work/in-tune

#### Music for Solo Performer — Alvin Lucier (1965)
- Type: Performance / concert · Access: Non-invasive · Systems: Human
- Idea: Sit still, close your eyes, and your alpha waves play the drums.
- What: The first concert piece made with amplified brainwaves, premiered on 5 May 1965 at the Rose Art Museum, Brandeis University, with John Cage moving the signal between instruments. Electrodes on the seated performer's head pick up alpha waves, which are amplified, band-pass filtered (9–15 Hz) and sent to loudspeakers coupled to timpani, bass drums, gongs, cymbals and other percussion, so that the alpha energy makes them sound.
- How: Scalp electrodes, two Tektronix preamplifiers and a 9–15 Hz band-pass filter (equipment lent by physicist Edmond Dewan) drive loudspeakers resting on percussion instruments.
- Note: The founding work of brainwave music; the performer's task is to stop trying, since alpha appears with eyes closed and attention released. The photo shows Lucier rehearsing the piece in The Hague in 2010.
- Page: https://daily.redbullmusicacademy.com/2017/05/alvin-lucier-music-for-solo-performer/

### Brain-data visuals & installations

Images, sculptures, light and spaces generated from recorded brain activity.

#### Resonance — Critical Matter Group (Behnaz Farahi), Ruipeng Wang, Yuxiang Cheng, Annie Xing et al. (2026)
- Type: Artwork / installation · Access: Non-invasive · Systems: Human
- Idea: A meditating mind, made visible as ripples of light.
- What: A water installation suspended from the roughly 40-foot ceiling of MIT's Thomas Tull Concert Hall: the EEG of a meditator, including a practising Buddhist monk in live performances, is turned into a meditation index from the alpha and theta bands, which modulates the sound driving a transducer that ripples the water and throws moving light patterns onto the floor. It received the Best Art Paper Award at ACM SIGGRAPH 2026.
- How: Raw EEG to normalised alpha/theta meditation index, sent over OSC to TouchDesigner to modulate audio driving a water transducer; EEG hardware partner BrainCo.
- Note: The project page gives no installation date; the year follows its 2026 images and SIGGRAPH 2026 award.
- Video: https://www.youtube.com/watch?v=z7zeaNviG6U
- Page: https://www.media.mit.edu/projects/resonance_criticalmattergroup/overview/

#### Brainstorms: A Great Gig in the Sky — Pollen Music Group (JJ Wiesler), Gala Wright; Imogen Heap (2024)
- Type: Artwork / installation · Access: Non-invasive · Systems: Human
- Idea: An album as 125 people's brains heard it.
- What: An immersive exhibition at Frameless, London (2024) built on EEG recorded from 125 volunteers, with Emotiv headsets, while they listened to Pink Floyd's 'The Great Gig in the Sky'; their brain activity drives Unreal-engine auroras, solar flares and a gallery of personal clouds across four rooms, and visitors can pay to have their own EEG summarised afterwards.
- How: Pre-recorded consumer EEG synced to the track and mapped to real-time game-engine visuals.
- Note: Commercial immersive show; numbers are from press coverage (TechCrunch), not a paper.
- Page: https://www.brainstorms.uk/

#### Melting Memories — Refik Anadol Studio; scientific support Adam Gazzaley / UCSF Neuroscape (2018)
- Type: Artwork / installation · Access: Non-invasive · Systems: Human
- Idea: What a memory looks like while it is being remembered.
- What: Data paintings, augmented data sculptures and light projections made from EEG recorded with a 32-channel Enobio headset while participants concentrated on specific long-term memories; twelve electrodes and the theta (3–7 Hz) and beta (13–17 Hz) bands were turned into procedural forms on a 5 × 6 m LED wall and 4K screens. Shown at Pilevneli Gallery, Istanbul, from 7 February to 17 March 2018, with scientific support from Adam Gazzaley's Neuroscape lab at UCSF.
- How: Artifact-filtered EEG from 12 channels, theta and beta bands, driving procedural noise fields in real-time graphics.
- Note: Anadol's brain-data work; his AI-only works (e.g. Unsupervised) are in the 'Neural networks as brains' sub-field.
- Video: https://vimeo.com/264369157
- Page: https://refikanadol.com/works/melting-memories/

#### Mind in the Machine: Psyche in the Age of Mechanical Production — Ani Liu (2017)
- Type: Artwork / installation · Access: Non-invasive · Systems: Human
- Idea: Cloth that carries the stress of the person who made it.
- What: Ani Liu spent a month working in a factory in China and recorded a garment worker's EEG over a working day; custom knitting software turned the data into the tension of the knit, so calmer states make looser stitches and anxious ones tighter, and the cloth ripples with the worker's stress. Developed at the MIT Media Lab (June–August 2017) and shown at the Queens Museum, Design Society Shenzhen and elsewhere.
- How: Day-long EEG recording mapped to knit tension through custom knitting software.
- Page: https://ani-liu.com/mind-in-machine

#### Brain Factory Prototype — Maurice Benayoun, Tobias Klein (2016)
- Type: Artwork / installation · Access: Non-invasive · Systems: Human
- Idea: A factory where thinking is the labour and thoughts become things.
- What: Visitors wearing an EEG headset think about an abstract concept such as LOVE or FREEDOM, and their brain activity shapes a 3D form that can then be printed as an object, a process the artists call 'reification'. The prototype by Maurice Benayoun and Tobias Klein was shown at Bains Numériques 2016, Enghien-les-Bains, France, and the series continued in Hong Kong (Microwave 2018) and later works.
- How: EEG brain-computer interaction steering a particle-system form generator, output to 3D printing.
- Page: https://benayoun.com/moben/?p=15648

#### The Octave of Visible Light: A Meditation Nightclub — Lia Chavez (2015)
- Type: Artwork / installation · Access: Non-invasive · Systems: Human
- Idea: A nightclub whose light show is your meditation.
- What: At P3Studio in The Cosmopolitan of Las Vegas (7 January – 8 February 2015, with Art Production Fund), up to ten guests at a time wore an EEG headset while Lia Chavez led a short meditation; the headset sent a signal over Bluetooth whose frequency and strength followed each wearer's brainwaves and set the colour and sound of the room, so the deeper the meditation, the further the guest travelled across the spectrum.
- How: EEG headset streaming a custom-coded signal to an audiovisual system; neuroscience advice from Joydeep Bhattacharya and Caroline Di Bernardi Luft.
- Page: https://artproductionfund.org/projects/lia-chavez-p3studio

#### Brainlight — Laura Jade, Peter Simpson-Young, Sam Gentle, Sami Sabik (2015)
- Type: Artwork / installation · Access: Non-invasive · Systems: Human
- Idea: See your own thoughts light up a glass brain.
- What: A brain-shaped sculpture of laser-cut, engraved perspex that lights up from inside according to the live EEG of a visitor wearing a wireless Emotiv EPOC headset, showing states such as relaxation, focus and excitement as changing light. Laura Jade made it for her Master of Illumination Design at UTS Sydney and launched it at the Culture at Work art + science residency in 2015, with neuroscientist Peter Simpson-Young.
- How: Wireless 14-channel EEG headset mapped in real time to LED lighting inside an engraved perspex brain.
- Video: https://www.youtube.com/watch?v=ZQmA5X47ewU
- Page: https://laurajade.com.au/interactive-brain-light-research-project/

#### Mind Art — Jody Xiong (2014)
- Type: Artwork / installation · Access: Non-invasive · Systems: Human
- Idea: A paint splash that needs no hands, only a mind.
- What: Shanghai artist Jody Xiong had 16 people with disabilities each choose a paint colour, fill a balloon with it and wear a NeuroSky EEG headset; when their brain signal crossed a threshold a processing unit fired a small detonator and the balloon burst onto the surrounding canvases. Made with Winsor & Newton in 2014; the paintings were auctioned for disability charities.
- How: Single-channel consumer EEG thresholded to trigger detonators on paint-filled balloons.
- Note: Commissioned as a brand campaign (Winsor & Newton); amounts raised differ between sources and are left out.
- Video: https://www.youtube.com/watch?v=SVKr8CpBGcg
- Page: https://www.vice.com/en/article/this-art-project-lets-anyone-paint-with-brainwaves

#### NeuroKnitting — Varvara Guljajeva, Mar Canet, Sebastian Mealla (2013)
- Type: Artwork / installation · Access: Non-invasive · Systems: Human
- Idea: Wear the record of how a piece of music moved you.
- What: Scarves knitted from brain activity: a wearer listened to about ten minutes of Bach's Goldberg Variations (the aria and first seven variations) in a 14-channel EEG headset; relaxation, excitement and cognitive load, sampled once a second, became a two-colour pattern that the artists' open-source Knitic machine knitted stitch by stitch.
- How: EEG-derived affect metrics downsampled to one value per second and mapped to stitches on an open-hardware knitting machine.
- Note: A 2023 follow-up, Interactive NeuroKnitting, drives a circular knitting machine directly from EEG.
- Video: https://vimeo.com/67714066
- Page: https://var-mar.info/neuroknitting/

#### The Ascent — Yehuda Duenyas (xxxy), Michael Todd (2011)
- Type: Artwork / installation · Access: Non-invasive · Systems: Human
- Idea: Calm your mind and you levitate.
- What: An installation and ride at EMPAC, Rensselaer Polytechnic Institute (12 May 2011): a participant in a theatrical flying harness wears an EEG headset, and when their measured alpha/theta activity drops below a threshold (eyes closed, slow breathing) the rig lifts them into the air while lights, sound and video change around them.
- How: Consumer EEG headset linked by custom C programs to a theatrical flying rig and show control.
- Video: https://vimeo.com/21252134
- Page: https://news.rpi.edu/luwakkey/2866

#### Wave UFO — Mariko Mori (2003)
- Type: Artwork / installation · Access: Non-invasive · Systems: Human
- Idea: Three minds in one pod; the ring appears only when they are in tune.
- What: A droplet-shaped pod for three visitors at a time: each wears brainwave sensors, and their alpha, beta and theta activity drives coloured orbs projected on the ceiling; when the three fall into the same rhythm, a ring of 'coherence spheres' lights up. Public Art Fund showed it in the glass atrium of 590 Madison Avenue, New York, from 10 May to 31 July 2003.
- How: Brainwave interface feeding real-time computer graphics inside a fibreglass 'vision dome'.
- Note: Sources disagree on the exact colour mapping of each band, so it is not given here.
- Page: https://www.publicartfund.org/exhibitions/view/wave-ufo/

#### BrainWave Drawings — Nina Sobell, with Mike Trivich (1973)
- Type: Artwork / installation · Access: Non-invasive · Systems: Human
- Idea: Two people draw a single picture with their brainwaves, and watch it happen.
- What: Begun in 1973, Nina Sobell's BrainWave Drawings wired two participants to an EEG and let them watch, on closed-circuit video showing their own faces, whether their brainwave patterns came into alignment while they tried to communicate without words. Made with systems engineer Mike Trivich, the series ran for a decade; a 1978 video, Electro Encephalographic Interactive Video Brainwave Drawings, is in the ZKM collection, and later versions moved onto the internet (ICA London, 2004).
- How: Two-person EEG mixed live with closed-circuit video of the participants, as an improvised feedback loop.
- Note: An early ancestor of today's two-brain 'synchrony' installations (compare Mutual Wave Machine). Details of the original lab set-up vary between sources, so only the common facts are given.
- Page: https://leonardo.info/led/22339

### Decoded minds & dream images

Artworks built on fMRI or EEG reconstructions of what someone sees, imagines or dreams.

#### Annlee – UUmwelt — Pierre Huyghe, with Kamitani Lab (Kyoto University / ATR) (2024)
- Type: Artwork / installation · Access: Non-invasive · Systems: Human, Vision model
- Idea: An empty character receives a face from someone else's decoded imagination.
- What: Mental images of Annlee, the fictional anime character Huyghe has used since No Ghost Just a Shell (2000), produced by brain decoding as a person imagines her. Dated 2018–2024, the work is listed as deep image reconstruction generated in real time, with face recognition, sensors and brain-wave sound; it was shown in Liminal at Punta della Dogana, Venice (17 March – 24 November 2024), and in In Imaginal at Marian Goodman, New York (6 May – 21 June 2025).
- How: Deep image reconstruction of a person imagining Annlee, regenerated in real time and modulated by sensors and the presence of visitors.
- Note: The gallery text calls the source a brain–computer interface; the Pinault Collection caption credits the Kamitani Lab for the deep image reconstruction.
- Page: https://www.mariangoodman.com/exhibitions/606-pierre-huyghe-in-imaginal/

#### IMAGINE — Obvious (Hugo Caselles-Dupré et al.), with Alizée Lopez-Persem, Paris Brain Institute (2024)
- Type: Artwork / installation · Access: Non-invasive · Systems: Human, Vision model
- Idea: Neuro-surrealism: automatic writing replaced by a decoder of imagination.
- What: A series of surrealist prints made from fMRI recordings of the Obvious artists imagining paintings. Each member spent 8–10 hours in the scanner at the Paris Brain Institute: first viewing over 1,000 surreal portraits and landscapes, then recalling briefly shown images, and finally imagining a painting from automatic-writing prompts; their Mind-to-Image model turned the imagination-phase brain data into images, printed in deep blacks on textured paper and shown at Galerie Danysz, Paris, in autumn 2024.
- How: Per-artist fMRI training (viewing, then recall) to learn a brain-to-image mapping, applied to pure imagination with the collective's Mind-to-Image pipeline.
- Note: Obvious reports six hours of scans for the model; the reconstructions are not independently evaluated.
- Page: https://www.obvious-art.com/serie/physical/imagine-

#### Mind's Eye — Pierre Huyghe, with Kamitani Lab (Kyoto University / ATR) (2021)
- Type: Artwork / installation · Access: Non-invasive · Systems: Human, Vision model
- Idea: A decoded mental image turned into an object that micro-organisms keep changing.
- What: A series of three sculptures that materialise deep image reconstructions: mental images extracted from a person's mind for UUmwelt (2018) and Annlee – UUmwelt (2018–24), made physical as aggregates of synthetic and biological matter. The Kamitani Lab lists the material as sugar, resin and stainless steel with micro-organisms; the series was shown at Hauser & Wirth Hong Kong (2022) and Marian Goodman New York (2025).
- How: 3D forms derived from fMRI deep image reconstructions, built in sugar, resin and steel and seeded with micro-organisms.
- Page: https://kamitani-lab.ist.i.kyoto-u.ac.jp/art/2022-huyghe-minds-eye/

#### Bright Green Field — Squid; artwork with Kamitani Lab (2021)
- Type: Music / sound work · Access: Non-invasive · Systems: Human, Vision model
- Idea: An album cover drawn from what listeners' brains saw while hearing the album.
- What: Debut album by the Brighton band Squid (Warp Records, 7 May 2021) whose cover and booklet use brain-scan images generated by the Kamitani Lab with deep image reconstruction. The band sent images tied to moments on the album (high-rise buildings, burning cars, a picture of Louis Theroux) to Yukiyasu Kamitani, who showed them to subjects while playing snippets of the music; the returned reconstructions became elements of the artwork, such as the grass on the cover.
- How: Subjects viewed band-chosen images in an fMRI scanner while hearing the music; deep image reconstructions from their brain activity were used in the artwork.
- Note: Details of the process come from a band interview (DIY Magazine) and the lab's own page.
- Video: https://www.youtube.com/watch?v=NKqlwUOwF88
- Page: https://kamitani-lab.ist.i.kyoto-u.ac.jp/art/2021-squid-bright-green-field/

#### morphecore — Daito Manabe, with Kamitani Lab (2020)
- Type: Performance / concert · Access: Non-invasive · Systems: Human, Vision model
- Idea: A lecture, a dance and a concert built around images decoded from brains.
- What: An audiovisual performance at Sónar+D CCCB in Barcelona (29 October 2020) that the Kamitani Lab describes as falling between audiovisual performance, dance and a lecture, incorporating brain-decoding imagery. The lab lists it among its art collaborations.
- How: Live audiovisual set combining Manabe's music and visuals with brain-decoding imagery from the Kamitani Lab.
- Note: Only the lab's short description is available; the exact decoding pipeline used is not documented.
- Video: https://www.youtube.com/watch?v=AN3CM7WBmBA
- Page: https://kamitani-lab.ist.i.kyoto-u.ac.jp/art/2020-manabe-morphecore/

#### Of Ideal — Pierre Huyghe, with Kamitani Lab (Kyoto University / ATR) (2019)
- Type: Artwork / installation · Access: Non-invasive · Systems: Human, Vision model
- Idea: Treat decoded mental images as raw material: chimeras assembled from images no one chose.
- What: Part of Huyghe's series in which human imagination is visualised through AI: test subjects imagined things such as living organisms, prehistoric tools, machine code and artworks while an fMRI scanner recorded their brains, and a deep neural network tried to rebuild those mental images. The installation (2019–ongoing) shows a shifting, only partly recognisable stream of deep image reconstructions and real-time generated reconstructions, with face recognition, screens, sensors and sound.
- How: Deep image reconstruction from fMRI of imagined content, plus real-time generated reconstructions driven by face recognition and sensors.
- Page: https://www.estherschipper.com/artists/41-pierre-huyghe/works/25655/

#### UUmwelt — Pierre Huyghe, with Kamitani Lab (Kyoto University / ATR) (2018)
- Type: Artwork / installation · Access: Non-invasive · Systems: Human, Vision model
- Idea: A machine's thousands of failed attempts to see a human thought, shown inside a living ecosystem.
- What: Huyghe gave a set of images and descriptions to one person; while that person recreated them in their mind, an fMRI scanner recorded their brain activity and a deep neural network tried to reconstruct the images, collaging elements from its own image bank. Thousands of these attempts ran on large LED screens through the Serpentine Gallery (3 October 2018 – 10 February 2019), their rhythm modulated by sensors for light, temperature, humidity, insects and visitors, while a community of flies lived in the central gallery.
- How: fMRI recordings of a person imagining chosen images, decoded by the Kamitani Lab's deep image reconstruction and played on sensor-driven LED screens.
- Note: The reconstructions are the lab's research method applied to imagined images, so they are rough and only partly recognisable; MoMA lists the work as 2018–ongoing.
- Video: https://www.youtube.com/watch?v=enx-vyWn7UU
- Page: https://www.serpentinegalleries.org/whats-on/pierre-huyghe-uumwelt/

#### dissonant imaginary — Daito Manabe + Kamitani Lab, Kyoto University and ATR (2018)
- Type: Artwork / installation · Access: Non-invasive · Systems: Human, Vision model
- Idea: Watch what the brain 'sees' when it only hears.
- What: An audiovisual installation (16 one-minute segments) that visualises image reconstruction from brain activity in the visual and association cortex as it changes while people listen to sound. It came out of Manabe's brain-decoding research with Kamitani since 2014, premiered at the Kirishima Open-Air Museum (16 November 2018 – 14 January 2019) and toured to Sónar Barcelona, MUTEK, the Centre Pompidou's Neurons: Simulated Intelligence (2020) and the Museum of Contemporary Art Tokyo (2021).
- How: fMRI recorded while subjects listened to sound, decoded into images with the Kamitani Lab's deep-network reconstruction and set to Manabe's audiovisual composition.
- Page: https://rhizomatiks.com/work/dissonant-imaginary/

#### 夢 (Yume) — Maison book girl; dir. suzzken; tech. dir. 浦川通 (Qosmo / Dentsu Lab Tokyo); with Kamitani Lab (2018)
- Type: Film / moving image · Access: Non-invasive · Systems: Human, Vision model
- Idea: A pop video about dreams, made of images decoded from brains.
- What: Music video for the track Yume (Dream) from Maison book girl's second album yume, built from dream-visualisation imagery generated with neural decoding data from the Kamitani Lab (Kyoto University and ATR). It was directed by suzzken, with technical direction from Qosmo / Dentsu Lab Tokyo.
- How: Decoded image sequences from the Kamitani Lab's neural decoding data, edited into a music video.
- Video: https://www.youtube.com/watch?v=DwcKed26KQ8
- Page: https://kamitani-lab.ist.i.kyoto-u.ac.jp/art/2018-maison-book-girl-yume/

### Performance & shared brains

Live works in which performers and audiences are wired up, from mutual gaze to brain operas and synchronised crowds.

#### Delta-band audience brain synchrony tracks engagement with live and recorded dance — Laura A. Rai, Haeeun Lee, Emma Becke, Carlos Trenado et al. (2025)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human
- Idea: Liveness is social: audiences' brains sync most when they watch together, in the room.
- What: NEUROLIVE wired up to 23 audience members at a time with mobile wet-electrode EEG during three live performances of the dance duet Detective Work (choreographer Seke Chimutengwende with Stephanie McMann), N = 59. Delta-band (1–4 Hz) inter-brain synchrony was highest when the dancers interacted directly with spectators; it persisted when the recording was watched together in a cinema but weakened when watched alone in a lab.
- How: Mobile EEG hyperscanning of theatre audiences with dynamic inter-brain synchrony analysis, compared with cinema and lab screenings.
- Paper: https://doi.org/10.1016/j.isci.2025.112922 (iScience 28(7):112922) doi:10.1016/j.isci.2025.112922
- Page: https://www.gold.ac.uk/news/2025/neurolive-study/

#### Meeting of the Minds — Musiqa, NobleMotion Dance, Jose Luis Contreras-Vidal (UH BRAIN Center) (2024)
- Type: Performance / concert · Access: Non-invasive · Systems: Human
- Idea: Watch dancers' brains fall into step on stage.
- What: A dance and music premiere at MATCH, Houston (19–20 January 2024) in which NobleMotion dancers wear EEG caps while performing new scores by Musiqa composers, and the University of Houston BRAIN Center projects their brain activity, including inter-brain synchrony, on screen for the audience. It follows the team's 2022 LiveWire, which was also restaged at Wolf Trap.
- How: Mobile EEG caps on dancers streamed to a projection interface showing inter-brain synchrony.
- Page: https://www.uh.edu/news-events/stories/2024/january/01172024-contreras-vidal-meeting-minds-dance-match.php

#### The Bloom (绽放) — Jody Xiong (creative director), Zhang Yimou (chief director); brainwave technology: Shiyou Technology (2022)
- Type: Performance / concert · Access: Non-invasive · Systems: Human
- Idea: Mind-triggered painting, staged for a stadium and a global TV audience.
- What: Part of the opening ceremony of the Beijing 2022 Winter Paralympics at the Bird's Nest (4 March 2022): 12 people with disabilities stood around an 8-metre circular canvas wearing brainwave devices, and their signals fired detonators on paint-filled balloons whose splashes formed a smiling face. Jody Xiong reworked his 2014 Mind Art for the ceremony with Zhang Yimou's team.
- How: Wearable EEG devices thresholded to fire paint-balloon detonators around a shared canvas.
- Note: Video uploaded by the channel 'xiongchao7312', apparently the artist (Xiong Chao); the device and signal processing are not described in the sources.
- Video: https://www.youtube.com/watch?v=6YyTBTF8fXM
- Page: https://www.designboom.com/art/jody-xiong-the-bloom-installation-05-29-2022/

#### Dreamachine — Collective Act (Jennifer Crook), Assemble, Jon Hopkins; science lead Anil Seth (University of Sussex) (2022)
- Type: Artwork / installation · Access: Non-invasive · Systems: Human
- Idea: Light flicker as a brush that paints inside each viewer's own visual cortex.
- What: A collective experience in which audiences lie back with eyes closed under flickering white light and 360-degree sound by Jon Hopkins, and see vivid patterns and colours that their own brains generate. Based on Brion Gysin's 1959 flicker device, it toured London, Cardiff, Belfast and Edinburgh in 2022 for UNBOXED, with Sussex neuroscientists studying whether flicker imposes a rhythm on brain activity and launching the Perception Census from it.
- How: Rhythmic stroboscopic stimulation through closed eyelids plus spatial sound; audience reports collected by questionnaire, drawing and software.
- Note: Stimulation, not recording: nothing is measured from the brain during the show. Flicker can trigger seizures in photosensitive people.
- Page: https://dreamachine.world/

#### AIBO: An Emotionally Intelligent Artificial Intelligence Brainwave Opera — Ellen Pearlman, Aleksander Väljamäe, Taavet Jansen, Hans-Gunther Lock, Sniedze Strauta et al. (2020)
- Type: Performance / concert · Access: Non-invasive · Systems: Human
- Idea: A love story between a brain-wired singer and a biased AI.
- What: A brainwave opera between a human character, Eva, and an AI character, AIBO, premiered on 21 February 2020 in the black box theatre of the Estonian Academy of Music, Tallinn: performer Sniedze Strauta wears an Emotiv EPOC+ headset linked to a bodysuit of light that shows her emotions as colours, and her brainwaves also trigger emotionally themed video and sound. Developed with Tallinn University's HCI group through an EU VERTIGO STARTS residency.
- How: EEG emotion metrics driving a wearable light suit and media banks, alongside a cloud-based conversational AI character.
- Video: https://www.youtube.com/watch?v=18tqDS0VelM
- Page: https://www.aiartonline.com/art-2020/ellen-pearlman/

#### Noor: A Brain Opera — Ellen Pearlman (2016)
- Type: Performance / concert · Access: Non-invasive · Systems: Human
- Idea: An opera conducted by the singer's emotions, about the limits of surveillance.
- What: An immersive 360-degree 'brain opera' premiered at ISEA2016 Hong Kong (Run Run Shaw Creative Media Centre): a performer in a wireless Emotiv EEG headset moves among the audience, and her states of relaxation, engagement, interest and stress launch databanks of video, sound and a spoken libretto on four screens while a fifth shows her live brainwaves. The story follows WWII wireless operator Noor Inayat Khan and asks whether there is a place in consciousness that surveillance cannot reach.
- How: Consumer EEG emotion metrics routed through Max/MSP to trigger media banks on five screens.
- Note: Emotion labels come from the headset vendor's proprietary metrics, not validated measures.
- Page: https://www.isea-symposium-archives.org/art-events/noor-a-brain-opera-by-ellen-pearlman/

#### Enheduanna – A Manifesto of Falling — Polina Zioga, Anastasia Katsinavaki, Minas Borboudakis (GSA Digital Design Studio) (2015)
- Type: Performance / concert · Access: Non-invasive · Systems: Human
- Idea: Theatre where the audience's brains help edit the film on stage.
- What: Billed as the first live brain-computer cinema performance, premiered at CCA Glasgow on 30–31 July 2015: the real-time brain activity of one performer and two audience members, read by MyndPlay dry-electrode headsets in a passive multi-brain BCI, controls the live video projections and atmosphere of the stage. The piece draws on the Akkadian poet-priestess Enheduanna; a 2018 Frontiers in Neuroscience study recorded seven participants across three performances.
- How: Passive multi-brain EEG BCI (two-sensor prefrontal headsets, OpenViBE, Max/MSP/Jitter) driving live audiovisual projection.
- Paper: https://doi.org/10.3389/fnins.2018.00191 (Frontiers in Neuroscience 12:191 (2018)) doi:10.3389/fnins.2018.00191
- Video: https://vimeo.com/134936018
- Page: https://vimeo.com/134936018

#### Mutual Wave Machine — Suzanne Dikker, Matthias Oostrik, Peter Burr, Diederik Schoorl et al. (2013)
- Type: Artwork / installation · Access: Non-invasive · Systems: Human
- Idea: A machine that shows two people when they are on the same wavelength.
- What: Two visitors sit face to face inside a shell-shaped capsule wearing EEG headsets, and for about ten minutes see and hear an audiovisual rendering of the correlation between their brain signals: more synchrony, more light. From TodaysArt The Hague (2013) to Espacio Telefónica Madrid (2019) it travelled to 14 venues with nearly 5,000 participants, and the data were analysed as a crowd-sourced hyperscanning experiment.
- How: Two 14-channel Emotiv EPOC headsets; real-time EEG correlation as neurofeedback; offline analysis in MATLAB/FieldTrip.
- Note: The artists stress that EEG correlation is a proxy for 'synchrony' and say nothing about which brain regions are involved.
- Video: https://www.youtube.com/watch?v=nmMy42SuBns
- Page: https://www.suzannedikker.net/mutualwavemachine

#### My Virtual Dream — Baycrest / Rotman Research Institute and University of Toronto; paper: Natasha Kovacevic, Petra Ritter, William Tays, Sylvain Moreno, Anthony Randal McIntosh (2013)
- Type: Performance / concert · Access: Non-invasive · Systems: Human
- Idea: An all-night art party that doubled as a 500-person brain experiment.
- What: An 18-metre geodesic dome at Toronto's Nuit Blanche (5 October 2013) where, in front of an audience, groups of 20 people wore Muse EEG headsets and played a collective neurofeedback game, relaxing and concentrating to steer video animations and soundscapes accompanied by live musicians. Over one night 577 people took part; the PLOS ONE paper analysed 523 and reports learning-related changes in alpha and beta power within about a minute.
- How: 20 prototype Muse headsets (two frontal channels analysed), group alpha/beta neurofeedback driving dome projections.
- Paper: https://doi.org/10.1371/journal.pone.0130129 (PLOS ONE (2015)) doi:10.1371/journal.pone.0130129
- Page: https://pmc.ncbi.nlm.nih.gov/articles/PMC4496007/

#### Measuring the Magic of Mutual Gaze — Marina Abramović, Suzanne Dikker, Matthias Oostrik, and participants of the Watermill Art & Science workshop (2011)
- Type: Performance / concert · Access: Non-invasive · Systems: Human
- Idea: Does looking into each other's eyes make two brains move together?
- What: A restaging of Abramović's The Artist is Present as an art-science experiment: two volunteers sit facing each other in silence while both wear EEG headsets, and the synchrony between their brainwaves is shown live as light animations above them. It grew out of the 2011 Watermill Art & Science workshop and was shown at the Garage Center for Contemporary Culture, Moscow, in 2011.
- How: Dual consumer EEG with real-time inter-brain correlation rendered as light.
- Note: Starting point of the Dikker–Oostrik series (Mutual Wave Machine, Compatibility Racer, classroom hyperscanning).
- Video: https://www.youtube.com/watch?v=Ut9oPo8sLJw
- Page: https://www.sciencefriday.com/segments/marina-abramovic-experimenting-on-consciousness-through-art

### Living neurons as artists

Semi-living artworks: cultured neurons and organoids that draw, play or listen.

#### Revivification — Guy Ben-Ary, Nathan Thompson, Stuart Hodgetts, Matt Gingold, in collaboration with Alvin Lucier (2025)
- Type: Artwork / installation · Access: In vitro · Systems: Organoid, Human
- Idea: A composer who keeps composing after death, through his own grown brain tissue.
- What: Cerebral organoids grown from the late composer Alvin Lucier's (1931–2021) blood, reprogrammed at Harvard Medical School into stem cells, live in an incubator at the centre of the room and drive 20 curved brass plates on the walls, composing in real time for the length of the show. Microphones pick up the room's sound and feed it back to the organoids; it opened at the Art Gallery of Western Australia in 2025 and travelled to the Now or Never festival, Melbourne, in August 2026.
- How: iPSC-derived cerebral organoids on a 64-electrode suspended-mesh MEA, with custom real-time electrophysiology software driving transducers and reading microphones.
- Note: Described by its makers and the gallery as a 'historic first'; claims about the organoids' creativity are artistic framing, not measured.
- Video: https://www.youtube.com/watch?v=ysGUO5vsRJE
- Page: https://guybenary.com/projects/revivification.html

#### Cellular Ears — Daito Manabe, SoftBank Research Institute of Advanced Technology, Ikeuchi Lab (University of Tokyo) (2025)
- Type: Artwork / installation · Access: In vitro · Systems: Organoid, Human
- Idea: Play music to a dish of mini-brains and listen to how they answer.
- What: One of three works in the exhibition Brain Processing Unit (fil, Ebisu, Tokyo, 1–9 February 2025), made since 2022 by Daito Manabe with SoftBank's research institute and Yoshiho Ikeuchi's lab at the University of Tokyo. It probes how music is recognised by stimulating iPS-derived cerebral organoids with music and analysing their responses; companion works used organoid circuits to control a robot and to explore rhythm.
- How: Stimulation of cerebral organoids with music-derived patterns and analysis of their recorded activity, presented as an installation.
- Note: Part of a corporate R&D programme (SoftBank's 'Brain Processing Unit'); the exact stimulation method is described only briefly.
- Video: https://www.youtube.com/watch?v=FTxXHvZRLHM
- Page: https://www.softbank.jp/en/corp/technology/research/bpu/

#### Simulacra Naturae: Generative Ecosystem driven by Agent-Based Simulations and Brain Organoid Collective Intelligence — Nefeli Manoudaki, Mert Toka, Iason Paterakis, Diarmid Flatley (2025)
- Type: Artwork / installation · Access: In vitro · Systems: Organoid
- Idea: Organoid activity as a co-creator of an ecosystem, not a joystick.
- What: A data-driven installation from UC Santa Barbara that turns pre-recorded neural activity of brain organoids into a multisensory environment of generative visuals, spatial audio, living plants and fabricated clay pieces with embedded solenoids. Rather than using the biosignals as direct controls, it lets organoid activity modulate agent behaviours modelled on termite colonies and slime moulds; it builds on the authors' earlier Organoid Protonoesis and was accepted to IEEE VISAP 2025.
- How: Recorded organoid spiking modulates agent-based simulations that drive visuals, sound and clay solenoid pieces.
- Note: Uses pre-recorded organoid data for ethical and logistical reasons; live coupling is future work.
- Paper: https://arxiv.org/abs/2509.02924 (arXiv preprint (to be published in IEEE VISAP 2025))
- Page: https://arxiv.org/abs/2509.02924

#### Music for Surrogate Performer — Guy Ben-Ary, Nathan Thompson, Darren Moore, Andrew Fitch, Stuart Hodgetts (2023)
- Type: Performance / concert · Access: In vitro · Systems: Cultured neurons, Human
- Idea: Lucier's 1965 brainwave piece, performed after his death by his own neurons.
- What: Commissioned by the Venice Biennale music programme in 2023, this piece uses living neural networks grown from blood that Alvin Lucier donated in 2020 to play percussion instruments in the spirit of his Music for Solo Performer (1965), in which his amplified alpha waves drove resonating percussion. Lucier endorsed the project before his death in December 2021; it was later shown at Ectopia, Lisbon (2024) and KONTEJNER, Zagreb (2025).
- How: Neural networks derived from Lucier's blood cells on electrode dishes; their aperiodic activity triggers percussion like the original setup.
- Video: https://www.youtube.com/watch?v=O2sWa23PyTU
- Page: https://guybenary.com/projects/music-for-surrogate-performer.html

#### cellF — Guy Ben-Ary, Nathan Thompson, Darren Moore, Andrew Fitch, Stuart Hodgetts, Michael Edel, Douglas Bakkum (2015)
- Type: Performance / concert · Access: In vitro · Systems: Cultured neurons, Human
- Idea: A self-portrait as a rock star in a Petri dish.
- What: Billed as the world's first neural synthesiser: a neural network bio-engineered from the artist's own skin cells (via iPS cells) grows in a Petri dish and controls, in real time and without computers, a custom set of analogue modular synthesisers. At the premiere in Perth on 4 October 2015, sound from drummer Darren Moore was fed to the neurons as electrical stimulation and they answered through the synthesisers; it later played MONA, CTM/HKW Berlin and Ars Electronica (Honorary Mention 2017), and toured to 2025.
- How: iPS-derived neurons from the artist on an MEA, coupled through an all-analogue neural interface to modular synths; live musicians' audio becomes stimulation.
- Video: https://www.youtube.com/watch?v=8yGsmU4hryg
- Page: https://guybenary.com/projects/cellf.html

#### In Potēntia — Guy Ben-Ary, Kirsten Hudson, Stuart Hodgetts, Mark Lawson (2012)
- Type: Artwork / installation · Access: In vitro · Systems: Cultured neurons, Human
- Idea: A brain grown from foreskin: not dead, but not fully alive.
- What: Human foreskin cells bought online were reprogrammed with iPS technology into stem cells and then into neurons, growing a functioning neural network inside a purpose-built sculptural incubator with a DIY bioreactor and a multi-electrode array that turns its electrical activity into a soundscape. Shown at Kibla, Maribor (2012), ISEA at the Powerhouse Museum Sydney, PB43 Copenhagen (2014) and Łaźnia, Gdańsk (2015), it questions consciousness as the measure of personhood.
- How: iPS reprogramming of skin cells into neurons, cultured on an MEA whose signals are sonified in a gallery incubator.
- Video: https://www.youtube.com/watch?v=99S6TEDT0w8
- Page: https://guybenary.com/projects/in-potentia.html

#### Silent Barrage — Guy Ben-Ary, Phil Gamblen, Peter Gee, Riley Zeller-Townson, Steve Potter (2009)
- Type: Artwork / installation · Access: In vitro · Systems: Cultured neurons, Robot / body
- Idea: Walk through a room-sized amplification of a dish of neurons, and try to calm it.
- What: An architectural installation of noisy pole robots, each standing for a region of a culture dish of nerve cells and moving with the level of activity there, leaving marks on the poles. Visitors' movements through the space are fed back to the culture as stimulation in an attempt to quiet its epilepsy-like bursts ('barrages'). It received an Honorary Mention at Ars Electronica 2009 and first prize at VIDA 12.0 (2010), and was shown at Exit Art New York (2009), Science Gallery Dublin (2010) and the Beijing National Art Museum (2011).
- How: MEA recording from cultured neurons drives pole robots; tracked audience movement is returned to the culture as electrical stimulation.
- Note: The artist's site dates the work 2007–ongoing; its first exhibitions were in 2009.
- Video: https://www.youtube.com/watch?v=aaIJoXlXHZM
- Page: https://guybenary.com/projects/silent-barrage.html

#### MEART – The Semi-Living Artist — Guy Ben-Ary, Phil Gamblen, Ian Sweatman, Douglas Bakkum, Steve Potter (SymbioticA / Potter Lab) (2001)
- Type: Artwork / installation · Access: In vitro · Systems: Cultured neurons, Rat, Robot / body
- Idea: A brain in Atlanta, a drawing hand in Perth: what counts as the artist?
- What: A geographically split 'semi-living artist': its brain was embryonic rat cortex neurons grown on a multi-electrode array in Steve Potter's lab at Georgia Tech in Atlanta, its body a robotic drawing arm in the gallery, and the two talked in real time over the internet. A camera watching the drawing fed back into stimulation of the culture; the work was shown at Eyebeam New York (2003), ACMI Melbourne (2004), the 1st Moscow Biennale (2005) and Zendai MoMA Shanghai (2006).
- How: Closed loop between a 60-electrode MEA culture and pneumatic drawing arms, with camera input setting stimulation patterns.
- Note: The artist dates the project 2001–2007; the Potter Lab dates the collaboration from 2002. Bakkum et al. (Frontiers in Neurorobotics 2007) report that plasticity occurred but the network did not learn to draw shapes.
- Paper: https://doi.org/10.3389/neuro.12.005.2007 (Frontiers in Neurorobotics 1:5 (2007)) doi:10.3389/neuro.12.005.2007
- Video: https://www.youtube.com/watch?v=PM5Ui5KwmXQ
- Page: https://guybenary.com/projects/meart.html

### Neural networks as brains

Art made by looking inside artificial networks the way neuroscience looks inside brains: dreams, features and latent spaces.

#### LeNet-1 — Nick Oh, Alex Park (socius labs) (2026)
- Type: Artwork / installation · Access: In silico · Systems: Vision model
- Idea: Not a sculpture of a neural network: a neural network that happens to be a sculpture.
- What: A 1989 convolutional network, LeNet-1, rebuilt layer for layer as a sculpture of transparent circuit boards and individually addressable LEDs. As it loops through handwritten digits, each digit passes through the structure in slow light and the activations rise and fall as brightness; architecture, layer sizes and order of operations follow the original paper. Shortlisted in the CVPR 2026 Art Gallery.
- How: The original LeNet-1 architecture (28x28 input, four hidden layers, ten outputs) computed in embedded hardware with activations shown as LED brightness.
- Video: https://vimeo.com/1195133272
- Page: https://thecvf-art.com/project.php?year=2026&artist=nick-oh&id=992

#### Paint with Ember (Painting with concepts using diffusion model latents) — Nick Cammarata, Mark Bissell, Nam Nguyen, Max Loeffler, … Daniel Balsam (Goodfire) (2025)
- Type: Tool / method · Access: In silico · Systems: Vision model
- Idea: Paint directly with a model's features instead of describing them in words.
- What: A public image tool that replaces the prompt box with a canvas wired to the internal features of an image model: users paint, drag and erase concepts at locations on a 16x16 grid. It reads SDXL-Turbo's down.2.1 block with a BatchTopK sparse autoencoder (10,240 features, k=10) and groups features into 3-8 'concepts' per image with non-negative matrix factorisation.
- How: SAE on SDXL-Turbo activations (building on Surkov et al.), NMF factors, spatial editing of feature activations during generation.
- Note: A tool rather than an artwork, but the clearest case so far of sparse-autoencoder features used as an artistic medium. No exhibited artwork using SAE features or steering vectors could be verified for this batch.
- Page: https://www.goodfire.com/blog/painting-with-concepts
- Demo: https://paint.goodfire.ai/
- Code: https://github.com/goodfire-ai/sdxl-turbo-interpretability

#### Unsupervised — Machine Hallucinations — MoMA — Refik Anadol Studio (2022)
- Type: Artwork / installation · Access: In silico · Systems: Vision model
- Idea: A museum's collection, turned into a latent space you can watch dreaming.
- What: A large lobby installation at The Museum of Modern Art (19 November 2022 to 29 October 2023) that asks what a machine would dream after seeing MoMA's collection. A StyleGAN2-ADA model was trained on 138,151 items of collection data spanning more than 200 years, and the main 16-minute work moves continuously through its latent space, rendering connections coloured by the density of neighbouring latent coordinates.
- How: StyleGAN2-ADA trained on MoMA collection images, explored with the studio's Latent Space Browser; UMAP for the 'Data Universe' work.
- Note: Spectacular rather than analytic; included for its explicit use of a model's latent space as the work.
- Video: https://vimeo.com/778348607
- Page: https://refikanadol.com/works/unsupervised/

#### Activation Atlas — Shan Carter, Zan Armstrong, Ludwig Schubert, Ian Johnson, Chris Olah (2019)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model
- Idea: A map of a network's visual world you can zoom into like a satellite image.
- What: A zoomable map of what InceptionV1 has learned: about one million activations from ImageNet images are laid out in 2D with UMAP, averaged on a grid, and each cell is drawn with feature visualisation. Browsing it shows how 'fireboat' is assembled from windows, cranes and water, and how a baseball-stitching detector also fires on shark teeth; hand-made patches built from such atlas features could flip the classifier's prediction.
- How: UMAP of ~1M spatial activations, grid-averaged and rendered with feature visualisation, labelled by attribution.
- Note: Text and diagrams CC BY 4.0. Its sequel for language models is the feature work listed under Interpretability.
- Paper: https://distill.pub/2019/activation-atlas/ (Distill) doi:10.23915/distill.00015
- Page: https://distill.pub/2019/activation-atlas/
- Demo: https://distill.pub/2019/activation-atlas/app.html
- Code: https://github.com/distillpub/post--activation-atlas

#### Deep Meditations — Memo Akten (2018)
- Type: Film / moving image · Access: In silico · Systems: Vision model, Speech / audio model
- Idea: Latent space as a place to compose a journey, not to sample at random.
- What: A series of abstract films and installations that treat the latent space of a generative model as a medium for storytelling: instead of random walks, Akten builds precise paths through it. The image model (ProGAN) was trained on hundreds of thousands of CC0 Flickr images tagged with words such as love, pain, faith, grief and joy; the sound model on recordings of chants and prayers from around the world.
- How: Directed trajectories through ProGAN latent space, with a custom audio model (GranNMA); presented at the NeurIPS 2018 creativity workshop.
- Note: The model 'learned what we think they look like', the artist writes: images of inner states as photographed online.
- Video: https://vimeo.com/486087661
- Page: https://memo.tv/projects/2018/deep-meditations/

#### Memories of Passersby I — Mario Klingemann (2018)
- Type: Artwork / installation · Access: In silico · Systems: Vision model
- Idea: A machine that only remembers faces by dreaming new ones.
- What: An installation in which an 'AI brain' housed in a handmade chestnut-wood console drives two 4K screens with an endless stream of new portraits, generated pixel by pixel in real time. It holds no database of images, only GANs trained on thousands of 17th-19th-century portraits; at times the faces melt into abstraction. Sotheby's offered it in its 2019 Contemporary Art Day Auction (estimate GBP 30,000-40,000).
- How: Chained GANs running live on dedicated hardware, with no stored images.
- Note: Generative rather than analytic; included because the work is framed as a self-contained artificial brain. Edition 2 of 3 per Sotheby's.
- Video: https://vimeo.com/298000366
- Page: https://www.sothebys.com/en/auctions/ecatalogue/2019/contemporary-art-day-auction-l19021/lot.109.html

#### Neural Glitch / Mistaken Identity — Mario Klingemann (2018)
- Type: Artwork / installation · Access: In silico · Systems: Vision model
- Idea: Lesion a trained network and watch how it misperceives.
- What: A technique Klingemann began in April 2018: he takes fully trained GANs and randomly alters, deletes or swaps their learned weights, a kind of lesion study on an artificial brain. The damaged models misread their inputs at both texture and meaning level; chained models can 'heal' earlier glitches into what he calls 'Neurealism'. 'Mistaken Identity', three videos of almost two hours each, was shown at the Beyond Festival, ZKM Karlsruhe, in October 2018.
- How: Random edits to the trained weights of chained image-to-image GANs, driven by face-marker input.
- Page: https://quasimondo.com/2018/10/28/neural-glitch/

#### Neural Zoo — Sofia Crespo (2018)
- Type: Artwork / installation · Access: In silico · Systems: Vision model
- Idea: A natural history of what a network learned nature looks like.
- What: An ongoing series (2018-2022) of creatures and plants that look like nature but are not: convolutional networks recombine the textures and forms they have learned from images of real species into speculative specimens. Crespo frames it as a study of creativity as 'recombination of known elements into novel ones'. Shown at, among others, the Deutsches Hygiene-Museum (2021-22) and Ulsan Art Museum (2024).
- How: CNN-based texture and image synthesis from species image datasets.
- Note: Closer to generative art than to network analysis; included as a widely shown example of art built from a network's learned features.
- Page: https://sofiacrespo.com/neural-zoo/

#### Perception Engines — Tom White (dribnet) (2018)
- Type: Artwork / installation · Access: In silico · Systems: Vision model
- Idea: Abstract drawings that machines and people both read as the same thing.
- What: Ten A3 risograph prints 'drawn by neural networks': a drawing system lets image classifiers place abstract ink strokes to maximise their response to one ImageNet category each (cello, cabbage, hammerhead shark, iron, tick, starfish, binoculars, measuring cup, blow dryer, jack-o'-lantern). In White's follow-up paper the drawings were recognised across different architectures, and all students tested matched every drawing to its category.
- How: Constrained stroke-based drawing optimised against an ensemble of ImageNet classifiers, printed as two-colour risographs.
- Note: The paper 'Shared Visual Abstractions' (arXiv:1912.04217, SVRHM workshop 2019, CC0) describes the system and the human test.
- Paper: https://arxiv.org/abs/1912.04217 (arXiv preprint (SVRHM workshop 2019))
- Page: https://drib.net/perception-engines

#### Differentiable Image Parameterizations — Alexander Mordvintsev, Nicola Pezzotti, Ludwig Schubert, Chris Olah (2018)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model
- Idea: Change the canvas, and the same neurons paint in light, glass and sandstone.
- What: A Distill article that turns feature visualisation into an artistic toolkit by changing how the image is parameterised. It shows aligned interpolation between neuron visualisations, style transfer on networks other than VGG, CPPN 'light paintings' at any resolution, semi-transparent patterns, and textures optimised through renders of 3D models; one 3D style-transferred Stanford Bunny was printed in full-colour sandstone.
- How: Optimising neuron or style objectives through alternative parameterisations: Fourier, CPPN, alpha channel and 3D texture via differentiable rendering.
- Note: Text and diagrams CC BY 4.0.
- Paper: https://distill.pub/2018/differentiable-parameterizations/ (Distill) doi:10.23915/distill.00012
- Page: https://distill.pub/2018/differentiable-parameterizations/

#### Adversarially Evolved Hallucinations — Trevor Paglen (2017)
- Type: Artwork / installation · Access: In silico · Systems: Vision model
- Idea: Train a machine on symbols and omens, then ask it what they look like.
- What: Paglen trained classifiers on corpora of 'irrational' things (Freudian dream symbols, omens and portents, American predators, monsters of capitalism) and then had a generator draw images until the classifier accepted them as examples. The resulting 'hallucinations', such as 'Vampire' and 'Comet', have no real-world referent; they show what the trained network takes its categories to look like. Shown in 'A Study of Invisible Images', Metro Pictures, New York, 2017.
- How: A generator and a custom-trained discriminator play thousands to millions of rounds until the generator reliably fools it; outputs printed as dye-sublimation prints.
- Page: https://paglen.studio/2020/04/09/hallucinations/

#### Closed Loop — Jake Elwes (2017)
- Type: Film / moving image · Access: In silico · Systems: Vision model, Multimodal model
- Idea: Two machine perceptions describing each other forever.
- What: A two-channel, 200-minute video of two networks talking: a captioning network (DenseCap, trained on 4.1 million captioned images) describes images that a generator (trained on ImageNet's 14.2 million photographs) makes from the previous caption. The artist gives no textual or visual input; the loop drifts from the logical to the incomprehensible.
- How: Feedback loop between a dense-captioning RNN and a Plug & Play generative network.
- Video: https://vimeo.com/206500912
- Page: https://www.jakeelwes.com/project-closedLoop.html

#### Latent Space — Jake Elwes (2017)
- Type: Film / moving image · Access: In silico · Systems: Vision model
- Idea: Wander the spaces between a network's categories.
- What: A looping video (45 minutes in 2017; a 6-hour iteration with sound in 2021) that travels not between recognisable categories but through the in-between regions of what a network learned from 14.2 million ImageNet photographs, continuously producing new images. Shown at Ars Electronica 2017 and Sculpture in the City, London (2021).
- How: Plug & Play Generative Networks (Nguyen et al. 2016) driven along new paths through latent space.
- Video: https://vimeo.com/219526743
- Page: https://www.jakeelwes.com/project-latentSpace.html

#### Learning to See — Memo Akten (2017)
- Type: Artwork / installation · Access: In silico · Systems: Vision model
- Idea: A network can only see what it has already seen; so can we.
- What: A series in which custom networks watch a live camera feed of everyday objects on a table and try to reconstruct the scene in real time from what they learned in training. Akten uses it to show how prior experience shapes what we 'see'. Shown at Ars Electronica (2017), the Barbican's 'AI: More than Human' (2019) and Taikang Art Museum, Beijing (2024-25).
- How: Image-to-image networks (webcam-pix2pix) trained on one domain and fed live, preprocessed camera input.
- Note: Foundation paper: SIGGRAPH 2019 (per the artist's page). Video: 'Learning to see: Gloomy Sunday' (2017).
- Video: https://vimeo.com/260612034
- Page: https://memo.tv/projects/2017/learning-to-see/
- Code: https://github.com/memo/webcam-pix2pix-tensorflow

#### What Neural Networks See — Gene Kogan (2017)
- Type: Demo · Access: In silico · Systems: Vision model
- Idea: A webcam window into a network's layers.
- What: An open-source app in Google's AI Experiments collection: turn on a webcam and watch, live, how each layer of a convolutional network responds to what the camera sees. It is part of Kogan's openFrameworks toolkit for artists (ml4a-ofx).
- How: Live webcam input through a pretrained CNN, with layer activations displayed in real time (openFrameworks).
- Video: https://www.youtube.com/watch?v=Gu0MkmynWkw
- Page: https://experiments.withgoogle.com/what-neural-nets-see
- Code: https://github.com/ml4a/ml4a-ofx

#### Feature Visualization — Chris Olah, Alexander Mordvintsev, Ludwig Schubert (2017)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model
- Idea: A field guide to the visual vocabulary inside a vision network.
- What: An interactive Distill article on how to make images that show what a neuron, channel or layer of GoogLeNet responds to. It explains the objectives (neuron, channel, layer as in DeepDream, class logits), diversity terms that reveal several facets of one feature, and regularisers (frequency penalties, transformation robustness, learned priors, decorrelated Fourier parameterisation) that turn adversarial noise into legible images. Its appendix visualises every channel of the network.
- How: Activation maximisation with diversity and regularisation, implemented in the open-source Lucid library.
- Note: Not an artwork, but the technique and image language behind much of the art in this sub-field. Text and diagrams CC BY 4.0.
- Paper: https://distill.pub/2017/feature-visualization/ (Distill) doi:10.23915/distill.00007
- Page: https://distill.pub/2017/feature-visualization/
- Code: https://github.com/tensorflow/lucid

#### Neural synthesis — Gene Kogan (2017)
- Type: Film / moving image · Access: In silico · Systems: Vision model
- Idea: Mixing several neurons' wishes on one canvas, frame by frame.
- What: A video made for the machine-learning-for-creativity exhibition at NIPS 2017. It extends DeepDream: each frame starts from the previous one, the pixel gradients of several channels of Google's Inceptionism network are masked and mixed by patterns, and the canvas is distorted as it goes, producing flowing fields of neuron imagery.
- How: Feedback DeepDream with per-channel gradient masks and canvas warping; notebook published in ml4a.
- Note: Kogan credits Mike Tyka's early feedback and zoom experiments as the starting point.
- Video: https://vimeo.com/246047871
- Page: https://genekogan.com/works/neural-synth/
- Code: https://github.com/ml4a/ml4a-guides/blob/master/notebooks/neural-synth.ipynb

#### Machine Learning Porn — Jake Elwes (2016)
- Type: Film / moving image · Access: In silico · Systems: Vision model
- Idea: Ask a censor what it is looking for, and it shows you its fantasies.
- What: A 12-minute looped film of what a censorship network 'imagines'. Elwes took Yahoo's open NSFW classifier, trained to flag explicit images, and reverse-engineered it with a generator network to synthesise the images that most excite it. The results morph between the yonic and the phallic and are not gendered in a binary sense.
- How: Activation maximisation of Yahoo's NSFW CNN through a deep generator network (Nguyen et al. 2016), technique first paired by Gabriel Goh.
- Video: https://vimeo.com/213923669
- Page: https://www.jakeelwes.com/project-MLPorn.html

#### DeepDream: The Art of Neural Networks — Gray Area Foundation for the Arts, Research at Google (curated by Joshua To) (2016)
- Type: Project / programme · Access: In silico · Systems: Vision model
- Idea: The moment network visualisation became an art market.
- What: A benefit auction and exhibition of DeepDream art at Gray Area, San Francisco, on 26-27 February 2016, presented with Research at Google, with a symposium on art and machine learning. Artists included Mike Tyka, Memo Akten, Mario Klingemann, JT Nimoy, Samim Winiger, Jessica Brillhart, Alexander Mordvintsev and Ross Goodwin. Gray Area reported that the auction raised almost $98,000 for the foundation.
- How: Group exhibition and live auction of prints made with DeepDream and related neural-network visualisation code.
- Note: Often described as the first exhibition of neural-network art. Image: a work by Mike Tyka, from Gray Area's event page.
- Page: https://grayarea.org/event/deepdream-the-art-of-neural-networks/

#### All watched over by machines of loving grace: Deepdream edition — Memo Akten (2015)
- Type: Artwork / installation · Access: In silico · Systems: Vision model
- Idea: A surveillance building, seen from 'the cloud' by a machine that hallucinates.
- What: A 1800 x 1000 mm print: a Google Maps satellite view of GCHQ in Cheltenham run through Google's DeepDream code until the network's hallucinations cover the surveillance agency's headquarters. Akten made it for the 2016 Gray Area DeepDream auction, where it sold for $8,000, the highest price of the night (per the artist's page).
- How: DeepDream (GoogLeNet, file names reference layer inception_4b) applied to a satellite image, printed at large scale.
- Page: https://memo.tv/projects/2015/all-watched-over-by-machines-of-loving-grace-deepdream-edition/

#### Just before DeepDream: 1000 classes; Sunset; Father Cat (early DeepDream images) — Alexander Mordvintsev (2015)
- Type: Artwork / installation · Access: In silico · Systems: Vision model
- Idea: The first DeepDreams were a researcher poking at a network's middle layers at night.
- What: Mordvintsev's own first images from the months that led to DeepDream, shown by Kate Vass Galerie for the method's 10th anniversary. From January 2015 he experimented with AlexNet ('Just before DeepDream: 1000 classes'); on the night of 18 May 2015 he stopped the network partway and manipulated its middle layers, producing works such as 'Sunset' and 'Father Cat' (May 2015).
- How: An image classifier (AlexNet) run partway, with mid-layer activations amplified back into the image.
- Note: Dates and titles are as listed by the gallery; the gallery page does not give media or edition sizes.
- Page: https://www.katevassgalerie.com/blog/deepdream-by-alexander-mordvintsev

#### Inceptionism: Going Deeper into Neural Networks — Alexander Mordvintsev, Christopher Olah, Mike Tyka (2015)
- Type: Project / programme · Access: In silico · Systems: Vision model
- Idea: Ask a network to show you more of what it already sees, and it starts to dream.
- What: The Google Research post that introduced the images later called DeepDream. A photo is fed into an image classifier (GoogLeNet), a layer is chosen, and the image is changed to amplify whatever that layer detects. Repeated in a feedback loop, faint resemblances grow into birds, pagodas and animals. Lower layers give strokes and ornaments; higher layers give whole objects. Starting from noise, the network produces its own 'dreams'.
- How: Gradient ascent on the input image to amplify a chosen GoogLeNet layer, iterated with zoom in a feedback loop.
- Note: The founding image of this sub-field. The post also shows how visualisation reveals training flaws: the network's 'dumbbells' come with arms attached. Images in the post are CC BY 4.0 (Google), except those based on MIT Places.
- Page: https://research.google/blog/inceptionism-going-deeper-into-neural-networks/

### Connectomes & neuroimaging as art

Wiring diagrams, cell labelling and brain scans turned into images, prints and films.

#### Living Connectome — Refik Anadol, with the Allen Institute (MICrONS) (2026)
- Type: Artwork / installation · Systems: Mouse
- Idea: A painting that changes every time scientists fix a neuron.
- What: The first work from Refik Anadol's residency at the Allen Institute, previewed in Seattle on 8 December 2026. It is built from MICrONS, the map of a cubic millimetre of mouse visual cortex tracing about 200,000 cells and more than 500 million synapses; because researchers are still proofreading the AI-traced map, the piece redraws itself each time the map is corrected and is 'finished when the map is'.
- How: Generative visualisation driven directly by the live, continuously proofread MICrONS connectome data.
- Note: Only a preview so far; a version is planned for Anadol's DATALAND and an Allen Institute art–science event in mid-2027 (reported by GeekWire).
- Video: https://www.youtube.com/watch?v=GCdpUTbLHsM
- Page: https://www.geekwire.com/2026/ai-artist-refik-anadol-turns-allen-institute-brain-map-into-a-living-painting-that-grows-with-research/

#### Self Reflected — Greg Dunn, Brian Edwards (with John Pyles, Carnegie Mellon University) (2016)
- Type: Artwork / installation · Access: Non-invasive · Systems: Human, Brain model
- Idea: The brain looking at a picture of itself, lit up as it would fire.
- What: A reflective microetching in gold, 122 × 88 inches at full size, in which moving light animates the circuit dynamics of half a million neurons in an oblique sagittal slice of the human brain over 500 microseconds of simulated 'brain time'. Made 2014–2016 with NSF funding, it combines hand drawing, region-by-region data from the literature, an algorithmic simulation of neural circuitry, and white-matter tractography from diffusion spectrum imaging of CMU scientist John Pyles's own brain; the prototype is on permanent display at the Franklin Institute, Philadelphia.
- How: Photolithographic gold microetching whose millions of micro-mirrors encode simulated neural activity, informed by DSI tractography and the regional neuroscience literature.
- Note: Neural activity is simulated and stylised for the artwork, not recorded; some structures were moved in or out of the plane for clarity.
- Video: https://vimeo.com/210205037
- Page: https://www.gregadunn.com/self-reflected/

#### Brainbow Hippocampus — Greg Dunn, Brian Edwards (2014)
- Type: Artwork / installation · Systems: Mouse
- Idea: Brainbow done with angles of light instead of fluorescent proteins.
- What: A 22K gold microetching (24 × 32 inches, edition of 10) of the rodent hippocampus showing the trisynaptic loop from the perforant path through the dentate gyrus to CA3 and CA1. It translates the Brainbow labelling technique into light: each neuron catches light from a specific angle, so coloured lamps give every cell its own hue, and the colours change with the viewer's position just as Brainbow colours differ from mouse to mouse.
- How: Hand-designed reflective microetching in which each neuron's micro-grooves face a different direction, lit by independently dimmable white and coloured lights.
- Page: https://www.gregadunn.com/microetchings/brainbow-hippocampus/

#### Transgenic strategies for combinatorial expression of fluorescent proteins in the nervous system — Jean Livet, Tamily A. Weissman, Hyuno Kang, Ryan W. Draft, … Jeff W. Lichtman (2007)
- Type: Paper · Status: Peer-reviewed · Systems: Mouse
- Idea: Give every neuron its own colour, and the connectome becomes a painting.
- What: The Brainbow paper: transgenic mice in which Cre recombination mixes red, yellow and cyan fluorescent proteins so that individual neurons take on one of many distinct colours, making it possible to trace them through dense tissue. Its images became some of the best-known pictures in neuroscience; a Brainbow image of the hippocampus and cortex by co-author Tamily Weissman won first place in an international competition in 2006 and is in the permanent art collection of the Barcelona Science Museum.
- How: Cre/lox-based stochastic expression of several fluorescent proteins in transgenic mice, imaged by confocal microscopy.
- Note: A science paper, listed here for its imagery; the paper is not open access, so the card uses an openly licensed Brainbow image from Lichtman and Sanes (2008).
- Paper: https://doi.org/10.1038/nature06293 (Nature 450 (2007)) doi:10.1038/nature06293
- Page: https://www.lclark.edu/live/news/20162-tamily-weissmanunni-and-the-amazing-technicolor

### Art by BCI users

Paintings, music and writing made by people who create through a brain–computer interface.

#### Audrey Crews: art made with Neuralink Telepathy — Audrey Crews (2026)
- Type: Artwork / installation · Access: Invasive · Systems: Human
- Idea: 'My mind feels a little free': an implant used for art, not only for tasks.
- What: Audrey Crews, the first woman in Neuralink's trials, had not directly controlled a computer for nearly two decades after a spinal cord injury; with the Telepathy implant she taught herself to make intricate abstract digital art by moving a cursor with her mind. Neuralink's 'Two Years of Telepathy' update (28 January 2026) presents her work and her plan to open a physical gallery, and she sells prints through her own NeuraArt Studio.
- How: Neuralink implant (Telepathy) decoding intended cursor movement, used in digital painting software at home.
- Note: Company-reported and artist-reported; no peer-reviewed description of her use. Video: Neuralink's 'Neuralnauts | Audrey'.
- Video: https://www.youtube.com/watch?v=R03-DWvWmAY
- Page: https://neuralink.com/updates/two-years-of-telepathy/

#### Wirehead — Siggy (with Galen Buckwalter); BCI software by Sean Darcy (2026)
- Type: Music / sound work · Access: Invasive · Systems: Human
- Idea: Single neurons become notes in a punk song.
- What: The title track of the 2026 album by the Los Angeles punk band Siggy uses sound that band member Galen Buckwalter, a 69-year-old research psychologist who is quadriplegic, generated with brain implants in a Caltech BCI study. He has six Blackrock Neurotech arrays (64 channels each, 384 in total); software by Caltech graduate student Sean Darcy assigns a tone to individual neurons, whose pitch rises when Buckwalter activates the neuron and falls when he suppresses it.
- How: Firing rates of individual neurons from six intracortical arrays mapped to pitch; tones sound above a threshold, with Darcy adjusting parameters live.
- Note: Reported by VICE (3 April 2026) and others from a Wired interview; not a peer-reviewed result. Buckwalter can currently produce two tones at once, and channels drift so the system is recalibrated each session.
- Video: https://www.youtube.com/watch?v=T6E5hAdhgUQ
- Page: https://www.vice.com/en/article/a-quadriplegic-punk-rocker-got-brain-implants-that-let-him-make-music-well-have-a-complete-dj-booth-coming-out-of-my-head/

#### Tesseract Mindflow: Synthaesthetic Robotic Painting via Shared Autonomy to Restore Creative Agency for Diverse Abilities — Justin Baird, Jackie Tan, Richard Savery (2026)
- Type: Artwork / installation · Status: Preprint · Access: Non-invasive · Systems: Human, Robot / body
- Idea: When the body cannot perform, let small signals steer a robot that paints with you.
- What: A robotic painting system for people with severe motor impairments, shown in use by a participant with ALS. A consumer Muse 2 headband supplies four EEG channels plus jaw clench, eye blink and head movement, and these signals modulate a robot arm that paints under shared autonomy with generative AI. It continues the artists' earlier work, in which a live violin performance drove the robot's brush.
- How: Muse 2 signals mapped to painting parameters; the robot handles the low-level motion.
- Note: The authors say plainly that this is not high-bandwidth decoding of intent: jaw, blink and motion signals do part of the work.
- Paper: https://arxiv.org/abs/2612.31897 (arXiv preprint)
- Page: https://arxiv.org/abs/2612.31897

#### The BCI Exhibit — AAAS and Blackrock Neurotech; artists Nathan Copeland, James Johnson and others (2023)
- Type: Artwork / installation · Access: Invasive · Systems: Human
- Idea: A gallery wall where every picture was drawn by an implant user's motor cortex.
- What: Billed as the first art exhibition of works made with brain–computer interfaces, at AAAS headquarters in Washington, D.C., from 14 April to 15 November 2023 (preview 13 April). People with paralysis who use implanted Blackrock 'thought-to-cursor' BCIs, among them Nathan Copeland and James Johnson, made digital art in software such as Photoshop and MS Paint; the show also displayed the implants and a history of neurotechnology, alongside micro-etchings by neuroscientist-artist Greg Dunn.
- How: Implanted intracortical BCIs decoding cursor control, used with ordinary drawing software; exhibition with devices and educational panels.
- Note: Organised by a BCI company; 'first' is the organisers' claim. The video is Blackrock's film of James Johnson making a picture in Photoshop.
- Video: https://www.youtube.com/watch?v=eW0jn7jAe1w
- Page: https://www.aaas.org/news/creating-art-thought-alone-first-bci-generated-art-exhibit-opens-washington-dc

#### Using BCI to Draw a Cat! — Nathan Copeland (2021)
- Type: Artwork / installation · Access: Invasive · Systems: Human
- Idea: A research implant, used off-hours to draw a cat and sell it.
- What: A video posted by Nathan Copeland on 23 March 2021 showing him drawing a cat with his brain implants; he called it the first cat drawn with a BCI and planned to sell it as an NFT. Copeland, paralysed from the chest down after a 2004 car accident, had then been in a University of Pittsburgh intracortical BCI study for six years; Blackrock Neurotech describes him as having made and sold NFTs, including this cat drawn entirely by thought.
- How: Intracortical arrays (Blackrock) decoding intended cursor movement, used to draw in a painting program.
- Note: Self-reported by the artist; the 'first' claim is his. His work was later shown in the AAAS/Blackrock BCI Exhibit (2023).
- Video: https://www.youtube.com/watch?v=7Ktu1Yfxp0U
- Page: https://blackrockneurotech.com/insights/nathan-copeland-bci-pioneer/

#### Music of Today: Performing with the Brain — Thomas Deuel, Juan Pampin, Richard Karpen (directors); Jeremy Best, Jonathan Sari (Encephalophone); Allan Loucks (composer) (2019)
- Type: Performance / concert · Access: Non-invasive · Systems: Human
- Idea: Paralysed players join a jazz band on a brain instrument.
- What: A concert on 19 April 2019 at Meany Hall Studio Theatre, University of Washington, in which Jeremy Best and Jonathan Sari, two quadriplegic participants in the Encephalophone clinical trial, improvised hands-free with EEG alongside a jazz quartet. Allan Loucks wrote pieces for the setup, including 'Jeremy's Changes' (after Mingus's 'Sue's Changes'), 'Motor Neuron' and 'Epilogue', a Disklavier duet for the two Encephalophone players, and the evening ended with an open improvisation on 'So What'.
- How: Encephalophone (EEG alpha/mu control of notes) played live with a professional ensemble; new compositions written for it.
- Note: Hosted by DXARTS' Art + Brain Lab with the Swedish Neuroscience Institute, funded by an NEA Creativity Connects grant. See deuel-2017-encephalophone for the instrument.
- Page: https://music.washington.edu/events/2019-04-20/music-today-performing-brain

#### Brain Paintings by Heide Pfützner — Heide Pfützner (2012)
- Type: Artwork / installation · Access: Non-invasive · Systems: Human
- Idea: 'Brain Painting is like Sunday breakfast for the soul.'
- What: Heide Pfützner, a retired teacher and painter born in 1939 and diagnosed with ALS in 2007, began making brain paintings with the University of Würzburg in January 2012 and went on painting independently at home with the P300 Brain Painting system. Her work was shown at the 'Psychologie und Gehirn' congress in Würzburg (May–June 2013), in a solo show in Easdale, Scotland (July 2013), and in Germany's first Brain Painting exhibition at the FORUM in Würzburg (3 July–31 December 2014).
- How: Home-installed P300 Brain Painting (EEG cap, amplifier, two screens) from the BackHome project, used weekly without researchers present.
- Note: Facts from the artist's CV and the exhibition notice on the Würzburg chair's site. The image is the poster of the 2014 FORUM exhibition, itself a brain painting.
- Page: https://www.psychologie.uni-wuerzburg.de/int/seite-2

#### Pingo ergo sum — Adi Hösle (2012)
- Type: Artwork / installation · Access: Non-invasive · Systems: Human
- Idea: I paint, therefore I am: brain painting shown as art, not therapy.
- What: An exhibition of brain paintings ('The Picture Emerges from the Brain') in Deep Space at the Ars Electronica Center, Linz, from 6 April to 27 May 2012. At the opening a woman with locked-in syndrome painted live from the Kunsthalle Rostock while Hösle made a brain painting on site; the show also presented time-lapse videos by painters Erwin Wurm, Franz West and Christian Stock, and visitors could try the BCI themselves.
- How: P300 EEG brain painting system; live painting streamed from Rostock, time-lapse videos and a visitor station.
- Note: Hösle, trained as an intensive-care nurse and then as an artist, developed brain painting from BCI software for locked-in patients, together with Andrea Kübler's group (see kubler-2010-brain-painting).
- Video: https://www.youtube.com/watch?v=D61ewavGWL8
- Page: https://ars.electronica.art/mediaservice/en/2012/04/03/exhibition-opening-pingo-ergo-sum/

#### Brain Painting — Andrea Kübler, Adi Hösle, Jana I. Münßinger et al. (2010)
- Type: Project / programme · Access: Non-invasive · Systems: Human
- Idea: A spelling BCI turned into a paintbox, for painters who can no longer move.
- What: A P300 brain–computer interface for painting, started in the mid-2000s by Andrea Kübler's group with artist Adi Hösle: colours, shapes and brushes flash in rows and columns of a matrix, and the brain's P300 response to the chosen item 'prints' it onto a second, digital canvas. In the first evaluation three ALS patients and 20 healthy volunteers tested it, two patients reaching above 89% accuracy. Since 2012 the EU project BackHome has adapted it for independent use at home, where two locked-in artists with ALS paint weekly.
- How: Non-invasive EEG cap; P300 oddball responses to a flashing matrix of painting tools; evaluated with ALS patients (n=3) and healthy participants (n=20).
- Note: Key papers: Münßinger et al. 2010 (Frontiers in Neuroscience, first evaluation), Zickler et al. 2013 (usability), Holz, Botrel & Kübler 2013 (long-term home use). The image is the P300 painting matrix from the Würzburg project page; the 2010 paper's figures are not openly licensed.
- Paper: https://doi.org/10.3389/fnins.2010.00182 (Frontiers in Neuroscience 4:182) doi:10.3389/fnins.2010.00182
- Page: https://www.psychologie.uni-wuerzburg.de/int/projekte/brain-painting/

## Machine Neuroaesthetics

Using the neural representations of generative models to find new works: discovering the concepts a music or image model has learned, many with no human name, steering generation through them, mapping and walking latent spaces, open-ended search for the novel, generation guided by models of the brain, and the taste of machines themselves.

### Discovering concepts in generative models

Dictionary learning, sparse autoencoders and dissection that reveal what music, image and video generators represent inside.

#### Interpretable Motion-Attentive Maps: Spatio-Temporally Localizing Concepts in Video Diffusion Transformers — Youngjun Jun, Seil Kang, Woojung Han, Seong Jae Hwang (2026)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model
- Idea: Find where 'running' lives inside a video generator, frame by frame.
- What: Studies how video diffusion transformers turn motion words into moving images. GramCol produces per-frame saliency maps for any text concept, and a motion-feature selection algorithm yields an Interpretable Motion-Attentive Map (IMAP) that localises when and where an object moves, with no gradients or parameter updates; it performs well on motion localisation and zero-shot video semantic segmentation.
- How: Query–key matching to a text-surrogate token, Gram-matrix-based saliency (GramCol) and selection of motion-sensitive attention features in video DiTs.
- Note: CVPR 2026. Localises concepts in a video generator but does not steer them.
- Paper: https://arxiv.org/abs/2603.02919 (CVPR 2026)
- Page: https://arxiv.org/abs/2603.02919

#### Interpreting and Steering a Text-to-Speech Language Model with Sparse Autoencoders — Nikita Koriagin, Georgii Aparin, Nikita Balagansky, Daniil Gavrilov (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Speech / audio model, Language model
- Idea: A voice model has a 'laughter' feature; turn it up and the voice laughs.
- What: BatchTopK sparse autoencoders are trained on the language-model backbone of the CosyVoice3 text-to-speech system, and a modality-aware auto-interpretation pipeline labels each feature by where it fires: in the text prefix, in 1-second speech clips, or both. Features span phonemes, laughter, accent prompts and speaker gender, and steering them is causal: laughter probability rises from 0.02 to 0.79, perceived speaker gender flips, and speech rate changes while the spoken content stays intact.
- How: BatchTopK SAEs on CosyVoice3's LM residual stream, modality-aware auto-interp, and SAE-latent steering evaluated on generated speech.
- Paper: https://arxiv.org/abs/2606.10029 (arXiv preprint)
- Page: https://arxiv.org/abs/2606.10029

#### DifFRACT: Diffusion Feature Reconstruction and Attribution for Circuit Tracing — Artyom Mazur, Nina Konovalova, Aibek Alanov (2026)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model
- Idea: Trace the wiring of an image generator, not just its parts, and fix its habits by pulling the right wires.
- What: Extends transcoder-based circuit tracing from language models to the multimodal diffusion transformer FLUX.1[schnell], training timestep-conditioned transcoders for the MLP sublayers of its double-stream blocks; they match or slightly beat sparse autoencoders on the sparsity–faithfulness trade-off. Attribution graphs over interpretable features recover the shift from prompt-driven to image-driven computation across denoising steps and explain systematic generation errors; features chosen from the graph fix a colour prior more often than the target feature alone.
- How: Timestep-conditioned transcoders replacing FLUX MLPs, linearised attribution graphs, and graph-guided feature interventions.
- Note: NeurIPS 2026 (per arXiv comment). FLUX.1[dev] reproduces the results and SD3.5-medium reproduces them in direction. Card uses the repository image.
- Paper: https://arxiv.org/abs/2606.15796 (NeurIPS 2026)
- Page: https://github.com/Artalmaz31/DifFRACT
- Code: https://github.com/Artalmaz31/DifFRACT

#### Dual-Contrastive Sparse Autoencoders Reveal Features of Musical Interpretation — Jan Chen, Manuel Cherep, Pattie Maes, Nikhil Singh (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Speech / audio model
- Idea: Music generators hold a separable code for interpretation, and it can be steered.
- What: What belongs to a piece of music and what to its performance? A dual-contrastive sparse autoencoder splits the activity of a frozen music generator into a work-identity part and a performance-variation part. It was trained on jazz standards, classical works and pop covers, with MusicGen and Magenta RealTime 2. The variation part predicts performer labels without being told who plays, and steering single features shifts the generated music in ways listeners rated as fitting the features' descriptions better than alternatives.
- How: Two-branch sparse autoencoder on the residual stream, trained with coarse work-level metadata; probes, a feature gallery and listening tests.
- Note: The authors caution that performer labels are entangled with instrumentation, venue and production.
- Paper: https://arxiv.org/abs/2612.41246 (arXiv preprint)
- Page: https://arxiv.org/abs/2612.41246

#### SliderSpace: Decomposing the Visual Capabilities of Diffusion Models — Rohit Gandikota, Zongze Wu, Richard Zhang, David Bau, … et al. (2025)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model
- Idea: Don't tell the model which slider you want; let it show you all the sliders hidden behind one word.
- What: From a single text prompt, SliderSpace automatically discovers many interpretable and diverse directions in a diffusion model's capabilities, each trained as a low-rank adaptor that can be composed with the others. It is shown on concept decomposition, artistic style exploration and diversity enhancement, and user studies find its variations more diverse and useful than baselines.
- How: Sample many images for a prompt, find principal directions of their CLIP-space variation, and train one LoRA slider per direction.
- Paper: https://arxiv.org/abs/2502.01639 (ICCV 2025)
- Page: https://sliderspace.baulab.info/

#### ConceptAttention: Diffusion Transformers Learn Highly Interpretable Features — Alec Helbling, Tuna Han Salih Meral, Ben Hoover, Pinar Yanardag, … et al. (2025)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model
- Idea: An image generator already knows where every concept is in its picture; ask its attention layers.
- What: ConceptAttention reuses the attention parameters of multi-modal diffusion transformers such as Flux to produce contextual concept embeddings and sharp saliency maps that show where any textual concept sits in an image, without extra training. Linear projections in the attention output space give much sharper maps than cross-attention, outperform 15 other zero-shot interpretability methods on ImageNet-Segmentation, and carry over to video generation models such as CogVideoX.
- How: Concept tokens passed through DiT attention layers alongside image tokens; saliency from projections in the attention output space.
- Note: Oral at ICML 2025; locates concepts but does not steer them.
- Paper: https://arxiv.org/abs/2502.04320 (ICML 2025)
- Page: https://arxiv.org/abs/2502.04320

#### Emergence and Evolution of Interpretable Concepts in Diffusion Models — Berk Tinaz, Zalan Fabian, Mahdi Soltanolkotabi (2025)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model
- Idea: The picture is decided before it is visible: composition first, style next, texture last.
- What: Sparse autoencoders trained on a popular text-to-image diffusion model uncover many human-interpretable concepts, and the spatial layout of activated concepts predicts the final scene composition before the first reverse-diffusion step is complete. Interventions show a timeline: composition can be controlled in early stages, is fixed by the middle stages where style can still be changed, and in the final stages only fine texture responds.
- How: SAEs on diffusion-model activations across timesteps, concept-map prediction of layout, and timestep-specific interventions.
- Note: NeurIPS 2025 (per the arXiv comment). No openly licensed image or project page found; card is typographic.
- Paper: https://arxiv.org/abs/2504.15473 (NeurIPS 2025)
- Page: https://arxiv.org/abs/2504.15473

#### Discovering and Steering Interpretable Concepts in Large Generative Music Models — Nikhil Singh, Manuel Cherep, Pattie Maes (2025)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Speech / audio model
- Idea: A music model has learned a theory of music; read it out feature by feature, including the concepts nobody has named yet.
- What: Sparse autoencoders are trained on the residual stream of MusicGen, an autoregressive transformer music generator, and the thousands of features they extract are named and scored by automated labelling and validation pipelines. The features include familiar musical concepts and coherent but uncodified patterns that have no clear counterpart in music theory or language. The project page plays 23 hand-labelled concepts (from 'Bb4 Pedal Tone' and 'Baroque Harpsichord' to 'Hardstyle', 'Ska' and 'Taiko'), and an interactive dashboard lists automatically labelled ones; the paper also shows that features can be turned up to steer what the model generates.
- How: Top-k sparse autoencoders on MusicGen residual-stream activations, multimodal-LLM and audio-classifier labelling, then activation steering with selected features.
- Note: The model case for this field: discovery first, then steering. The paper frames uncodified features as a new lens on theories of human-made media. Code: PapayaResearch/musicdiscovery.
- Paper: https://arxiv.org/abs/2505.18186 (ICLR 2026)
- Video: https://musicdiscovery.media.mit.edu/landing-assets/steering/steering_1-steered.mp4
- Page: https://musicdiscovery.media.mit.edu/
- Demo: https://musicdiscovery.media.mit.edu/dashboard
- Code: https://github.com/PapayaResearch/musicdiscovery

#### Interpreting Large Text-to-Image Diffusion Models with Dictionary Learning — Stepan Shabalin, Ayush Panda, Dmitrii Kharlapenko, Abdur Raheem Ali, … Arthur Conmy (2025)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model
- Idea: The SAE toolkit from language models scales to a frontier image generator.
- What: Applies sparse autoencoders and Inference-Time Decomposition of Activations (ITDA) to the residual stream of Flux 1, a large text-to-image diffusion transformer, and introduces a visual automated-interpretation pipeline. SAEs reconstruct the embeddings accurately and beat MLP neurons on interpretability, SAE features can steer image generation through activation addition, and ITDA reaches comparable interpretability.
- How: SAEs and ITDA on Flux 1 residual-stream embeddings, automated visual interpretation and activation-addition steering.
- Note: Workshop paper (Mechanistic Interpretability for Vision, CVPR 2025). No openly licensed image or project page found; card is typographic.
- Paper: https://arxiv.org/abs/2505.24360 (Mechanistic Interpretability for Vision workshop, CVPR 2025)
- Page: https://arxiv.org/abs/2505.24360

#### Attention of a Kiss: Generative Video Attention Maps as Explainable and Creative Material — Adam Cole, Mick Grierson (2025)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model
- Idea: The model's attention, not its output, becomes the artwork.
- What: An artistic and technical study that extracts and visualises cross-attention maps from the open-source Wan text-to-video diffusion transformer, inspired by early video artists who manipulated analogue video signals. Through exploratory probes and artistic case studies it treats the attention maps both as an analytical window on how the model handles space and time and as raw material for new work.
- How: Per-token, per-step, per-layer and per-head cross-attention extraction from Wan, rendered as video and used in artistic case studies.
- Note: Workshop paper at XAIxArts 2025 (ACM Creativity & Cognition), expanded as a book-chapter draft for 'Explainable AI for the Arts'. Not openly licensed; no project page found, so the card is typographic.
- Paper: https://arxiv.org/abs/2509.05323 (XAIxArts workshop, ACM Creativity & Cognition 2025)
- Page: https://arxiv.org/abs/2509.05323

#### Learning Interpretable Features in Audio Latent Spaces via Sparse Autoencoders — Nathan Paek, Yongyi Zang, Qihui Yang, Randal Leistikow (2025)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Speech / audio model
- Idea: Watch pitch and timbre come into being inside a music generator, step by step.
- What: Sparse autoencoders are trained on the latents of audio autoencoders (the continuous DiffRhythm VAE and the discrete EnCodec and WavTokenizer), and linear maps link SAE features to discretised pitch, amplitude and timbre. This allows controlled manipulation of sound and an analysis of DiffRhythm, a text-to-music model, showing how pitch, timbre and loudness emerge over the course of generation.
- How: SAEs on audio-codec latents, linear probes to acoustic attributes, control vectors, and probe traces through DiffRhythm generation.
- Note: NeurIPS 2025 Mechanistic Interpretability Workshop.
- Paper: https://arxiv.org/abs/2510.23802 (NeurIPS 2025 Mechanistic Interpretability Workshop)
- Page: https://arxiv.org/abs/2510.23802

#### The Hidden Language of Diffusion Models — Hila Chefer, Oran Lang, Mor Geva, Volodymyr Polosukhin, … et al. (2024)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model
- Idea: Ask the model what 'a nurse' or 'a snail' is made of, and its answer is a recipe of other words and styles.
- What: Conceptor explains how Stable Diffusion represents a textual concept by decomposing it into a small set of human-interpretable textual elements, each tied to its visual effect on the generated images. The decompositions reveal non-trivial structure: visual connections between concepts that go beyond their meaning, concepts built from mixtures of exemplars, biases and well-known artistic styles, and concepts that fuse several meanings at once.
- How: Learn a sparse weighted combination of vocabulary token embeddings that reconstructs the images the model generates for a concept.
- Paper: https://arxiv.org/abs/2306.00966 (ICLR 2024)
- Page: https://hila-chefer.github.io/Conceptor/

#### NoiseCLR: A Contrastive Learning Approach for Unsupervised Discovery of Interpretable Directions in Diffusion Models — Yusuf Dalva, Pinar Yanardag (2024)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model
- Idea: Find the edits a model can make before anyone has words for them.
- What: NoiseCLR discovers editing directions in Stable Diffusion without text prompts, labels or fine-tuning: from a small set of unlabelled images of one domain (faces, cats, cars, paintings), a contrastive objective pulls similar edits together and pushes different ones apart. The directions can be combined within a domain or across domains in one image without interfering, which the authors argue matters for art, fashion or medicine, where good prompts are hard to write.
- How: Contrastive learning of latent directions in the noise-prediction space of a frozen text-to-image diffusion model.
- Paper: https://arxiv.org/abs/2312.05390 (CVPR 2024)
- Video: https://www.youtube.com/watch?v=RA2KzZ25F5I
- Page: https://noiseclr.github.io/

#### One-Step is Enough: Sparse Autoencoders for Text-to-Image Diffusion Models — Viacheslav Surkov, Chris Wendler, Antonio Mari, Mikhail Terekhov, … David Bau (2024)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model
- Idea: Turn single features of an image model on and off and watch the picture change while it is being made.
- What: Sparse autoencoders trained on the updates of transformer blocks in SDXL Turbo's 1-step denoising U-Net learn interpretable features that causally change the image, and they generalise to 4-step SDXL Turbo and even to the multi-step SDXL base model without retraining. The authors build RIEBench, an image-editing benchmark in which edits are made by turning individual SAE features on and off during generation, and find that different blocks specialise, for example in composition versus style.
- How: Top-k SAEs on four transformer blocks of SDXL Turbo, feature-level interventions and the RIEBench editing benchmark.
- Note: Presented at NeurIPS 2025 (slides on neurips.cc); the later versions extend the SAEs to Flux-schnell and Flux-dev. Interactive demo code: surkovv/sdxl-unbox.
- Paper: https://arxiv.org/abs/2410.22366 (NeurIPS 2025)
- Page: https://github.com/surkovv/sdxl-unbox
- Code: https://github.com/surkovv/sdxl-unbox

#### Diffusion Models already have a Semantic Latent Space — Mingi Kwon, Jaeseok Jeong, Youngjung Uh (2023)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model
- Idea: Diffusion models were thought to lack a GAN-like latent space; it was hiding in the U-Net bottleneck.
- What: The asymmetric reverse process (Asyrp) finds a semantic latent space, named h-space, in the bottleneck of frozen pretrained diffusion models. h-space is homogeneous, linear, robust and consistent across timesteps, so one direction edits many images; the method works across DDPM++, iDDPM and ADM on CelebA-HQ, AFHQ-dog, LSUN-church, LSUN-bedroom and MetFaces.
- How: Shift only the predicted x0 path through the U-Net's deepest features (h-space) during part of the reverse process, with editing and quality-boosting intervals chosen by measured criteria.
- Note: The arXiv licence is CC BY-NC-ND 4.0; the card uses the authors' project-page image instead of a paper figure.
- Paper: https://arxiv.org/abs/2210.10960 (ICLR 2023)
- Page: https://kwonminki.github.io/Asyrp/

#### Unsupervised Compositional Concepts Discovery with Text-to-Image Generative Models — Nan Liu, Yilun Du, Shuang Li, Joshua B. Tenenbaum, Antonio Torralba (2023)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model
- Idea: Run text-to-image in reverse: from a pile of paintings, recover the 'words' of their styles and remix them.
- What: Given a collection of images, the method discovers the generative concepts that make them up, without labels, using a text-to-image diffusion model: it separates art styles in paintings, objects and lighting in kitchen scenes, and image classes in ImageNet. The discovered concepts can be recombined to generate new artistic and hybrid images and also serve as representations for classification.
- How: Learn a set of concept embeddings whose composition, through a frozen diffusion model, reconstructs each image in the collection.
- Paper: https://arxiv.org/abs/2306.05357 (ICCV 2023)
- Page: https://energy-based-model.github.io/unsupervised-concept-discovery/

#### StyleSpace Analysis: Disentangled Controls for StyleGAN Image Generation — Zongze Wu, Dani Lischinski, Eli Shechtman (2021)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model
- Idea: Sometimes a single channel is the concept: one number for 'smile', one for 'hair'.
- What: The space of channel-wise style parameters in StyleGAN2, StyleSpace, turns out to be much more disentangled than the latent spaces used before. The authors discover a large collection of single style channels, each controlling a distinct, localised visual attribute, and give a simple way to find the channel for a given attribute from a classifier or a few example images; they introduce an Attribute Dependency metric to show the edits are cleaner.
- How: Channel-wise analysis of StyleGAN2 style parameters with gradient maps and classifier- or exemplar-based channel selection.
- Paper: https://arxiv.org/abs/2011.12799 (CVPR 2021)
- Video: https://www.youtube.com/watch?v=U7qRotRGr1w
- Page: https://github.com/betterze/StyleSpace
- Code: https://github.com/betterze/StyleSpace

#### Codified audio language modeling learns useful representations for music information retrieval — Rodrigo Castellon, Chris Donahue, Percy Liang (2021)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Speech / audio model
- Idea: A model trained only to continue songs already knows keys, genres and moods.
- What: Probes the internal representations of Jukebox, a music generator with a language model trained on codified audio from 1M songs, by training shallow models on them for music information retrieval tasks. Compared with representations from models pre-trained on tagging, Jukebox features give 30% stronger performance on average across tagging, genre classification, emotion recognition and key detection, and are much stronger for key detection.
- How: Linear and shallow probes on Jukebox activations for four MIR tasks, compared with tagging-pretrained baselines.
- Note: Probing rather than discovery or steering: background showing that generative music models carry rich musical knowledge.
- Paper: https://arxiv.org/abs/2107.05677 (ISMIR 2021)
- Page: https://arxiv.org/abs/2107.05677
- Code: https://github.com/p-lambda/jukemir

#### GANSpace: Discovering Interpretable GAN Controls — Erik Härkönen, Aaron Hertzmann, Jaakko Lehtinen, Sylvain Paris (2020)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model
- Idea: Let PCA tell you which knobs a generator already has.
- What: Principal component analysis applied to a GAN's latent space or feature space finds important directions without supervision, and perturbing layers along them gives a large number of interpretable controls such as viewpoint, ageing, lighting and time of day. The method works on StyleGAN, StyleGAN2 and BigGAN, and shows that BigGAN can be controlled layer by layer in a StyleGAN-like way.
- How: PCA on sampled latent or intermediate features, then layer-wise edits along the principal directions.
- Paper: https://arxiv.org/abs/2004.02546 (NeurIPS 2020)
- Video: https://www.youtube.com/watch?v=jdTICDa_eAI
- Page: https://github.com/harskish/ganspace
- Code: https://github.com/harskish/ganspace

#### GAN Dissection: Visualizing and Understanding Generative Adversarial Networks — David Bau, Jun-Yan Zhu, Hendrik Strobelt, Bolei Zhou, … Antonio Torralba (2019)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model
- Idea: Open the generator, find the 'tree' neurons, and paint with them.
- What: A framework that finds individual units inside a GAN generator that correspond to objects such as trees, doors or domes, using segmentation-based network dissection, and then measures their causal effect by switching them on and off in the output. Dissection is used to compare layers, models and datasets, to locate and remove units that cause artefacts, and to insert objects into scenes. The GANPaint demo lets people paint with these units directly.
- How: Segmentation-based dissection of Progressive GAN units on LSUN scenes, followed by unit ablation and insertion interventions.
- Note: Founding work for this sub-field. The later PNAS paper 'Understanding the role of individual units in a deep neural network' (bau-2020-network-dissection, interp field) covers both classifiers and GANs; this entry is the ICLR 2019 GAN paper itself. Venue from the authors' repository citation.
- Paper: https://arxiv.org/abs/1811.10597 (ICLR 2019)
- Video: https://www.youtube.com/watch?v=yVCgUYe4JTM
- Page: https://github.com/CSAILVision/GANDissect
- Code: https://github.com/CSAILVision/GANDissect

### Steering generation through features

Turning discovered units, directions and features into controls: sliders, rewrites and feature-level edits of what a model makes.

#### TADA! Tuning Audio Diffusion Models through Activation Steering — Łukasz Staniszewski, Katarzyna Zaleska, Mateusz Modrzejewski, Kamil Deja (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Speech / audio model
- Idea: In a music diffusion model, 'add a saxophone' lives in a few layers; steer only there.
- What: Activation patching shows that recent audio diffusion models have a semantic bottleneck: a small, shared set of consecutive attention layers controls distinct musical concepts such as specific instruments, vocals or genres. Comparing activation steering with prompt-level, score-space and weight-space interventions on a new benchmark with an extensive user study, the authors find that localised activation steering sets a new state of the art for audio concept modulation.
- How: Activation patching to localise concept layers in audio diffusion transformers, then layer-local steering compared with other intervention families.
- Paper: https://arxiv.org/abs/2602.11910 (arXiv preprint)
- Page: https://arxiv.org/abs/2602.11910

#### Sparse Autoencoders for Interpretable Emotion Control in Text-to-Speech — Hongfei Du, Jiacheng Shi, Sidi Lu, Gang Zhou, … et al. (2026)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Speech / audio model, Language model
- Idea: An emotion in a synthetic voice is a chord of small features, not one big switch.
- What: Sparse autoencoders on the semantic hidden states of LLM-based text-to-speech models show that emotional variation is spread across many sparse latent features, but intervening on a small subset gives interpretable control. A feature-level intervention framework induces or suppresses emotions in both directions without changing the backbone, distinct features track specific acoustic attributes such as pitch, and the method matches or beats global steering and existing TTS baselines.
- How: SAEs on LLM-TTS hidden states, emotion-selectivity ranking of latents, and sparse feature interventions.
- Note: ICML 2026 (per arXiv comment). Not openly licensed and no project page found; card is typographic.
- Paper: https://arxiv.org/abs/2606.01479 (ICML 2026)
- Page: https://arxiv.org/abs/2606.01479

#### Activation Steering of Video Generation Models via Reduced-Order Linear Optimal Control — Jihoon Hong, Alice Chan, Qiyue Dai, Julian Skifstad, … Glen Chou (2026)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model
- Idea: Steer a video generator like a control engineer steers a plane: gently, and with feedback.
- What: LA-LQR treats text-to-video inference as a dynamical system and computes closed-loop feedback that steers activations toward desired feature setpoints while penalising unnecessary perturbation. Activations are projected onto a low-dimensional subspace derived from contrastive prompt pairs, local linear dynamics are fitted there, and a latent LQR gives timestep- and layer-specific steering signals; on concept-steering and video-safety benchmarks it reduces unsafe generations while preserving prompt fidelity and visual quality.
- How: Contrastive-prompt subspace, fitted local linear dynamics, and a latent linear-quadratic regulator for activation steering in Wan-style T2V models.
- Note: NeurIPS 2026 poster. Fig. 3 steers the concept 'the colour red' in Wan with increasing strength.
- Paper: https://arxiv.org/abs/2606.04775 (NeurIPS 2026)
- Page: https://neurips.cc/virtual/2026/poster/150198

#### EraseSAE: Surgical Concept Erasure in Text-to-Video Diffusion Models via Sparse Autoencoders — Xinghao Wang, Dong Li, Wei Yu, Yingwei Pan, … et al. (2026)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model
- Idea: The first dictionary of features inside a video generator, used as a scalpel.
- What: A Partitioned Convolutional Sparse Autoencoder decomposes the dense spatio-temporal activations of DiT-based text-to-video diffusion models into disentangled, interpretable features while keeping them coherent over time. Contrasting activations from paired prompts isolates concept-specific feature kernels, and timestep-resolved spatio-temporal masks confine erasure to where the concept appears; on CogVideoX-5B and HunyuanVideo the method removes target concepts precisely with little quality loss.
- How: Partitioned convolutional SAEs on video-DiT activations, contrastive attribution to concept kernels, and masked erasure at inference.
- Note: ECCV 2026 (per arXiv comment). Aimed at safety and copyright, but it is the clearest SAE decomposition of a video generator found. Card uses the repository image.
- Paper: https://arxiv.org/abs/2609.03629 (ECCV 2026)
- Page: https://github.com/HiDream-ai/EraseSAE
- Code: https://github.com/HiDream-ai/EraseSAE

#### D-Scope: Decomposing and Steering Diffusion Transformers with Sparse Autoencoders — Xinyue Xu, Jiahao Zhang, Lijie Hu, Peter Hase, … et al. (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Vision model
- Idea: An interpretable feature is only useful if it steers; D-Scope checks both with the same visual evidence.
- What: D-Scope connects interpreting sparse-autoencoder features in diffusion transformers to using them for control: it averages SigLIP 2 embeddings of each feature's most active image patches into visual centroids, retrieves features by matching text against them, and tests their decoder directions with spatially masked interventions. Across 150 SAEs in two model families and five layers, and a benchmark of 100 target concepts in ten contexts each, high reconstruction fidelity coexists with low dictionary use, and contrastive retrieval gives larger regional gains than direct retrieval.
- How: Visual-centroid retrieval of SAE features in DiTs via SigLIP 2, and masked decoder-direction interventions at varying strengths.
- Note: Not openly licensed; the demo page loads but exposes no image. Card is typographic.
- Paper: https://arxiv.org/abs/2609.39625 (arXiv preprint)
- Page: https://jiahaozhang-public.github.io/d-scope/
- Demo: https://jiahaozhang-public.github.io/d-scope/

#### MI-MIDI 2: From Observation to Control with Sparse Autoencoders in Text-to-MIDI Generation — Jakub Poćwiardowski, Mateusz Modrzejewski (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Speech / audio model, Language model
- Idea: An honest test of the Music Discovery promise: which named features actually steer the music?
- What: An end-to-end protocol for discovering sparse-autoencoder features in text-to-MIDI generators (text2midi and MIDI-LLM) and testing whether their interpretations predict control, with controls for note density, matched inactive excerpts and permutation calibration. A feature whose description names a synth-lead program introduces that program in a prespecified confirmation and a replication on new prompts; features chosen by density-adjusted correlations shift their target metric slightly as a family, while those chosen by raw correlations do not.
- How: SAEs on text-to-MIDI transformers, correlation- and description-based candidate selection, then controlled interventions measured in generated MIDI.
- Note: A useful corrective: observation-based labels predict control only weakly. An atlas with MIDI, piano-roll and audio examples accompanies the paper.
- Paper: https://arxiv.org/abs/2610.32007 (arXiv preprint)
- Page: https://arxiv.org/abs/2610.32007
- Demo: https://jpocwiar.github.io/MI-MIDIv2-Demo/

#### SAeUron: Interpretable Concept Unlearning in Diffusion Models with Sparse Autoencoders — Bartosz Cywiński, Kamil Deja (2025)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model
- Idea: To make a model forget a style, find its features and switch them off.
- What: Sparse autoencoders trained without supervision on activations from many denoising timesteps of a text-to-image diffusion model capture sparse, interpretable features for specific concepts and styles. Selecting and blocking those features removes unwanted content: SAeUron outperforms existing methods on the UnlearnCanvas benchmark for concept and style unlearning, removes nudity on I2P, removes several concepts at once with a single SAE, and resists adversarial attacks.
- How: SAEs on cross-attention block activations of Stable Diffusion across timesteps, importance-scored feature selection and inference-time ablation.
- Note: Framed as safety (unlearning), but the same features include painting styles such as 'Cartoon', usable for aesthetic control.
- Paper: https://arxiv.org/abs/2501.18052 (ICML 2025 (PMLR 267))
- Page: https://proceedings.mlr.press/v267/cywinski25a.html
- Code: https://github.com/cywinski/SAeUron

#### Concept Steerers: Leveraging K-Sparse Autoencoders for Test-Time Controllable Generations — Dahye Kim, Deepti Ghadiyaram (2025)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Vision model, Multimodal model
- Idea: Steer the image from the words' side: a sparse dictionary of what the prompt really means.
- What: A k-sparse autoencoder trained on the text embeddings of a diffusion model reveals interpretable monosemantic concepts that can push generation away from or towards a concept (for example nudity) or introduce a new one (for example a photographic style), all at test time. It needs no retraining or LoRA adapters, improves unsafe-concept removal by 20.01%, works for style manipulation and is about 5x faster than the previous state of the art.
- How: k-SAE on text-encoder embeddings; scaled feature directions added at inference to steer Stable Diffusion and FLUX.
- Paper: https://arxiv.org/abs/2501.19066 (arXiv preprint)
- Page: https://steerers.github.io/
- Code: https://github.com/kim-dahye/steerers

#### Activation Patching for Interpretable Steering in Music Generation — Simone Facchiano, Giorgio Strano, Donato Crisostomi, Irene Tallini, … et al. (2025)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Speech / audio model
- Idea: 'Brighter' and 'faster' are directions inside a music model you can dial.
- What: Presented as the first study of latent direction vectors in large audio models for continuous control of musical attributes. Steering vectors for binary concepts such as tempo (fast vs. slow) and timbre (bright vs. dark) are computed by difference in means on curated prompt sets in MusicGen, then scaled and injected into intermediate activations to modulate the trait while preserving audio quality; the authors compare injection strategies and find the most influential layers.
- How: DiffMean steering vectors from contrasting prompt sets, injected per layer into MusicGen's residual stream with a scaling coefficient.
- Paper: https://arxiv.org/abs/2504.04479 (arXiv preprint)
- Page: https://arxiv.org/abs/2504.04479

#### Genre Controlled Music Generation via Activation Steering — Swathi Narashiman, Pranay Mathur, Dipanshu Panda, Jayden Koshy Joe, … et al. (2025)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Speech / audio model
- Idea: A genre classifier inside the model doubles as a genre dial.
- What: Achieves fine-grained genre control of MusicGen at inference time by steering its residual stream with the weights of a linear probe trained on it, aiming at precise blending of diverse musical elements. The authors frame activation steering as a human-controllable interaction for co-creative music generation and publish audio samples.
- How: Linear probes for genre on MusicGen residual activations; probe weights added as steering vectors at inference.
- Note: An earlier version was titled 'Fine-Grained control over Music Generation with Activation Steering'. The only figure is a similarity matrix.
- Paper: https://arxiv.org/abs/2506.10225 (arXiv preprint)
- Page: https://arxiv.org/abs/2506.10225

#### EmoSteer-TTS: Fine-Grained and Training-Free Emotion-Controllable Text-to-Speech via Activation Steering — Tianxin Xie, Shan Yang, Chenxing Li, Dong Yu, … Li Liu (2025)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Speech / audio model
- Idea: Slide a voice from calm to sad to angry without retraining anything.
- What: The authors observe that modifying a subset of internal activations in a flow-matching text-to-speech model changes the emotional tone of the speech, and build a training-free method of activation extraction, emotional-token search and inference-time steering that gives continuous control over emotion (conversion, interpolation and erasure). It plugs into pretrained models such as F5-TTS, CosyVoice2 and E2-TTS and uses a curated emotional speech dataset with diverse speakers to derive the steering vectors.
- How: Emotion steering vectors from activation differences in flow-matching TTS transformers, applied to selected tokens at inference.
- Paper: https://arxiv.org/abs/2508.03543 (arXiv preprint)
- Page: https://emosteer-tts-demo.pages.dev/
- Demo: https://emosteer-tts-demo.pages.dev/

#### Steering Autoregressive Music Generation with Recursive Feature Machines — Daniel Zhao, Daniel Beaglehole, Taylor Berg-Kirkpatrick, Julian McAuley, … et al. (2025)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Speech / audio model
- Idea: Find the direction for 'C sharp' in a music model, then play the model like an instrument.
- What: MusicRFM adapts Recursive Feature Machines to find interpretable 'concept directions' for musical attributes such as notes and chords in MusicGen's hidden states, then injects them back during generation, with time-varying schedules and several properties enforced at once. It raises the accuracy of generating a target note from 0.23 to 0.82 while text-prompt adherence stays within about 0.02 of the unsteered model.
- How: Lightweight RFM probes on MusicGen hidden states yield concept directions injected at inference without per-step optimisation.
- Paper: https://arxiv.org/abs/2510.19127 (ICLR 2026)
- Page: https://iclr.cc/virtual/2026/poster/10009852
- Demo: https://musicrfm.github.io/controllable-music-rfm/
- Code: https://github.com/astradzhao/music-rfm

#### Concept Sliders: LoRA Adaptors for Precise Control in Diffusion Models — Rohit Gandikota, Joanna Materzynska, Tingrui Zhou, Antonio Torralba, … David Bau (2024)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model
- Idea: Give every concept a slider, and slide.
- What: A concept slider is a low-rank parameter direction in a diffusion model that changes one attribute while minimising interference with others, created from a few prompts or sample images. Sliders for weather, age, styles and expressions can be composed and continuously adjusted, can transfer StyleGAN latents for visual concepts that are hard to describe in words, and help repair object deformations and distorted hands in Stable Diffusion XL.
- How: LoRA adaptors trained with a guided score objective (or image pairs) so that the adaptor scale moves generation along one concept.
- Note: Sliders are trained from prompts the user chooses, not discovered; SliderSpace (gandikota-2025-sliderspace) is the discovery follow-up.
- Paper: https://arxiv.org/abs/2311.12092 (ECCV 2024)
- Page: https://sliders.baulab.info/
- Code: https://github.com/rohitgandikota/sliders

#### Interpreting the Weight Space of Customized Diffusion Models — Amil Dravid, Yossi Gandelsman, Kuan-Chieh Wang, Rameen Abdal, … et al. (2024)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model
- Idea: Treat whole models as points in a space, and walk it to make new models.
- What: The authors fine-tune over 60,000 diffusion models, each inserting a different person's identity, and model the manifold of their weights as a subspace called weights2weights. Sampling from it yields a model of a new identity, linear directions in it edit identities (for example adding a beard), and inverting a single image, even a painting, encodes a realistic identity into a model; the same linear properties extend to other visual concepts.
- How: PCA over 60,000+ LoRA-personalised Stable Diffusion weights, with linear classifiers for edit directions and projection-based inversion.
- Note: NeurIPS 2024. Also relevant to the weight-space field.
- Paper: https://arxiv.org/abs/2406.09413 (NeurIPS 2024)
- Video: https://www.youtube.com/watch?v=95raWv_k08c
- Page: https://snap-research.github.io/weights2weights/
- Code: https://github.com/snap-research/weights2weights

#### Interpreting the Latent Space of GANs for Semantic Face Editing — Yujun Shen, Jinjin Gu, Xiaoou Tang, Bolei Zhou (2020)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model
- Idea: An attribute is a direction: cross the line and the face gets older.
- What: InterFaceGAN finds that the latent code of well-trained face GANs becomes a disentangled representation after linear transformations, so attributes such as gender, age, expression, eyeglasses and pose correspond to separating hyperplanes. Moving along their normals edits faces, subspace projection decouples entangled attributes, and the same directions can fix GAN artefacts and edit real photos when combined with GAN inversion.
- How: Linear SVMs on latent codes labelled by attribute classifiers; edits along hyperplane normals with conditional subspace projection.
- Paper: https://arxiv.org/abs/1907.10786 (CVPR 2020)
- Video: https://www.youtube.com/watch?v=uoftpl3Bj6w
- Page: https://genforce.github.io/interfacegan/
- Code: https://github.com/genforce/interfacegan

#### Rewriting a Deep Generative Model — David Bau, Steven Liu, Tongzhou Wang, Jun-Yan Zhu, … Antonio Torralba (2020)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model
- Idea: Don't edit one image; edit the model's rule, so every image it makes follows the new rule.
- What: Introduces the problem of changing a specific rule encoded in a generative model, such as what a horse's head or a church's dome looks like, by treating a layer as a linear associative memory and editing one entry of it. A user interface lets people copy, paste and context-click to change the model's rules interactively, and on several datasets the method beats ordinary fine-tuning and edit-transfer baselines.
- How: Constrained low-rank update of one convolutional layer viewed as a key–value associative memory in StyleGAN2.
- Note: The project site rewriting.csail.mit.edu timed out on 2026-12-21; the repository and the authors' video are used instead.
- Paper: https://arxiv.org/abs/2007.15646 (ECCV 2020)
- Video: https://www.youtube.com/watch?v=i2_-zNqtEPk
- Page: https://github.com/davidbau/rewriting
- Code: https://github.com/davidbau/rewriting

### Exploring latent spaces for new works

Interpolation, breeding, maps and instruments for wandering a model's space and finding sounds and images nobody asked for.

#### Probing Latent Space Interactions with Real-time Generative Audio Models Through a Physical Controller — Domenico Stefani, Francesco Ardan Dal Rì, Luca Turchet (2026)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Speech / audio model
- Idea: Treat the latent space as the instrument's playing surface, not as a hidden implementation detail.
- What: A tangible, reconfigurable controller built as a design probe for the trade-off between exploring a latent space and being able to return to a sound. It is shown with three real-time models, RAVE (opaque high-dimensional latents), MT-GEN_DDSP (a latent space with labelled timbre clusters) and GrooveTransformer (rhythm patterns), each with its own sensor-to-latent mapping and visual feedback, from 3D traversal with interaction heatmaps to descriptor-guided navigation.
- How: Physical controller with interchangeable mappings and visual feedback for three generative models; design-probe use cases.
- Paper: https://nime.org/proceedings/2026/nime2026_58.pdf (NIME 2026)
- Page: https://nime.org/web_archive/2026/proceedings/357.html

#### Latent Terrain: Adapting Neural Audio Autoencoders as Design Materials in NIME — Shuoyang Jasper Zheng, Keigo Yoshida, Nico García-Peguinho, Jiatong Liu, … Nick Bryan-Kinns (2026)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Speech / audio model
- Idea: Turn a model's latent space into terrain you can draw paths on and play.
- What: Latent Terrain is a Max/MSP package that tailors the latent space of a neural audio autoencoder (e.g. RAVE, or the autoencoder in Stable Audio Open) into a low-dimensional, corpus-based sound space that can be walked in real time. The NIME 2026 paper describes its design and an annotated portfolio of instruments made with it by four artist-researchers.
- How: Small MLPs pair control-space trajectories with encoded latent trajectories (decoder-only latent walks), running with the nn~ externals; practice-based study with four NIME makers.
- Note: Companion chapter: 'Explainable AI through the Lens of Material Agency' (arXiv:2607.23309, CC BY 4.0) on building a community around the toolkit.
- Paper: https://arxiv.org/abs/2611.07210 (NIME 2026)
- Video: https://www.youtube.com/watch?v=_WH9rb6IQ5E
- Page: https://jasper-zheng.github.io/nn_terrain/

#### Latent Lineages — Joel Simon (2025)
- Type: Artwork / installation · Access: In silico · Systems: Vision model
- Idea: The family tree of an image bred by thousands of strangers in latent space.
- What: A series of prints that draw the complete genealogical networks of individual Artbreeder images: each node is one iteration, each edge a parent-child step, across thousands of collaborative transformations. Shown at Automata Gallery during Art Basel 2025, the prints turn years of crowd exploration of a GAN's latent space into a map of how images, and methods, evolved.
- How: Network layouts (e.g. sfdp, neato) of Artbreeder parent-child records for single images.
- Note: The artist's page gives the exhibition but not a creation date or edition details.
- Page: https://www.joelsimon.net/latent-lineages

#### PromptMap: An Alternative Interaction Style for AI-Based Image Generation — Krzysztof Adamkiewicz, Paweł W. Woźniak, Julia Dominiak, Andrzej Romanowski, … Stanislav Frolov (2025)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model, Language model
- Idea: Replace the blank prompt box with a map of what the model can make.
- What: Instead of writing prompts from scratch, users of PromptMap explore a vast LLM-generated collection of synthetic prompts and their images on a zoomable map that groups images by semantic similarity. In a between-subjects online study (n=60) and a qualitative study (n=12), the map helped people unfamiliar with prompting find examples and craft prompts that gave satisfying images.
- How: LLM recursive concept expansion to build a large prompt/image collection; semantic embedding layout with semantic zoom; online and lab user studies.
- Note: Not to be confused with a different PromptMap (Guo et al. 2025, arXiv:2510.02814) that visualises the history of exploratory text-to-image sessions.
- Paper: https://arxiv.org/abs/2503.09436 (IUI 2025)
- Page: https://arxiv.org/abs/2503.09436

#### Magenta RealTime (Live Music Models) — Lyria Team (Google DeepMind / Magenta), Antoine Caillon, Brian McWilliams, … et al. (2025)
- Type: Model · Status: Preprint · Access: In silico · Systems: Speech / audio model
- Idea: Play a model like an instrument: the faders mix points in a style space, and the music follows.
- What: An open-weights 'live music model': an 800-million-parameter transformer trained on about 190,000 hours of stock music that streams music in two-second chunks while the player steers it. Its style control is a weighted average of MusicCoCa embeddings of text or audio prompts, so blending prompts in real time moves the music through a shared text-audio embedding space; it runs on a free-tier Colab TPU at a real-time factor of 1.6.
- How: Autoregressive transformer over audio codec tokens conditioned on a style embedding (weighted MusicCoCa text/audio embeddings), with a 10-second audio context.
- Note: Paper: 'Live Music Models' (arXiv:2508.04651), which also introduces the API model Lyria RealTime. Weights released under permissive licences with additional bespoke terms. Antoine Caillon is RAVE's first author.
- Paper: https://arxiv.org/abs/2508.04651 (arXiv preprint)
- Video: https://www.youtube.com/watch?v=vHIf2UKXmp4
- Page: https://magenta.tensorflow.org/magenta-realtime

#### Latent Diffusion : Multi-Dimension Stable Diffusion Latent Space Explorer — Zhihua Zhong, Xuanyang Huang (2025)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Vision model
- Idea: Bring GAN-style latent walking back to diffusion, and find where its space stops meaning anything.
- What: Diffusion models lack the easy latent-vector control artists had with GANs; this framework adds customizable latent-space operations inside Stable Diffusion's denoising process, acting on conceptual and spatial representations. It is demonstrated through two artworks, Infinitepedia (conceptual blending of creatures and encyclopedia pages) and Latent Motion, and the authors report that the latent space has both semantic and meaningless regions.
- How: Query-wise concept latent operations and conditioning-vector manipulation injected into the Stable Diffusion sampling loop.
- Paper: https://arxiv.org/abs/2509.22038 (arXiv preprint)
- Page: https://arxiv.org/abs/2509.22038

#### Exploring gestural affordances in audio latent space navigation — Shuoyang Jasper Zheng, Anna Xambó Sedó, Nick Bryan-Kinns (2025)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Speech / audio model, Human
- Idea: When a latent space becomes a drawing surface, musicians invent new gestures for it.
- What: A workshop study with an AI-enhanced instrument in which a stylus on a tablet navigates the latent space of a neural audio model. Eighteen musicians tried open-ended gestures and created graphic scores, and the authors analyse how musicians' perception of sound-producing gestures shaped their techniques and which new gestural affordances they discovered in the latent terrains.
- How: Stylus-tablet DMI mapping 2D drawing to latent trajectories of a neural audio autoencoder; workshop with 18 musicians, scores and qualitative analysis.
- Paper: https://doi.org/10.3389/fcomp.2025.1575202 (Frontiers in Computer Science 7) doi:10.3389/fcomp.2025.1575202
- Page: https://www.frontiersin.org/journals/computer-science/articles/10.3389/fcomp.2025.1575202/full

#### Neutone Morpho — Neutone (2024)
- Type: Tool / method · Access: In silico · Systems: Speech / audio model
- Idea: A commercial plugin that hands musicians the latent variables themselves.
- What: A real-time 'tone morphing' plugin: an autoencoder analyses incoming audio and resynthesizes it in the timbre of a trained model while keeping the shape of the performance. Four macro knobs (such as 'Serendipity') set the general behaviour, and an experimental Micro view exposes the six or more latent variables directly so the player can offset and scale them to steer the output; users can also train their own models.
- How: Encoder-decoder timbre transfer in a DAW plugin; macro controls map onto latent 'Morpho Modifiers'; custom model training via an online dashboard.
- Note: Neutone was started by Qosmo and is now Neutone Inc. The release year (2024) is from third-party listings; latent controls are described in the Morpho manual. The manual does not say whether the models are RAVE-based.
- Video: https://www.youtube.com/watch?v=CI79qnstFN0
- Page: https://neutone.jp/morpho

#### Stacco: Exploring the Embodied Perception of Latent Representations in Neural Synthesis — Nicola Privato, Victor Shepardson, Giacomo Lepri, Thor Magnusson (2024)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Speech / audio model, Human
- Idea: Feel a latent space through magnets: the hands learn what the dimensions mean.
- What: Stacco is an instrument for playing the latent parameters of neural audio models (RAVE) by moving magnetic objects over a wooden board with four magnetic attractors. The authors compare models trained on the same data with different seeds, try ways to make audio-to-latent mappings more consistent, propose stitching one model's latent space onto another's, and run a user study on how players perceive these differences through embodied practice.
- How: Four three-axis magnetometers give eight continuous controls mapped to RAVE latent dimensions; seed comparison, latent alignment and stitching; user study.
- Note: The companion NIME 2024 music piece 'Magnetologues' uses Stacco with overlapping RAVE models.
- Paper: https://nime.org/proc/nime2024_62/ (NIME 2024)
- Video: https://www.youtube.com/watch?v=AJpuVTn_tPM
- Page: https://nime.org/proc/nime2024_62/

#### MusicFX DJ — Google DeepMind, Google Labs, with Jacob Collier (2024)
- Type: Tool / method · Access: In silico · Systems: Speech / audio model
- Idea: A DJ mixer whose channels are not tracks but concepts.
- What: A public tool that generates new music by letting players mix musical concepts as text prompts: sliders weight each prompt, and the prompt embeddings are mixed by those weights while the model streams 48 kHz stereo audio in real time. Players also add or drop instruments and change texture, key and tempo; the October 2024 version was developed with Jacob Collier and is now powered by Lyria RealTime.
- How: Offline music model adapted to streaming generation of the next clip from previous audio and the current weighted mix of prompt embeddings; SynthID watermarking.
- Note: Product description by Google DeepMind; no technical paper specific to MusicFX DJ. The underlying model family is described in 'Live Music Models' (see the Magenta RealTime entry).
- Video: https://www.youtube.com/watch?v=y7gKlzvg8xk
- Page: https://deepmind.google/discover/blog/new-generative-ai-tools-open-the-doors-of-music-creation/

#### GANzilla: User-Driven Direction Discovery in Generative Adversarial Networks — Noyan Evirgen, Xiang 'Anthony' Chen (2022)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model
- Idea: Browse a GAN's directions like search results, and narrow in on the one you mean.
- What: Instead of extracting GAN editing directions algorithmically, GANzilla lets a user discover them with the classic scatter/gather technique: the tool shows clusters of candidate directions as thumbnails, the user gathers the ones they like and scatters them again into new clusters. In a study with 12 participants, users found directions that matched given examples and directions that met open goals such as making a face happier, varied across individuals.
- How: Iterative scatter/gather over clusters of sampled latent directions in StyleGAN2, with optional region highlighting; closed- and open-ended user study (n=12).
- Paper: https://doi.org/10.1145/3526113.3545638 (UIST 2022) doi:10.1145/3526113.3545638
- Page: https://arxiv.org/abs/2207.08320

#### Riffusion — Seth Forsgren, Hayk Martiros (2022)
- Type: Model · Access: In silico · Systems: Speech / audio model, Vision model
- Idea: Make music with an image model: paint spectrograms, then slide between prompts.
- What: A hobby project that fine-tuned the Stable Diffusion v1.5 image model on spectrogram images of short audio clips with text captions, so that a picture generator makes music. Its real-time app interpolated between a start and an end prompt (and seed images), producing continuous music that drifts through the model's space from one style to another.
- How: Stable Diffusion v1.5 fine-tuned on captioned spectrograms; prompt interpolation with image conditioning; spectrogram-to-audio conversion.
- Note: The open-source repository (riffusion-hobby) is no longer maintained, and riffusion.com now redirects to a different product.
- Page: https://github.com/riffusion/riffusion-hobby
- Code: https://github.com/riffusion/riffusion-hobby
- Data: https://huggingface.co/riffusion/riffusion-model-v1

#### Emergent Rhythm — Real-time AI Generative DJ Set — Nao Tokui (Qosmo) (2022)
- Type: Performance / concert · Access: In silico · Systems: Speech / audio model
- Idea: A DJ who mixes not tracks but directions in a model's latent space.
- What: An audio-visual DJ set in which the music is generated live rather than played from records. StyleGAN models trained on spectrograms of different sound sources produce loops that MelGAN turns into audio, and Tokui steers them by moving along directions GANSpace finds in the latent style space; real-time timbre transfer turns sounds into voices such as Buddhist chant. First performed at MUTEK.JP in Tokyo (8 December 2022) and later at Sónar+D, Digital Art Zurich and NeurIPS 2023.
- How: StyleGAN on spectrograms + MelGAN vocoder; PCA (GANSpace) directions in style space as live controls; Stable Diffusion visuals (over one million images).
- Note: Third part of Qosmo's AI DJ Project. Related research: Tokui, 'Can GAN originate new electronic dance music genres?' (arXiv:2011.13062).
- Video: https://vimeo.com/803748040
- Page: https://qosmo.jp/en/art/emergent-rhythm-ai-dj-project-ver3

#### RAVE: A variational autoencoder for fast and high-quality neural audio synthesis — Antoine Caillon, Philippe Esling (2021)
- Type: Model · Status: Preprint · Access: In silico · Systems: Speech / audio model
- Idea: A sound model small and fast enough that its latent dimensions become knobs on stage.
- What: RAVE (Realtime Audio Variational autoEncoder) from IRCAM's ACIDS group generates 48 kHz audio while running 20 times faster than real time on a laptop CPU. A post-training analysis of the latent space trades reconstruction fidelity against compactness, leaving a small set of latent dimensions that performers can drive directly; with the nn~ externals for Max/MSP and Pure Data it became the standard engine for latent-space instruments and timbre transfer.
- How: Two-stage training (representation learning, then adversarial fine-tuning) of a multi-band VAE on raw waveforms; PCA-style analysis of the latent space after training.
- Note: Many later entries here (Stacco, Latent Terrain, Neutone Morpho-style plugins, NIME instruments) build on RAVE.
- Paper: https://arxiv.org/abs/2111.05011 (arXiv preprint)
- Video: https://www.youtube.com/watch?v=dMZs04TzxUI
- Page: https://github.com/acids-ircam/RAVE
- Code: https://github.com/acids-ircam/RAVE

#### Introducing Latent Timbre Synthesis — Kıvanç Tatar, Daniel Bisig, Philippe Pasquier (2020)
- Type: Tool / method · Status: Preprint · Access: In silico · Systems: Speech / audio model
- Idea: Pick two recordings and play the sounds that lie between, and beyond, them.
- What: An open-source synthesis method that lets composers and sound designers interpolate and extrapolate between the timbres of several sounds using a VAE's latent space of audio frames. It ships as a working application with a graphical interface, interpolate_two, for exploring the timbre between two chosen audio excerpts, and compares two VAE architectures.
- How: VAEs on Constant-Q Transform frames; frame-wise interpolation and extrapolation in latent space, decoded with an inverse CQT; Max GUI front end.
- Paper: https://arxiv.org/abs/2006.00408 (arXiv preprint)
- Page: https://arxiv.org/abs/2006.00408

#### Latent Compass: Creation by Navigation — Sarah Schwettmann, Hendrik Strobelt, Mauro Martino (2020)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model
- Idea: Let the artist name a feeling in images, then find the direction in latent space that carries it anywhere.
- What: A short paper and tool that put creators inside the search for GAN directions. Instead of looking for anticipated directions with classifiers, users mark the visual effect they perceive, the tool finds a direction in latent space that produces it, and the same 'compass heading' can then be applied to other scenes, at scene level or in fine detail.
- How: Human-in-the-loop direction discovery in a GAN's latent space from user-selected image sets; transformations applied in real time in a web interface.
- Note: Accepted at the NeurIPS 2020 Workshop on Machine Learning for Creativity and Design (3 pages). The demo domain named in the paper (latentcompass.com) now redirects elsewhere.
- Paper: https://arxiv.org/abs/2012.14283 (NeurIPS 2020 Workshop on Machine Learning for Creativity and Design)
- Page: https://arxiv.org/abs/2012.14283

#### Latent Space Cartography: Visual Analysis of Vector Space Embeddings — Yang Liu, Eunice Jun, Qisheng Li, Jeffrey Heer (2019)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model
- Idea: Treat a latent space like unknown territory: survey it, name its directions, check the map.
- What: A visual analysis system from the UW Interactive Data Lab for 'latent space cartography': finding, mapping and comparing meaningful semantic dimensions inside a model's latent space. From a literature survey the authors distil a workflow, build tools to define and verify attribute vectors between groups of points, and test it in three case studies, including comparing latent-space variants for image generation.
- How: Interactive projections and attribute-vector tools over embeddings; case studies on image generation, cancer transcriptomes and a word-embedding benchmark.
- Paper: https://doi.org/10.1111/cgf.13672 (Computer Graphics Forum (EuroVis 2019) 38(3)) doi:10.1111/cgf.13672
- Video: https://www.youtube.com/watch?v=war0DRbRGNE
- Page: https://idl.uw.edu/papers/latent-space-cartography
- Code: https://github.com/uwdata/latent-space-cartography

#### Mosaic Virus — Anna Ridler (2019)
- Type: Artwork / installation · Access: In silico · Systems: Vision model
- Idea: Let a market drive the walk through a flower's latent space.
- What: A three-screen GAN-generated video installation, each screen showing a single tulip whose petals grow more striped as the price of Bitcoin rises and turn a single colour as it falls. The GAN was trained on Ridler's own hand-labelled dataset of tulip photographs (Myriad (Tulips)), and the market data drive where the generator goes, linking the 1630s tulip bubble to crypto speculation.
- How: GAN trained on a self-made, labelled tulip photo dataset; generation conditioned on a live Bitcoin price feed controlling stripe features.
- Note: A 2018 single-screen version preceded this three-screen 2019 version. The artist's page describes the Bitcoin-stripe mapping but not the latent-space mechanics.
- Page: https://annaridler.com/works/mosaic-2019

#### GANSynth: Adversarial Neural Audio Synthesis — Jesse Engel, Kumar Krishna Agrawal, Shuo Chen, Ishaan Gulrajani, … Adam Roberts (2019)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Speech / audio model
- Idea: One latent vector per timbre: hold it still for a consistent instrument, or move it and the instrument changes while you play.
- What: A GAN that generates a whole note in parallel from a single latent vector, trained on NSynth by modelling log magnitudes and instantaneous frequencies. Pitch and timbre are controlled independently, so one can hold timbre constant across a piece or glide through the latent space while it plays; Magenta reports it is about 50,000 times faster than a standard WaveNet.
- How: Progressive GAN in the spectral domain (log magnitude and instantaneous frequency) on NSynth; timbre interpolation demonstrated on Bach's Prelude Suite No. 1.
- Paper: https://arxiv.org/abs/1902.08710 (ICLR 2019)
- Page: https://magenta.tensorflow.org/gansynth
- Code: http://goo.gl/magenta/gansynth-code

#### Universal audio synthesizer control with normalizing flows — Philippe Esling, Naotake Masuda, Adrien Bardet, Romeo Despres, Axel Chemla--Romeu-Santos (2019)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Speech / audio model
- Idea: Stop turning 100 knobs: move through a map of the synth's sounds and let the model set the knobs.
- What: FlowSynth learns an organized latent audio space of what a commercial synthesizer can do, with an invertible mapping from that space to the synthesizer's parameters. One model then infers presets from audio, learns macro-controls as latent dimensions, and lets a sound designer explore presets by moving through the audio space; the paper also describes a real-time implementation in Ableton Live.
- How: VAE for the audio space plus normalizing flows ('disentangling flows') mapping latent points to synthesizer parameters.
- Paper: https://arxiv.org/abs/1907.00971 (DAFx 2019)
- Page: https://arxiv.org/abs/1907.00971

#### Ganbreeder / Artbreeder — Joel Simon (2018)
- Type: Tool / method · Access: In silico · Systems: Vision model
- Idea: Picbreeder on top of a GAN: a crowd breeding images through latent space.
- What: Joel Simon's 'collaborative art tool for discovering images', named after Picbreeder: images generated by BigGAN (and later StyleGAN) are 'bred' by having children, mixing with other images and being shared by URL, so a whole community wanders the GAN's latent space together. Launched as Ganbreeder in 2018 and grown into Artbreeder, it was for many people the first hands-on contact with AI image generation.
- How: Images are bred by having children and mixing with other images in BigGAN/StyleGAN models; every image has a URL and a lineage others can continue.
- Note: The pages describe breeding and mixing but not the latent arithmetic in detail; Artbreeder's About page names BigGAN and StyleGAN and credits Studio Morphogen. See also Simon's Latent Lineages prints (2025).
- Page: https://www.joelsimon.net/ganbreeder
- Demo: https://www.artbreeder.com/

#### Beat Blender — Torin Blankensmith, Kyle Phillips, with the Magenta team (2018)
- Type: Demo · Access: In silico · Systems: Speech / audio model
- Idea: Draw a path, hear the beat change along it: rhythm as a place you walk through.
- What: A browser experiment built on MusicVAE: drum beats sit at points of a space learned by a network trained on more than 3.8 million drum patterns, and the player drags a circle or draws a path to move between them, hearing the beats morph as they go. It was released with the MusicVAE post alongside Melody Mixer and Latent Loops.
- How: MusicVAE drum model in the browser (Magenta.js); a 2D grid spanned by latent interpolation between drum patterns.
- Note: The Experiments page itself does not name MusicVAE; the link comes from the Magenta MusicVAE post, which lists Beat Blender as one of its demos.
- Page: https://experiments.withgoogle.com/beat-blender
- Demo: https://experiments.withgoogle.com/ai/beat-blender/view/

#### A Hierarchical Latent Vector Model for Learning Long-Term Structure in Music — Adam Roberts, Jesse Engel, Colin Raffel, Curtis Hawthorne, Douglas Eck (2018)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Speech / audio model
- Idea: A palette for scores: blend two melodies through the model's space and every step in between still sounds like music.
- What: MusicVAE, a recurrent variational autoencoder with a hierarchical decoder that learns a latent space of melodies, drum patterns and multi-instrument scores. Magenta describes it as a 'palette' for musical scores: moving through the latent space blends a bassline into a melody with every intermediate sequence still musical, and adding an attribute vector (for example note density) changes a melody in a learned way.
- How: Hierarchical recurrent VAE over note sequences; latent interpolation and attribute-vector arithmetic; released with TensorFlow.js demos (Beat Blender, Melody Mixer, Latent Loops).
- Paper: https://arxiv.org/abs/1803.05428 (ICML 2018)
- Video: https://www.youtube.com/watch?v=G5JT16flZwM
- Page: https://magenta.tensorflow.org/music-vae

#### NSynth Super — Google Magenta, Google Creative Lab (2018)
- Type: Device / product · Access: In silico · Systems: Speech / audio model
- Idea: A synthesizer whose knobs are not oscillators but corners of a learned sound space.
- What: An open-source hardware instrument that puts the NSynth latent space under the fingers. Each of its four dials picks one source sound, and dragging a finger across the touchscreen moves between them; the project recorded 16 source sounds across 15 pitches and lets musicians explore more than 100,000 sounds generated by NSynth that combine the qualities of the four sources.
- How: Sounds pre-generated by NSynth at points between four source embeddings, explored from a touchscreen and dials; built with TensorFlow and openFrameworks, playable from any MIDI source.
- Note: Schematics, code and design templates are on GitHub (googlecreativelab/open-nsynth-super).
- Video: https://www.youtube.com/watch?v=0fjopD87pyw
- Page: https://nsynthsuper.withgoogle.com/
- Code: https://github.com/googlecreativelab/open-nsynth-super

#### Generative timbre spaces: regularizing variational auto-encoders with perceptual metrics — Philippe Esling, Axel Chemla--Romeu-Santos, Adrien Bitton (2018)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Speech / audio model, Human
- Idea: A latent space shaped like human hearing, so walking it sounds like moving between timbres we perceive.
- What: Classic timbre spaces from music psychology map instruments by listeners' dissimilarity ratings but cannot synthesize sound. This paper trains VAEs whose latent space is regularized by those perceptual ratings, so the space keeps human timbre relations while any point in it can be turned into audio; it places new instruments in the space and generates paths between instruments.
- How: VAEs on spectral transforms (NSGT performed best) with a regularizer that imposes perceptual dissimilarity distances on the latent space; descriptor-based synthesis along latent paths.
- Paper: https://arxiv.org/abs/1805.08501 (DAFx 2018)
- Page: https://arxiv.org/abs/1805.08501

#### Neural Audio Synthesis of Musical Notes with WaveNet Autoencoders — Jesse Engel, Cinjon Resnick, Adam Roberts, Sander Dieleman, … Karen Simonyan (2017)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Speech / audio model
- Idea: Don't mix two instruments; walk between them in the model's space and hear the instruments in between.
- What: Google Magenta and DeepMind trained a WaveNet-style autoencoder on raw audio and released NSynth, a dataset of about 300,000 notes from about 1,000 instruments. The encoder compresses sound into a 16-dimensional embedding every 512 samples, and the paper shows that this learned manifold allows morphing between instruments: interpolating in the embedding, instead of mixing the audio, gives new timbres that combine qualities of both sources.
- How: WaveNet autoencoder with a temporal embedding, trained on the NSynth note dataset; interpolation between the embeddings of two notes, decoded back to audio.
- Note: The root of the latent-timbre line that led to NSynth Super, GANSynth and RAVE. Image from the Magenta blog post (the arXiv paper is not openly licensed).
- Paper: https://proceedings.mlr.press/v70/engel17a.html (ICML 2017 (PMLR 70))
- Page: https://magenta.tensorflow.org/nsynth
- Data: https://magenta.tensorflow.org/datasets/nsynth

#### The Infinite Drum Machine — Manny Tan, Kyle McDonald, with Yotam Mann and Google Creative Lab (2017)
- Type: Demo · Access: In silico · Systems: Speech / audio model
- Idea: A drum kit found by wandering a map of all sounds, arranged by a machine that never read their names.
- What: A Google A.I. Experiment that lays thousands of everyday sounds on a map. The computer was given only the audio, with no tags or descriptions, and t-SNE placed similar sounds near each other; players then pick regions of the map to build drum loops from sounds nobody would file under 'drums'.
- How: Audio features of short sound clips projected to 2D with t-SNE; an interactive step sequencer samples from map regions.
- Note: Not a generative model: the map is an embedding of existing sounds. The Experiments page dates it May 2017; the video credits the t-SNE animation to Gene Kogan. Its sibling Bird Sounds (same authors) maps bird calls from the Macaulay Library the same way.
- Video: https://www.youtube.com/watch?v=9x-_My5yjQY
- Page: https://experiments.withgoogle.com/drum-machine
- Demo: https://experiments.withgoogle.com/ai/drum-machine/view/

#### Picbreeder: Evolving Pictures Collaboratively Online — Jimmy Secretan, Nicholas Beato, David B. D'Ambrosio, Adelein Rodriguez, … Kenneth O. Stanley (2008)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model
- Idea: Nobody aimed for a car; people just kept picking what was interesting, and a car appeared.
- What: Picbreeder is an online community where people evolve images by picking the ones they like, then continue evolving images others have published. Each picture is drawn by a small neural network (a CPPN) evolved with NEAT, so breeding is a walk through a space of networks guided only by human taste; its unplanned discoveries of faces, cars and skulls became the founding example for novelty search and open-endedness.
- How: Interactive evolution of CPPN image generators with NEAT; users branch from each other's images in a shared online archive.
- Note: Full journal account: Secretan et al., 'Picbreeder: A Case Study in Collaborative Evolutionary Exploration of Design Space', Evolutionary Computation 19(3), 2011 (doi:10.1162/EVCO_a_00030). In 2026 Earle et al. replayed Picbreeder with vision-language models instead of people (arXiv:2605.23908, GECCO 2026); the image is the original site as recovered in that paper. Crossref lists the CHI title as just 'Picbreeder'.
- Paper: https://doi.org/10.1145/1357054.1357328 (CHI 2008) doi:10.1145/1357054.1357328
- Page: https://doi.org/10.1145/1357054.1357328
- Demo: https://pub.sakana.ai/picbreeder-vlm/breed/

### Open-ended search for the new

Novelty search, quality-diversity and foundation-model judges that keep looking for what is interesting rather than what scores best.

#### In Search of the Ingredients of Open-Endedness: Replicating Picbreeder with Large Vision-Language Models — Sam Earle, Kai Arulkumaran, Andrew Dai, Akarsh Kumar, … Sebastian Risi (2026)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Multimodal model, Human
- Idea: Hand Picbreeder to AI agents and see what humans still add: the courage to follow a surprise.
- What: Rebuilds Picbreeder, the website where people collaboratively evolved images from small neural networks, with frontier vision-language models in place of the human users: agents browse a shared archive, pick images to branch from, evolve them and publish favourites, with no target. Compared with 9,758 human-published images, VLM archives were less diverse and their family trees far less balanced; random exploration (ε ≈ 0.25) and many agents with different 'personalities' closed much of the gap, but at 1,000 agents 10–20% of the archive became uninterpretable patterns.
- How: NEAT-evolved CPPN images (128×128), gemini-2.5-pro agents (plus Qwen3-VL and other Gemini models), 10 agents × 2,000 sessions over 6 seeds; novelty measured with SigLIP-2 embeddings and caption embeddings.
- Note: Sakana AI with MIT and NYU; GECCO 2026, nominated for best paper (Sakana blog). The authors report about USD 10k per full 10k-image run.
- Paper: https://arxiv.org/abs/2605.23908 (GECCO 2026)
- Page: https://sakana.ai/picbreeder-ai/
- Code: https://github.com/smearle/picbreeder-vlm

#### Quality-Diversity Search in Sound Generation: Investigating Innovation Engines for Audio Exploration — Björn Þór Jónsson, Çağrı Erdem, Stefano Fasciani, Kyrre Glette (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Speech / audio model
- Idea: Let an audio classifier's categories be the niches, and evolution fills them with sounds nobody designed.
- What: A Sound Innovation Engine: sound synthesisers built from CPPNs and DSP graphs are evolved with MAP-Elites, while YAMNet, an audio classifier pretrained on AudioSet classes, defines the niches and scores each sound. Tracing lineages shows evolutionary stepping stones, for example sounds becoming elites for musical classes such as Carnatic music, banjo and sitar via non-musical classes such as echo. The generated sounds are published in an online explorer and used in an experimental composition app.
- How: MAP-Elites with CPPN + DSP-graph genomes, YAMNet class confidences as niches and quality, 10 runs; multiple frequency-band CPPNs; stepping-stone (goal-switch) analysis.
- Note: Extended version of 'Towards Sound Innovation Engines Using Pattern-Producing Networks and Audio Graphs' (EvoMUSART 2024, doi:10.1007/978-3-031-56992-0_14). Video is the authors' explorer recording.
- Paper: https://arxiv.org/abs/2606.09780 (arXiv preprint)
- Video: https://www.uio.no/ritmo/english/people/phd-fellows/bthj/publications/sie1/kromosynth-evoruns-explorer-goal-switching.mp4
- Page: https://www.uio.no/ritmo/english/people/postdoctoral-fellows/bthj/publications/sound-innovation-engine-1.0.html

#### Uncovering the Generative Landscape of Diffusion Models: A Spectral-Guided Quality-Diversity Diffusion Framework — Hannah Janmohamed, Joao Correia, Penousal Machado, Antoine Cully (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Vision model
- Idea: Read the model's own activations to know which way to nudge, then fill its whole expressive range.
- What: Runs quality-diversity search inside a text-to-image diffusion model, optimising its latent noise and conditioning embeddings, with DreamSim embeddings measuring diversity and CLIP score measuring quality. A new mutation operator moves along the directions of greatest semantic sensitivity, found from the principal singular vectors of the Jacobian from input to the model's h-space activations. On Parti Prompts with SDXL-Turbo and FLUX.1 [dev] it achieved the lowest FID against 12 baselines.
- How: Quality-diversity search over diffusion latents and conditioning; h-space spectral mutation from the input-to-activation Jacobian; DreamSim diversity, CLIP-score fitness.
- Note: Model, metric and baseline details are from the paper's full text. Reported: FID 81.90 vs 91.52 for the best variation-operator baseline on SDXL-Turbo.
- Paper: https://arxiv.org/abs/2610.15724 (arXiv preprint)
- Page: https://arxiv.org/abs/2610.15724

#### Discovering sensorimotor agency in cellular automata using diversity search — Gautier Hamon, Mayalen Etcheverry, Bert Wang-Chak Chan, Clément Moulin-Frier, Pierre-Yves Oudeyer (2025)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model
- Idea: Search a universe's rules for diversity, and creatures with a body and a sense of the world fall out.
- What: Searches Lenia-like cellular automata for environment rules that self-organise 'individuals' from nothing: localised structures that move, keep their integrity and react coherently to obstacles. Combining diversity search, curriculum learning and gradient descent, the method systematically found such primitive agents, which generalised to changes of scale, random updates and perturbations not seen during training.
- How: IMGEP goal sampling over creature positions with obstacles, differentiable Lenia rules optimised by backpropagation along a curriculum.
- Note: Diversity is measured in a hand-chosen goal space (positions), not a learned one; included for its striking open-ended results and video.
- Paper: https://doi.org/10.1126/sciadv.adp0834 (Science Advances 11(44)) doi:10.1126/sciadv.adp0834
- Video: https://www.youtube.com/watch?v=mSy4z8nDLno
- Page: https://developmentalsystems.org/sensorimotor-lenia/

#### Lluminate — Joel Simon (2025)
- Type: Tool / method · Access: In silico · Systems: Language model, Multimodal model
- Idea: Give an LLM Brian Eno's cards and a CLIP-space novelty score, and it keeps inventing.
- What: An open-source evolutionary algorithm that uses a reasoning LLM (o3-mini) to create and mutate artefacts, injects one of seven formal creative strategies (Oblique Strategies, conceptual blending, SCAMPER and others) into each prompt, and keeps the artefacts that are most novel in CLIP embedding space. Novelty is the average cosine distance to the three nearest neighbours; in a 60-generation run it rose quickly for 15 generations and then kept growing. Demonstrated on image prompts rendered with Flux-dev, p5.js clocks, shaders and web pages.
- How: Population loop: summarise population, sample a creative strategy, mutate or create with o3-mini, embed with CLIP, keep the most novel (k=3 nearest-neighbour cosine distance).
- Note: Artist-researcher's project write-up, not peer-reviewed; the date is inferred from experiment folders dated 3–4 March 2025.
- Page: https://www.joelsimon.net/lluminate
- Code: https://github.com/joel-simon/lluminate

#### Guiding Evolution of Artificial Life Using Vision-Language Models — Nikhil Baid, Hannah Erlebach, Paul Hellegouarch, Frederico Wieser (2025)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Multimodal model, Language model
- Idea: One model judges, another dreams up the next thing to become: a story of evolution written as it happens.
- What: ASAL++ adds a second foundation model to ASAL: after each round, Gemma-3 watches the simulation's visual history and proposes the next evolutionary target in words, so targets grow more complex over time. In Lenia, evolving towards one new prompt at a time gave more visual novelty, while evolving towards the whole sequence of prompts gave more coherent, interpretable evolutionary sequences.
- How: ASAL CLIP-alignment search in Lenia with Gemma-3 generating new target prompts from rollout videos (EST vs ETT strategies).
- Paper: https://arxiv.org/abs/2509.22447 (ALIFE 2025 (MIT Press))
- Page: https://arxiv.org/abs/2509.22447

#### Cultural Alien Sampler: Open-ended art generation balancing originality and coherence — Alejandro H. Artiles, Hiromu Yakura, Levin Brinkmann, Mar Canet Sola, … Iyad Rahwan (2025)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Language model, Vision model, Human
- Idea: Be coherent like an artist but atypical for the culture: a model of convention used to leave it.
- What: An open-ended art agent picks concept combinations using two GPT-2 models fine-tuned on WikiArt concepts: one scores whether concepts plausibly co-occur in an artwork, the other how typical the combination is within artists' bodies of work. It targets combinations that are coherent but culturally atypical; in a human evaluation (N = 100) it beat random selection and GPT-4o and matched art students on perceived originality and harmony.
- How: Concept selection scored by a Concept Coherence Model and a Cultural Context Model (fine-tuned GPT-2), prompts composed by GPT-4o, images from a text-to-image model, novelty fed back across iterations.
- Paper: https://arxiv.org/abs/2510.20849 (NeurIPS 2025 Creative AI Track)
- Page: https://arxiv.org/abs/2510.20849

#### Evolve to Inspire: Novelty Search for Diverse Image Generation — Alex Inch, Passawis Chaiyapattanaporn, Yuchen Zhu, Yuan Lu, … Davide Paglieri (2025)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Language model, Vision model
- Idea: Ask once, and let evolution keep asking differently until the images stop resembling each other.
- What: WANDER generates a diverse set of images from a single prompt by evolving the prompt itself: GPT-4o-mini mutates and recombines prompts, FLUX-dev renders them, and CLIP image embeddings measure novelty. 'Emitters' steer the search into distinct regions of prompt space; WANDER significantly outperformed evolutionary prompt-optimisation baselines on diversity, and the diversity score kept rising until about the 100th generation.
- How: Novelty search over natural-language prompts: LLM mutation and crossover, FLUX-dev generation, CLIP-embedding novelty, emitter-guided selection; diversity measured by Vendi score.
- Note: Workshop paper (NeurIPS 2025 GenProCC Workshop). Cites the Innovation Engine as its closest predecessor and Lluminate as concurrent work.
- Paper: https://arxiv.org/abs/2511.00686 (NeurIPS 2025 GenProCC Workshop)
- Page: https://arxiv.org/abs/2511.00686

#### Exploring Definitions of Quality and Diversity in Sonic Measurement Spaces — Björn Þór Jónsson, Çağrı Erdem, Stefano Fasciani, Kyrre Glette (2025)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Speech / audio model
- Idea: Let the map of sound be redrawn by what has already been found, so the search never settles.
- What: Asks how to define 'different' for sounds without imposing an expert's categories. High-dimensional audio features are projected by PCA or autoencoders onto the grid of a MAP-Elites search, and the projection is retrained at intervals as discoveries accumulate. Automatic behaviour spaces achieved significantly greater diversity than handcrafted ones, and dynamic reconfiguration prevented stagnation, with PCA most effective.
- How: MAP-Elites over CPPN + DSP-graph synthesisers, with behaviour descriptors from periodically retrained PCA or autoencoder projections of audio features.
- Paper: https://arxiv.org/abs/2512.02783 (arXiv preprint)
- Page: https://arxiv.org/abs/2512.02783

#### LVNS-RAVE: Diversified audio generation with RAVE and Latent Vector Novelty Search — Jinyue Guo, Anna-Maria Christodoulou, Balint Laczko, Kyrre Glette (2024)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Speech / audio model
- Idea: Wander a sound model's latent space and keep only what another model hears as new.
- What: Runs novelty search directly in the latent space of RAVE, a neural audio generator, and uses the embeddings of VGGish, a pretrained audio classifier, to judge how novel each sound is. Experiments with several pretrained RAVE models produced diversified, novel audio samples, and the mutation parameters give musicians control over how the generation process behaves.
- How: Latent Vector Novelty Search: mutate RAVE latent vectors, score novelty by distance in VGGish embedding space to an archive.
- Note: No openly licensed figure (arXiv HTML unavailable, ACM version not open) or author video found; the card shows the title.
- Paper: https://arxiv.org/abs/2404.14063 (GECCO 2024 Companion) doi:10.1145/3638530.3654432
- Page: https://arxiv.org/abs/2404.14063

#### OMNI-EPIC: Open-endedness via Models of human Notions of Interestingness with Environments Programmed in Code — Maxence Faldor, Jenny Zhang, Antoine Cully, Jeff Clune (2024)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Language model, Robot / body
- Idea: A model that knows what humans find interesting writes an endless sequence of new worlds in code.
- What: Extends OMNI so that foundation models write the code of each next environment and its reward function, choosing tasks that are learnable for the current agent and interesting (worthwhile and novel) relative to an archive of past tasks. In long runs it generated a branching tree of widely different tasks and variations of similar ones, and adapted task difficulty to reinforcement-learning agents' progress.
- How: Foundation models propose the next task, write its environment and reward code, and judge interestingness against an archive of learned and failed tasks; RL agents then train on it in simulation.
- Note: The artefacts here are tasks and worlds rather than images or sounds; included as the clearest case of a foundation model acting as the judge of novelty.
- Paper: https://arxiv.org/abs/2405.15568 (ICLR 2025)
- Page: https://omni-epic.vercel.app/

#### Open-Endedness is Essential for Artificial Superhuman Intelligence — Edward Hughes, Michael Dennis, Jack Parker-Holder, Feryal Behbahani, … Tim Rocktäschel (2024)
- Type: Review / perspective · Status: Preprint · Access: In silico · Systems: Language model
- Idea: Open-ended means: forever new, yet still learnable, to someone watching.
- What: A position paper from Google DeepMind authors that defines open-endedness relative to an observer: a system is open-ended if it keeps producing artefacts that are both novel and learnable to that observer. It argues that the ingredients are now in place to build such systems on top of foundation models, and examines the safety implications.
- How: Formal definition via an observer's predictive model and rate-distortion view, illustrated with examples; no experiments.
- Note: Context, not a system. Useful for the vocabulary (novelty × learnability) that later art-search papers adopt.
- Paper: https://arxiv.org/abs/2406.04268 (arXiv preprint)
- Page: https://arxiv.org/abs/2406.04268

#### Toward Artificial Open-Ended Evolution within Lenia using Quality-Diversity — Maxence Faldor, Antoine Cully (2024)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model
- Idea: Breed artificial creatures by asking only that each one look different, in a space the system learns itself.
- What: Leniabreeder combines quality-diversity algorithms with Lenia to evolve populations of lifelike, self-organising autonomous patterns. Diversity can be defined by hand (for example colour or speed) or unsupervised, as positions in the latent space of an autoencoder trained on the patterns themselves; the unsupervised runs showed sustained growth of diversity and complexity.
- How: MAP-Elites and AURORA in Lenia, with an encoder trained on pattern snapshots giving the unsupervised descriptors (mean latent trajectory).
- Paper: https://arxiv.org/abs/2406.04235 (ALIFE 2024)
- Video: https://leniabreeder.github.io/static/experiments/me/pos_linear_velocity_avg/video/0971.mp4
- Page: https://leniabreeder.github.io/

#### Automating the Search for Artificial Life with Foundation Models — Akarsh Kumar, Chris Lu, Louis Kirsch, Yujin Tang, … David Ha (2024)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Multimodal model, Vision model
- Idea: Let a foundation model watch simulated worlds and say which ones are new, and it maps the space of possible life.
- What: ASAL uses a vision-language foundation model (CLIP) to watch the videos of artificial-life simulations and search their parameters in three ways: for a target described in words, for simulations that keep producing novelty over time, and to illuminate a whole space of diverse simulations. Across Boids, Particle Life, Game of Life, Lenia and Neural Cellular Automata it discovered previously unseen Lenia and Boids lifeforms and cellular automata as open-ended as Conway's Game of Life.
- How: Search over simulation parameters with objectives computed in a vision-language embedding space: alignment with a text prompt, novelty over time within a rollout, and diversity across a set of simulations.
- Note: The clearest current example of searching a model's representation space for new artefacts. Code is open.
- Paper: https://arxiv.org/abs/2412.17799 (arXiv preprint)
- Page: https://pub.sakana.ai/asal/
- Code: https://github.com/SakanaAI/asal

#### OMNI: Open-endedness via Models of human Notions of Interestingness — Jenny Zhang, Joel Lehman, Kenneth Stanley, Jeff Clune (2023)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Language model
- Idea: A foundation model has absorbed what people find interesting; use it as the compass of open-ended search.
- What: Uses a foundation model as a 'model of interestingness': because it has read what humans write about what they find interesting or boring, it can judge which of countless learnable tasks are worthwhile and novel. Focusing an agent on tasks that are both learnable and interesting improved open-ended learning over uniform task sampling or learning progress alone.
- How: An LLM prompted with the list of mastered tasks picks which new tasks are interesting, combined with learning-progress curricula in Crafter, BabyAI and AI2-THOR.
- Paper: https://arxiv.org/abs/2306.01711 (ICLR 2024)
- Video: https://data.jennyzhangzt.com/omni_video.mp4
- Page: https://www.jennyzhangzt.com/omni/

#### ConceptLab: Creative Concept Generation using VLM-Guided Diffusion Prior Constraints — Elad Richardson, Kfir Goldberg, Yuval Alaluf, Daniel Cohen-Or (2023)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Multimodal model, Vision model
- Idea: Keep asking a VLM 'what does this look like?' and forbid the answer, until it looks like nothing that exists.
- What: Poses 'creative text-to-image generation': inventing a new member of a broad category, such as a pet unlike any existing pet. The concept is optimised in the output space of a diffusion prior under constraints that keep it in the category but away from known members; a question-answering vision-language model keeps naming what the result resembles and adds that as a new constraint, pushing towards ever more unique creations.
- How: Optimise a new concept in the output space of a diffusion prior under positive and adaptively added negative constraints, with a question-answering VLM proposing the negatives.
- Note: Not an evolutionary search, but the same logic in one optimisation: a model's representation of the known is used to steer away from it.
- Paper: https://arxiv.org/abs/2308.02669 (arXiv preprint)
- Video: https://kfirgoldberg.github.io/ConceptLab/static/figures/conceptlab.mp4
- Page: https://kfirgoldberg.github.io/ConceptLab/

#### Quality Diversity through Human Feedback: Towards Open-Ended Diversity-Driven Optimization — Li Ding, Jenny Zhang, Jeff Clune, Lee Spector, Joel Lehman (2023)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model, Human
- Idea: Ask people which images look alike, and learn the space in which to seek difference.
- What: Instead of hand-crafting the axes along which solutions should differ, QDHF learns them from human judgements of similarity, Applied to latent space illumination of a text-to-image diffusion model, it substantially increased the diversity of generated images, and users preferred the results.
- How: Diversity metrics progressively inferred from human similarity judgements, then used as the measures of a quality-diversity search over a diffusion model's latent space.
- Note: The project page named in the paper (liding.info/qdhf) did not resolve on 2026-12-21; the repository's preview card is used instead.
- Paper: https://arxiv.org/abs/2310.12103 (ICML 2024)
- Page: https://github.com/ld-ing/qdhf
- Code: https://github.com/ld-ing/qdhf

#### Quality-Diversity through AI Feedback — Herbie Bradley, Andrew Dai, Hannah Teufel, Jenny Zhang, … Joel Lehman (2023)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Language model
- Idea: When nobody can write down 'good' or 'different' for a poem, ask a language model to judge both.
- What: QDAIF runs quality-diversity search on creative writing, with language models both writing variations and judging quality and diversity (for example opinions, a story's genre or ending, and poetry). It covered more of the search space with high-quality samples than non-QD controls, and human evaluation showed reasonable agreement with the AI feedback.
- How: MAP-Elites with LMX (language-model crossover) for variation and LM prompts that score quality and place each text on diversity axes.
- Paper: https://arxiv.org/abs/2310.13032 (ICLR 2024)
- Video: https://qdaif.github.io/video/qdaif.mp4
- Page: https://qdaif.github.io/

#### Evolution through Large Models — Joel Lehman, Jonathan Gordon, Shawn Jain, Kamal Ndousse, … Kenneth O. Stanley (2022)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model
- Idea: A language model makes the kind of edits a human would, which turns evolution into a search through meaningful variations.
- What: Uses a code-trained language model as the mutation operator in genetic programming. Combined with MAP-Elites, ELM generated hundreds of thousands of working Python programs that build walking robots in the Sodarace domain, which the model had never seen in pre-training. The results were then used to train a new conditional model that outputs a suitable walker for a given terrain.
- How: MAP-Elites over Python programs, with code-trained LLMs proposing mutations; archive used to fine-tune a terrain-conditioned generator.
- Note: The LLM-as-variation-operator idea behind QDAIF, OMNI-EPIC, Lluminate and WANDER.
- Paper: https://arxiv.org/abs/2206.08896 (arXiv preprint)
- Page: https://openai.com/index/evolution-through-large-models/

#### Hierarchically Organized Latent Modules for Exploratory Search in Morphogenetic Systems — Mayalen Etcheverry, Clément Moulin-Frier, Pierre-Yves Oudeyer (2020)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model, Human
- Idea: Diversity is in the eye of the beholder, so give the search many eyes and let a person choose.
- What: Argues there is no single ground-truth 'interesting diversity': what counts depends on the observer. In Lenia, a single learned embedding biased what was discovered, so HOLMES grows a hierarchy of representation modules and steers exploration towards a user's preferences from a very small amount of feedback.
- How: A dynamic, modular architecture that learns a hierarchy of diverse representations without supervision, used as goal spaces for intrinsically motivated goal exploration in Lenia and steered by a little user feedback.
- Paper: https://arxiv.org/abs/2007.01195 (NeurIPS 2020 (oral))
- Page: https://mayalenE.github.io/holmes/

#### Intrinsically Motivated Discovery of Diverse Patterns in Self-Organizing Systems — Chris Reinke, Mayalen Etcheverry, Pierre-Yves Oudeyer (2019)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model
- Idea: Let the explorer learn its own picture of what counts as different, and it maps a world of artificial creatures.
- What: Frames the discovery of self-organising patterns in Lenia, a continuous Game of Life, as automated exploration. A goal-exploration algorithm samples target points in a representation of patterns and searches for parameters that reach them; the representation is learned on the fly by a deep autoencoder. It found diverse patterns as efficiently as a system pre-trained on a hand-made database of patterns identified by human experts.
- How: Population-based intrinsically motivated goal exploration (IMGEP) with an incrementally trained VAE goal space and CPPN initial states, in Lenia.
- Paper: https://arxiv.org/abs/1908.06663 (ICLR 2020)
- Page: https://automated-discovery.github.io/

#### Understanding Innovation Engines: Automated Creativity and Improved Stochastic Optimization via Deep Learning — Anh Nguyen, Jason Yosinski, Jeff Clune (2016)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model
- Idea: Novelty measured in a trained network's eyes is interesting novelty, not static.
- What: Proposes the Innovation Engine: novelty search in which the hand-made behavioural distance is replaced by a deep network that recognises interesting differences between artefacts. In image space this means the search is pushed to produce new kinds of images (churches, mosques, obelisks) rather than new pixel noise. The journal paper expands the GECCO 2015 conference version and argues the approach could automate endless streams of interesting solutions, including art.
- How: A simplified Innovation Engine in image space: a DNN trained to recognise image categories acts as the judge inside a diversity-generating evolutionary algorithm (MAP-Elites).
- Note: Conference version: 'Innovation Engines', GECCO 2015 (doi:10.1145/2739480.2754703). The direct ancestor of WANDER, Lluminate and ASAL. No openly licensed image found; the card shows the title.
- Paper: https://doi.org/10.1162/EVCO_a_00189 (Evolutionary Computation 24(3)) doi:10.1162/EVCO_a_00189
- Page: https://doi.org/10.1162/EVCO_a_00189

#### Deep Neural Networks are Easily Fooled: High Confidence Predictions for Unrecognizable Images — Anh Nguyen, Jason Yosinski, Jeff Clune (2015)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model
- Idea: Let a classifier be the only judge, and evolution finds images it loves that no human would name.
- What: Evolutionary search (MAP-Elites with CPPN-encoded images) was run against an ImageNet classifier (AlexNet) to produce images the network labels with 99.99% confidence as a given class, though humans see only patterns. The authors submitted a selection of the evolved images to a selective art competition at the University of Wyoming Art Museum, where they were accepted and displayed.
- How: MAP-Elites over ImageNet classes, with the DNN's class confidence as fitness, using CPPN (indirect) and direct image encodings, plus gradient ascent.
- Note: A by-product of this study became the Innovation Engine (next entry): the same loop, read as a machine for producing diverse, recognisable images.
- Paper: https://doi.org/10.1109/CVPR.2015.7298640 (CVPR 2015) doi:10.1109/CVPR.2015.7298640
- Video: https://www.youtube.com/watch?v=M2IebCN9Ht4
- Page: https://anhnguyen.me/project/fooling/

#### Abandoning Objectives: Evolution Through the Search for Novelty Alone — Joel Lehman, Kenneth O. Stanley (2011)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Robot / body
- Idea: Stop aiming at the goal; reward whatever is new, and the goal is often found on the way.
- What: The founding paper of novelty search. Instead of rewarding progress towards a goal, the algorithm rewards behaviour that differs from what has been seen before, measured as distance to behaviours seen before. Because there are only so many simple behaviours, the search drifts towards increasing complexity. On deceptive maze-navigation and biped-walking tasks, searching for novelty alone outperformed objective-driven search.
- How: Evolutionary search in which fitness is replaced by behavioural novelty, measured in a hand-designed behaviour space against previously seen behaviours.
- Note: Context for this sub-field: here the behaviour space is hand-designed. Every later entry replaces it with a learned representation (a classifier, CLIP, a VLM). No openly licensed image or author video found; the card shows the title.
- Paper: https://doi.org/10.1162/EVCO_a_00025 (Evolutionary Computation) doi:10.1162/EVCO_a_00025
- Page: https://doi.org/10.1162/EVCO_a_00025

### Brain-guided generation

Images, sounds and stimuli generated to drive a chosen brain region or neuron, using encoding models of cortex as the objective.

#### BrainACTIV: Identifying visuo-semantic properties driving cortical selectivity using diffusion-based image manipulation — Diego Garcia Cerdas, Christina Sartzetaki, Magnus Petersen, Gemma Roig, … Iris I. A. Groen (2025)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Human, Brain model, Vision model
- Idea: Don't paint from scratch for the brain: take one photo and nudge it up or down a region's preference.
- What: Earlier brain-optimised synthesis makes one image at a time, with nothing to compare it to. BrainACTIV (Brain Activation Control Through Image Variation) instead starts from a real reference image and uses pretrained diffusion models to push it towards higher or lower predicted activity in a target cortical region while keeping its structure. The edits modulate predicted fMRI responses, agree with the known preferred categories of established regions, and sharpen differences between regions that prefer the same category.
- How: Brain-optimised CLIP embeddings condition a diffusion model, with SDEdit initial latents from the reference image to retain low-level structure.
- Note: ICLR 2025 (bioRxiv preprint Oct 2024). No openly licensed figure or project page found, so the card has no image.
- Paper: https://proceedings.iclr.cc/paper_files/paper/2025/hash/19741c617c87a25627682e5714af1501-Abstract-Conference.html (ICLR 2025) doi:10.1101/2024.10.29.620889
- Page: https://proceedings.iclr.cc/paper_files/paper/2025/hash/19741c617c87a25627682e5714af1501-Abstract-Conference.html

#### MindSimulator: Exploring Brain Concept Localization via Synthetic FMRI — Guangyin Bao, Qi Zhang, Zixuan Gong, Zhuojia Wu, Duoqian Miao (2025)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Human, Brain model, Vision model
- Idea: Run the localiser experiment inside a simulated brain, for any concept you can show.
- What: Instead of generating images for the brain, MindSimulator generates brain data for images. A generative model learns the distribution of fMRI activity conditioned on concept-oriented visual stimuli, so large sets of simulated recordings can be produced for any concept. Using these synthetic recordings, the authors localise several well-studied concept-selective regions, validate them against empirical findings, and propose candidates for new concept-selective regions.
- How: fMRI autoencoder aligned to a pretrained visual representation space, with a generative model that samples synthetic fMRI for concept images; regions found by statistics on the synthetic data.
- Note: ICLR 2025. No open figure licence (arXiv default licence) and no project page found, so the card has no image.
- Paper: https://arxiv.org/abs/2503.02351 (ICLR 2025)
- Page: https://iclr.cc/virtual/2025/poster/27898

#### BrainSCUBA: Fine-Grained Natural Language Captions of Visual Cortex Selectivity — Andrew F. Luo, Margaret M. Henderson, Michael J. Tarr, Leila Wehbe (2024)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Human, Brain model, Multimodal model, Language model
- Idea: Instead of a picture of what a voxel wants, ask for a sentence, then paint the sentence.
- What: BrainSCUBA writes a caption for every voxel: it projects an fMRI encoder's voxel weights into CLIP's embedding space and uses a pretrained language model to describe the images predicted to drive that voxel most. The captions reproduce known category preferences across higher visual cortex, and feeding them to a text-to-image model yields new images that are semantically coherent and highly activating in the model. Exploring the distribution of 'person' captions, the authors found fine-grained semantic selectivity inside body-selective areas.
- How: CLIP-based voxel-wise fMRI encoder, projection of its weights onto natural-image embeddings, captioning with a pretrained language model, then text-conditioned image synthesis.
- Note: Same group as BrainDiVE (luo-2023-braindive, already in alignment › tuning). ICLR 2024.
- Paper: https://arxiv.org/abs/2310.04420 (ICLR 2024)
- Page: https://iclr.cc/virtual/2024/poster/17893

#### Most discriminative stimuli for functional cell type clustering — Max F. Burg, Thomas Zenkel, Michaela Vystrčilová, Jonathan Oesterle, … Alexander S. Ecker (2024)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Mouse, Macaque, Other animals, Brain model
- Idea: Generate the picture that sorts neurons into kinds: a stimulus as a fingerprint.
- What: Instead of the image that excites one neuron most, this method synthesises the image that best tells groups of neurons apart. It alternates stimulus optimisation on a digital-twin model with reassignment of neurons to clusters, like expectation-maximisation, and recovers functional cell types in mouse retina, marmoset retina and macaque V4. The resulting most discriminative stimuli (MDS) are interpretable and can classify cell types on the fly in new experiments without showing a large natural-image set.
- How: EM-like loop of gradient-based stimulus synthesis on predictive (digital twin) models and cluster reassignment, tested on three datasets across species.
- Note: ICLR 2024. Built on existing invasive recordings and calcium imaging; synthesis is in silico.
- Paper: https://arxiv.org/abs/2401.05342 (ICLR 2024)
- Page: https://proceedings.iclr.cc/paper_files/paper/2024/hash/61370b118cd3dcf949f0803ae2d649e0-Abstract-Conference.html

#### Human brain responses are modulated when exposed to optimized natural images or synthetically generated images — Zijin Gu, Keith Jamison, Mert R. Sabuncu, Amy Kuceyeski (2023)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Brain model, Vision model
- Idea: Personalised brain models make personalised super-stimuli: your own model knows what drives your face area.
- What: The NeuroGen team put brain-optimised images back into the scanner. Encoding models trained on the Natural Scenes Dataset picked natural images and generated synthetic ones predicted to drive face and body regions, which were shown to six new volunteers. Images predicted to be maximal did evoke higher responses than images predicted to be average, the gain grew with encoding-model accuracy, and synthetic images from a person's own encoding model drove their face areas harder than images made from group or other people's models; the anterior temporal face area favoured synthetic over natural images in both experiments.
- How: Two prospective fMRI experiments (6 participants) with natural images selected and synthetic images generated (NeuroGen) from group-level and individual encoding models.
- Note: Small sample (six participants); the face regions show the clearest effects.
- Paper: https://doi.org/10.1038/s42003-023-05440-7 (Communications Biology) doi:10.1038/s42003-023-05440-7
- Page: https://doi.org/10.1038/s42003-023-05440-7

#### Energy Guided Diffusion for Generating Neurally Exciting Images — Paweł A. Pierzchlewicz, Konstantin F. Willeke, Arne F. Nix, … Fabian H. Sinz (2023)
- Type: Paper · Status: Peer-reviewed · Access: Invasive · Systems: Macaque, Brain model, Vision model
- Idea: Let a diffusion model keep the images natural while a neuron model says 'more like this'.
- What: Most exciting inputs (MEIs) made by plain gradient ascent tend to overfit deep models of higher visual areas. EGG (energy guidance) instead steers a pretrained diffusion model with a learned model of macaque V4 neurons, introduced here with a new attention readout that beats a task-driven ResNet at predicting responses. For V4 models, EGG's single-neuron MEIs generalised better across architectures than gradient ascent while needing 4.7x less compute, and the same framework produced most exciting natural images and reconstructions.
- How: Data-driven CNN core with attention readout trained on V4 recordings; its predicted activity acts as an energy that guides sampling of a pretrained diffusion model, with no retraining.
- Note: NeurIPS 2023. Uses macaque V4 recordings (invasive); the images themselves are generated in silico. Follows Walker et al.'s inception loops (walker-2019-inception-loops).
- Paper: https://proceedings.neurips.cc/paper_files/paper/2023/hash/67226725b09ca9363637f63f85ed4bba-Abstract-Conference.html (NeurIPS 2023) doi:10.1101/2023.05.18.541176
- Page: https://proceedings.neurips.cc/paper_files/paper/2023/hash/67226725b09ca9363637f63f85ed4bba-Abstract-Conference.html
- Code: https://github.com/sinzlab/energy-guided-diffusion

#### NeuroGen: Activation optimized image synthesis for discovery neuroscience — Zijin Gu, Keith W. Jamison, Meenakshi Khosla, Emily J. Allen, … Amy Kuceyeski (2022)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Human, Brain model, Vision model
- Idea: Treat a brain encoding model as the critic and a GAN as the painter: let the brain model ask for the picture.
- What: NeuroGen chains an fMRI-trained encoding model of human visual cortex (deepnet-fwRF, fitted to the Natural Scenes Dataset) to the BigGAN-deep image generator, and searches the generator for images predicted to produce a chosen activation pattern, such as maximal response in the fusiform face area. A handful of synthetic images was enough to expose and amplify differences between regions and between individuals, which the authors then confirmed in several thousand measured natural-image responses. It also produced images predicted to reach regional response patterns that no best-matching natural image could reach.
- How: Encoding model (deepnet-fwRF) trained on NSD fMRI, concatenated with BigGAN-deep, whose inputs are optimised so the predicted regional response hits a target.
- Note: In silico: responses are predicted, not measured; the follow-up with new fMRI scans is gu-2023-human-brain-responses-modulated. Related existing entries: luo-2023-braindive and bashivan-2019-neural-population-control (alignment › tuning).
- Paper: https://doi.org/10.1016/j.neuroimage.2021.118812 (NeuroImage) doi:10.1016/j.neuroimage.2021.118812
- Page: https://arxiv.org/abs/2105.07140

#### Brain-Computer Interface for Generating Personally Attractive Images — Michiel Spapé, Keith M. Davis, Lauri Kangassalo, Niklas Ravaja, … Tuukka Ruotsalo (2021)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Vision model
- Idea: Beauty in the brain of the beholder: a generator learns your taste from your EEG.
- What: A GAN produced hundreds of artificial portraits that were shown one by one to 30 volunteers, who simply attended to the faces they found attractive while EEG was recorded; no button presses. The brain responses were used to find each person's preferences in the GAN's latent space and to generate new faces for them. In a double-blind test against matched controls, the new images matched the participants' preferences with over 80% accuracy, according to the University of Helsinki release.
- How: EEG responses to GAN faces used to infer each person's attractiveness preferences in the latent space; personalised faces generated and evaluated double-blind.
- Note: Participant count and accuracy come from the university press release; the IEEE paper is open access (CC BY). Brain-guided generation of personal taste, bridging this sub-field and 'taste'.
- Paper: https://doi.org/10.1109/TAFFC.2021.3059043 (IEEE Transactions on Affective Computing) doi:10.1109/TAFFC.2021.3059043
- Video: https://www.youtube.com/watch?v=5HHzLPPoFmE
- Page: https://www.helsinki.fi/en/news/technology/beauty-brain-beholder-ai-generates-personally-attractive-images-reading-brain-data

#### Computational models of category-selective brain regions enable high-throughput tests of selectivity — N. Apurva Ratan Murty, Pouya Bashivan, Alex Abate, James J. DiCarlo, Nancy Kanwisher (2021)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Vision model, Brain model
- Idea: If you can predict a brain region, you can ask it what it likes best, across millions of images and beyond them.
- What: Neural-network encoding models of the fusiform face area, parahippocampal place area and extrastriate body area, fitted to about 10 hours of fMRI per participant in four people, predicted responses to new images better than descriptive models and better than human experts (overall accuracy 0.82 vs 0.77 for experts). The models were then used to screen about 3.5 million images and to synthesise images with BigGAN predicted to drive each region hardest. Every top-predicted image was an unambiguous face, place or body, a strong test that supports domain specificity.
- How: ANN encoding models (60 candidates compared) mapped to fROI responses, used to screen ImageNet, Places2 and VGGFace2 and to drive BigGAN synthesis.
- Paper: https://doi.org/10.1038/s41467-021-25409-6 (Nature Communications) doi:10.1038/s41467-021-25409-6
- Page: https://doi.org/10.1038/s41467-021-25409-6

#### XDream: Finding preferred stimuli for visual neurons using generative networks and gradient-free optimization — Will Xiao, Gabriel Kreiman (2020)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Vision model, Brain model
- Idea: Evolve a picture for a neuron, no gradients needed: the same loop works on silicon and on cortex.
- What: XDream couples an image generator with a gradient-free optimiser (a genetic algorithm) in a closed loop to evolve images that a target neuron prefers, the method used with macaque cortex in Ponce et al. 2019. Here it is tested systematically on ConvNet units standing in for neurons: it finds preferred features without prior knowledge, generalises across layers, architectures and training regimes, beats brute-force search and often beats exhaustive sampling of more than 1 million images. It is released as open-source Python code.
- How: Image generator plus genetic algorithm, evaluated on in silico ConvNet units across layers, architectures, initialisations and optimisers.
- Note: Companion to the macaque experiment already in the gallery: ponce-2019-xdream-evolving-images.
- Paper: https://doi.org/10.1371/journal.pcbi.1007973 (PLOS Computational Biology) doi:10.1371/journal.pcbi.1007973
- Page: https://doi.org/10.1371/journal.pcbi.1007973

#### Neuroadaptive modelling for generating images matching perceptual categories — Lauri Kangassalo, Michiel Spapé, Tuukka Ruotsalo (2020)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Vision model
- Idea: Your brain's quiet 'that one' steers a generator through its space, without a click.
- What: Participants watched a stream of photorealistic GAN faces while focusing on a category such as old or young, smiling or not. Their EEG responses to each face were used as feedback to update a model of what they were looking for, and the GAN then generated new faces from that model. In a double-blind follow-up the participants judged the generated images as matching the intended category.
- How: EEG responses to a stream of GAN faces used as relevance feedback to update an intent model in the GAN latent space; new images generated and evaluated double-blind.
- Note: Brain-guided search of a generator's latent space with a live human brain (non-invasive EEG) as the objective, rather than an encoding model.
- Paper: https://doi.org/10.1038/s41598-020-71287-1 (Scientific Reports) doi:10.1038/s41598-020-71287-1
- Video: https://www.youtube.com/watch?v=HK_MH4w9WvU
- Page: https://www.helsinki.fi/en/news/artificial-intelligence/computer-predicts-your-thoughts-creating-images-based-them

### Machine taste & aesthetic judgement

How models represent beauty, preference and creativity, how that compares with human brains, and what it does to culture.

#### Visual Aesthetic Benchmark: Can Frontier Models Judge Beauty? — Yichen Feng, Yuetai Li, Chunjiang Liu, Yuanyuan Chen, … Zhangchen Xu (2026)
- Type: Dataset · Status: Preprint · Access: In silico · Systems: Multimodal model, Human
- Idea: Ask a model which of these is the most beautiful, not how beautiful this is, and the gap with experts opens wide.
- What: Scoring one image at a time misses how experts actually judge: in a study with eight expert annotators, score-derived rankings agreed poorly with their direct comparisons. VAB instead asks models to pick the best and worst from sets of images with matched subject matter: 400 tasks and 1,195 images across fine art, photography and illustration, labelled by 10 expert judges each. Across 20 frontier multimodal models and six reward models, the best system got both best and worst right, robustly across orderings, in only 26.5% of tasks against 68.9% for human experts.
- How: Set-based comparative benchmark with expert consensus labels; evaluation across candidate permutations; fine-tuning a 35B model on 2,000 expert examples.
- Note: Fine-tuning a 35B model on 2,000 expert examples brought it close to a 397B open-weight model. Dataset on Hugging Face (gated, CC BY-NC 4.0).
- Paper: https://arxiv.org/abs/2605.12684 (arXiv preprint)
- Page: https://arxiv.org/abs/2605.12684
- Data: https://huggingface.co/datasets/BakeLab/Visual-Aesthetic-Benchmark

#### Generative AI Produces and Transmits Beauty Bias — AJ Alvero, Deepak Varuvel Dennison, Alexandra Crespin, Heeyon Kim, … (2026)
- Type: Paper · Status: Preprint · Systems: Vision model, Human
- Idea: Generators carry a built-in taste for beauty, and it raises the bar real people are judged against.
- What: The authors audited 27 text-to-image generators released between 2022 and 2026 with prompts that never mention beauty, comparing 51,300 generated faces with 160,196 photographs of real people. Human raters (550) judged the faces from all 23 rated generators as more attractive than photographs, 37% of female-prompted faces outscored the median professional fashion model, and groups associated with darker skin received lower scores. In a preregistered hiring experiment (N = 570), seeing attractive AI faces lowered the hireability and trustworthiness of the same real candidates.
- How: Audit of 27 generators with three automated attractiveness measures plus human ratings, and a preregistered hiring simulation.
- Paper: https://arxiv.org/abs/2610.22553 (arXiv preprint)
- Page: https://arxiv.org/abs/2610.22553

#### Whose Taste Is It Anyway? How Visual Preference Models Represent Individuals — Selin Dursun, Mian Irtiza Aftab, Safi Ullah, Dünya Baradari, Pattie Maes (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Human, Multimodal model
- Idea: Your taste is a small signal: models can catch it, but only if the evidence is organised well.
- What: Can a visual model learn one person's taste from a few judgments? Re-analysing PAMELA aesthetic ratings and TASTE designer rankings, the authors find that personal models beat task-specific population references on pairwise prediction by 5.2 percentage points on PAMELA and 2.3 on TASTE, with benefits varying across people. How judgments are grouped matters: regrouping the same recorded judgments into tighter comparison sets lowered both repeatability and accuracy, and an exploratory study with 58 participants found person-specific information in written taste profiles.
- How: Secondary analyses of PAMELA and TASTE with personal versus population preference models, repeatability measures and a written-profile evaluation.
- Note: Very recent preprint (December 2026); senior author Pattie Maes.
- Paper: https://arxiv.org/abs/2612.05377 (arXiv preprint)
- Page: https://arxiv.org/abs/2612.05377

#### SPARK: From foundation-model representations to controllable feedback for creative ideation — Jung Han Shin, Sang Ah Lee, Soyeon Jun (2026)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model, Human
- Idea: Read a model's sense of originality, then use it to suggest where a person has not looked yet.
- What: SPARK turns a language model's internal judgement of creative ideas into feedback. It scores a person's ideas from the model's representations, maps the score onto sparse-autoencoder features, and retrieves example cues linked to features the person has not used yet. In the Alternative Uses Task it predicted human originality; across three human experiments real-time scoring raised originality, and people shifted their next ideas toward the cues they were shown.
- How: Linear readout projected onto frozen SAE features and a coactivation graph; three human experiments, with extensions to word association and short stories.
- Note: The cues steer people as well as help them: ideas moved toward what was shown. arXiv default licence, so no figure is shown.
- Paper: https://arxiv.org/abs/2612.36348 (arXiv preprint)
- Page: https://arxiv.org/abs/2612.36348

#### The perceptual primacy of feeling: Affectless visual machines explain a majority of variance in human visually evoked affect — Colin Conwell, Daniel Graham, Chelsea Boccagno, Edward A. Vessel (2025)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Human, Vision model
- Idea: Much of what we feel when we look, and whether we find it beautiful, is already in the features of a machine that feels nothing.
- What: 180 deep networks trained only on standard computer-vision tasks, with no affect data and no extra training, were linearly decoded to predict human ratings of arousal, valence and beauty for objects, faces, landscapes and art across two datasets. Purely perceptual models explained a majority of the explainable variance in average ratings of all three. Comparisons between layers and between random, category-supervised and self-supervised models point to rich, preconceptual abstraction learned from diverse visual experience as the driver.
- How: Linear decoding of human affect ratings from features of 180 pretrained vision models, decoding them the way neuroscientists decode neural recordings.
- Paper: https://doi.org/10.1073/pnas.2306025121 (PNAS) doi:10.1073/pnas.2306025121
- Page: https://doi.org/10.1073/pnas.2306025121

#### We're Different, We're the Same: Creative Homogeneity Across LLMs — Emily Wenger, Yoed Kenett (2025)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Language model, Human
- Idea: Different models, same imagination: the homogeneity is in LLMs as a species.
- What: Is the narrowing of creative output a quirk of one chatbot, or of LLMs in general? Wenger and Kenett elicited answers to standardised creativity tests from humans and from a broad set of LLMs and compared population-level diversity. LLM responses were much more similar to other LLMs' responses than human responses were to each other, even after controlling for response structure, suggesting that switching models will not restore diversity.
- How: Standardised creativity tests given to humans and a broad set of LLMs; population-level response diversity compared.
- Note: No openly licensed figure could be extracted from the arXiv page, so the card has no image.
- Paper: https://arxiv.org/abs/2501.19361 (arXiv preprint)
- Page: https://arxiv.org/abs/2501.19361

#### The human-authorship halo: attribution bias in literary style evaluation by humans and AI — Wouter Haverals, Meredith Martin (2025)
- Type: Paper · Status: Preprint · Systems: Human, Language model
- Idea: Machine critics have learned our prejudice against machine art, and they hold it more strongly than we do.
- What: Using Raymond Queneau's Exercises in Style, 556 people and 13 AI models judged passages by Queneau or by GPT-4 under blind, correctly labelled and swapped labels. Both showed a pro-human attribution bias, but the models' bias was 2.5 times stronger (+34.3 percentage points against +13.7 for humans), and a 14 x 14 matrix of AI evaluators and creators confirmed it (+25.8 points). Labels even made evaluators invert their criteria, praising or faulting identical features depending on who supposedly wrote them.
- How: Two controlled experiments with blind, accurate and counterfactual authorship labels; human raters and 13-14 AI evaluators.
- Note: Earlier arXiv version was titled 'Everyone prefers human writers, including AI'.
- Paper: https://arxiv.org/abs/2510.08831 (arXiv preprint)
- Page: https://arxiv.org/abs/2510.08831

#### Homogenization Effects of Large Language Models on Human Creative Ideation — Barrett R. Anderson, Jash Hemant Shah, Max Kreminski (2024)
- Type: Paper · Status: Peer-reviewed · Systems: Human, Language model
- Idea: Everyone gets more ideas, and everyone's ideas look more alike.
- What: In a 36-participant comparative study, people generated ideas for divergent-thinking tasks with ChatGPT or with an alternative creativity support tool. With ChatGPT, different users produced less semantically distinct ideas from one another, as the homogenisation hypothesis predicted, even though each user generated more and more detailed ideas. ChatGPT users also felt less responsible for the ideas they produced.
- How: Within-subjects comparison of ChatGPT and a non-LLM creativity support tool on Torrance-style tasks; homogenisation measured by embedding similarity across users.
- Note: ACM Creativity & Cognition 2024, Best Paper (per the senior author's publication page); cited via arXiv.
- Paper: https://arxiv.org/abs/2402.01536 (ACM Creativity & Cognition 2024)
- Page: https://arxiv.org/abs/2402.01536

#### Integrative processing in artificial and biological vision predicts the perceived beauty of natural images — Sanjeev Nara, Daniel Kaiser (2024)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Vision model
- Idea: Images feel beautiful when the visual system can fold their parts into one whole.
- What: Nara and Kaiser measure how much a deep network integrates an image: how far its response to the whole scene deviates from the average of its responses to the parts. This integration score in a VGG16 trained on scenes predicted beauty ratings of natural images across four studies with different stimuli and designs. A complementary fMRI study found that integrative processing in human scene-selective cortex (PPA) likewise predicts perceived beauty.
- How: Whole-versus-parts activation deviation in a scene-trained VGG16, related to beauty ratings in four behavioural studies, plus the same analysis on fMRI patterns.
- Paper: https://doi.org/10.1126/sciadv.adi9294 (Science Advances) doi:10.1126/sciadv.adi9294
- Page: https://doi.org/10.1126/sciadv.adi9294

#### Generative AI enhances individual creativity but reduces the collective diversity of novel content — Anil R. Doshi, Oliver P. Hauser (2024)
- Type: Paper · Status: Peer-reviewed · Systems: Human, Language model
- Idea: Machine ideas raise each writer's ceiling while lowering the variety of the whole library.
- What: In an online experiment, 293 writers wrote short stories either alone or with access to one or five story ideas from GPT-4, and 600 evaluators rated the results. AI ideas made stories more creative, better written and more enjoyable, most of all for less creative writers (novelty up 8.1% with five ideas). But AI-assisted stories were more similar to each other than stories written by humans alone: individually better, collectively narrower, a social dilemma.
- How: Online randomised experiment with three conditions (human only, one GPT-4 idea, five GPT-4 ideas); evaluator ratings and embedding similarity between stories.
- Paper: https://doi.org/10.1126/sciadv.adn5290 (Science Advances) doi:10.1126/sciadv.adn5290
- Page: https://doi.org/10.1126/sciadv.adn5290

#### Using Multimodal Deep Neural Networks to Disentangle Language from Visual Aesthetics — Colin Conwell, Christopher Hamblin, Chelsea Boccagno, David Mayo, … Andrei Barbu (2024)
- Type: Paper · Status: Preprint · Access: In silico · Systems: Human, Vision model, Multimodal model, Language model
- Idea: Beauty may live below words: vision-only features predict it almost as well as anything with language.
- What: How much of finding an image beautiful is perception we cannot put into words, and how much is knowledge we can? The authors predict human beauty ratings of natural images by linear decoding from unimodal vision models, language-aligned vision models and language models. Unimodal vision models (e.g. SimCLR) account for the vast majority of explainable variance, language-aligned models (e.g. SLIP) add small gains, and captions generated through GPT-2 add nothing further.
- How: Controlled comparisons of SimCLR, SLIP and CLIPCap/GPT-2 features with linear regression onto beauty ratings.
- Paper: https://arxiv.org/abs/2410.23603 (arXiv preprint)
- Page: https://arxiv.org/abs/2410.23603

#### Neural mechanisms underlying the hierarchical construction of perceived aesthetic value — Kiyohito Iigaya, Sanghyun Yi, Iman A. Wahle, Sandy Tanwisuth, … John P. O'Doherty (2023)
- Type: Paper · Status: Peer-reviewed · Access: Non-invasive · Systems: Human, Vision model
- Idea: The brain builds 'I like it' like a deep network does: features first, value last.
- What: Six participants each rated 1,000 different paintings over four days of fMRI scanning. Aesthetic value appeared to be built hierarchically: low- and high-level features were represented across early and late visual cortex and into parietal and lateral prefrontal cortex, which then fed an overall value signal in medial prefrontal cortex. These brain-wide computations resembled those of a deep convolutional network (VGG-16) adapted to predict the ratings.
- How: Dense-sampling fMRI (6 people × 1,000 paintings), linear feature summation model and VGG-16 features related to voxel responses and functional coupling.
- Note: Figure shows Jean Metzinger's Portrait of Albert Gleizes (public domain; RISD Museum), as credited in the paper. Data and code at github.com/kiigaya/Art.
- Paper: https://doi.org/10.1038/s41467-022-35654-y (Nature Communications) doi:10.1038/s41467-022-35654-y
- Page: https://doi.org/10.1038/s41467-022-35654-y
- Data: https://github.com/kiigaya/Art

#### ImageReward: Learning and Evaluating Human Preferences for Text-to-Image Generation — Jiazheng Xu, Xiao Liu, Yuchen Wu, Yuxuan Tong, … Yuxiao Dong (2023)
- Type: Model · Status: Preprint · Access: In silico · Systems: Multimodal model, Human
- Idea: Once taste is a differentiable score, generators can be trained to climb it.
- What: ImageReward is a general-purpose reward model of human preference for text-to-image generation, trained on 137k expert comparisons gathered with a systematic rating-and-ranking pipeline. In human evaluation it outperformed existing scoring models and metrics. The authors also introduce Reward Feedback Learning (ReFL), which tunes diffusion models directly against the scorer.
- How: Reward model trained on expert ratings and rankings of generated images; ReFL fine-tunes latent diffusion models against the reward.
- Paper: https://arxiv.org/abs/2304.05977 (arXiv preprint)
- Page: https://arxiv.org/abs/2304.05977
- Code: https://github.com/THUDM/ImageReward

#### Pick-a-Pic: An Open Dataset of User Preferences for Text-to-Image Generation — Yuval Kirstain, Adam Polyak, Uriel Singer, Shahbuland Matiana, … Omer Levy (2023)
- Type: Dataset · Status: Preprint · Access: In silico · Systems: Multimodal model, Human
- Idea: Collect taste where it happens, in people's clicks, and turn it into a reward a model can chase.
- What: Human preference data for image generators used to be locked inside companies. The authors built a web app where people generate images and pick the one they prefer, creating Pick-a-Pic, a large open dataset of prompts and real users' choices. A CLIP-based scorer trained on it, PickScore, predicts human preferences better than other automatic metrics and correlates better with human rankings of models; it can also improve existing generators by re-ranking their outputs.
- How: Web app logging pairwise preferences over generated images; CLIP fine-tuned with a preference objective to give PickScore.
- Paper: https://arxiv.org/abs/2305.01569 (arXiv preprint)
- Page: https://arxiv.org/abs/2305.01569

#### LAION-Aesthetics — Christoph Schuhmann, Romain Beaumont (LAION) (2022)
- Type: Model · Access: In silico · Systems: Multimodal model, Human
- Idea: A one-layer judge of beauty, sitting upstream of Stable Diffusion, quietly set the taste of a generation of models.
- What: LAION's aesthetic predictor is a simple linear model on CLIP ViT-L/14 image embeddings, trained to predict how much people like an image on a 1-10 scale. Version 2 was trained on 176,000 SAC ratings, 15,000 rated LAION-Logos and about 250,000 AVA photos, then used to filter LAION-5B into subsets such as 600M pairs with score 5 or more, 12M with 6 or more and 625K with 6.5 or more. The score-5 subset was used to train Stable Diffusion V1, so this small model's taste shaped what a generation of image generators learned.
- How: Linear regression on CLIP ViT-L/14 embeddings trained on SAC, LAION-Logos and AVA ratings; applied to 2.37B English-caption LAION images.
- Note: Project blog, not a peer-reviewed paper. The ratings behind it come from a particular online community (SAC) and photo-contest site (AVA), so its notion of beauty is narrow.
- Page: https://laion.ai/blog/laion-aesthetics/
- Code: https://github.com/christophschuhmann/improved-aesthetic-predictor

#### CLIP knows image aesthetics — Simon Hentschel, Konstantin Kobs, Andreas Hotho (2022)
- Type: Paper · Status: Peer-reviewed · Access: In silico · Systems: Multimodal model, Human
- Idea: Language supervision taught CLIP style, not just content, so it already has an aesthetic sense.
- What: Image aesthetic assessment usually fine-tunes an ImageNet classifier, but content classification may discard what matters for aesthetics, such as composition, lighting and style. The authors show that CLIP, trained with natural-language supervision, is a better base: prompts alone let CLIP judge aesthetics without training, a linear regression on CLIP features beats one on ImageNet features on the AVA dataset, and fine-tuned CLIP converges in a fraction of the epochs and outperforms a fine-tuned ImageNet model.
- How: Three steps on AVA: prompt engineering converted to a scalar score, linear probe on CLIP image features, full fine-tuning, each compared against an ImageNet ViT.
- Note: Explains why CLIP-based aesthetic scorers such as the LAION aesthetic predictor (laion-2022-aesthetics-predictor) work.
- Paper: https://doi.org/10.3389/frai.2022.976235 (Frontiers in Artificial Intelligence) doi:10.3389/frai.2022.976235
- Page: https://doi.org/10.3389/frai.2022.976235

#### Aesthetic preference for art can be predicted from a mixture of low- and high-level visual features — Kiyohito Iigaya, Sanghyun Yi, Iman A. Wahle, Koranis Tanwisuth, John P. O'Doherty (2021)
- Type: Paper · Status: Peer-reviewed · Systems: Human, Vision model
- Idea: Taste in art looks like a weighted sum over features a vision network already has.
- What: Can liking a painting be predicted from what is in the image? Iigaya and colleagues show that people's ratings of paintings can be explained by a weighted mix of low-level and high-level visual features, within and across individuals, using a common set of interpretable features. The same features emerge hierarchically inside a deep convolutional network trained only to recognise objects.
- How: Online ratings of paintings, a linear feature summation model, and a DCNN trained on object recognition whose layers are probed for the same features.
- Note: The fMRI follow-up is iigaya-2023-hierarchical-aesthetic-value. Accompanied by a News & Views, 'Beauty is in the eye of the machine' (Zhang & Kreiman 2021).
- Paper: https://doi.org/10.1038/s41562-021-01124-6 (Nature Human Behaviour) doi:10.1038/s41562-021-01124-6
- Page: https://neuroscience.caltech.edu/news/computers-predict-peoples-tastes-in-art

## Groups & people

### Researchers

- **Jean-Rémi King (Meta FAIR Brain & AI / ENS–CNRS)** (Paris, FR) — Leads Meta's Brain & AI work on decoding speech, images and typing from MEG/EEG/fMRI and on brain encoding models that compare deep networks with the human brain. Curator note: One of Amber's top five lines to follow (Kamitani, Horikawa, Huth, Jean-Rémi King, Phillip Isola). Read Défossez et al. 2023 (Nature Machine Intelligence) for non-invasive speech decoding, then TRIBE (Algonauts 2025 winner) for the foundation-model turn. Most of his output appears first on arXiv. https://kingjr.github.io/
- **Nikhil Singh (Dartmouth College; formerly MIT Media Lab)** (Hanover, US) — Works on human–AI interaction, music and audio, and multimodal machine learning; first author of the Music Discovery paper on sparse-autoencoder concepts in MusicGen, with Manuel Cherep and Pattie Maes. Curator note: Start with singh-2025-music-discovery and its dashboard; code is published under the Papaya Research GitHub organisation. https://www.media.mit.edu/people/nsingh1/overview/
- **Phillip Isola (MIT CSAIL)** (Cambridge, US) — Works on representation learning and vision; co-author of the Platonic Representation Hypothesis, which argues that models trained on different data and modalities converge towards a shared representation of reality. Curator note: One of Amber's top five lines to follow (Kamitani, Horikawa, Huth, Jean-Rémi King, Phillip Isola). Read 'The Platonic Representation Hypothesis' (Huh, Cheung, Wang & Isola, ICML 2024; arXiv 2405.07987) first; most of the convergence field on this site responds to it. https://web.mit.edu/phillipi/
- **Tomoyasu Horikawa (NTT Communication Science Laboratories)** (Kanagawa, JP) — Studies how perceived and recalled content is represented in the brain, and turns fMRI activity into descriptive text with language models (Mind Captioning). Curator note: One of Amber's top five lines to follow (Kamitani, Horikawa, Huth, Jean-Rémi King, Phillip Isola). Read Mind captioning (Science Advances 2025) first; it is a single-author paper that decodes structured descriptions rather than labels. Then the 2013 dream-decoding paper he led with Kamitani. https://www.kecl.ntt.co.jp/people/tomoyasu.horikawa.hp/
- **Haggai Maron (Technion / NVIDIA Research)** (Haifa and Tel Aviv, IL) — Assistant professor at the Technion and senior research scientist at NVIDIA Research, working on deep learning for objects with symmetry structure: sets, graphs, point clouds and weight spaces. Holds an ERC Starting Grant on Geometric Deep Learning for Neural Artifacts (2026). Curator note: The symmetry side of weight space learning: DWSNets (ICML 2023) and Graph Metanetworks (ICLR 2024). https://haggaim.github.io/
- **Kenneth O. Stanley** — Researcher who introduced novelty search with Joel Lehman and co-wrote the book 'Why Greatness Cannot Be Planned'. Curator note: The intellectual origin of this sub-field: stop optimising for an objective and search for the interesting. Co-author of ELM, OMNI, QDAIF and ASAL. https://www.kenstanley.net/
- **Marcello Ienca (Technical University of Munich)** (Munich, DE) — Professor of Ethics of AI and Neuroscience at TUM, where he leads the Laboratory of Ethics of AI and Neuroscience and is Deputy Director of the Institute of Ethics in Medicine and Technology; President of the International Neuroethics Society since 2026. Curator note: With Roberto Andorno he proposed new human rights for the age of neurotechnology (2017); he also wrote the Council of Europe's 2021 neurotechnology report and the 'mental data' analysis of the GDPR. https://get.med.tum.de/en/people/marcello-ienca
- **Neel Nanda (Google DeepMind)** (London, UK) — Leads mechanistic interpretability at Google DeepMind; known for reverse-engineering grokking, the TransformerLens library, Gemma Scope sparse autoencoders, and extensive teaching material for newcomers. Curator note: The best on-ramp into the field: his blog's getting-started guides, then 'Progress measures for grokking via mechanistic interpretability' (ICLR 2023). Gemma Scope's open SAEs can be browsed on Neuronpedia. https://www.neelnanda.io/
- **Nita Farahany (Duke University)** (Durham, US) — Law professor and ethicist who argues for a right to 'cognitive liberty' as consumer neurotech and workplace brain monitoring spread. Curator note: Read her book 'The Battle for Your Brain' (2023), the most accessible account of the legal stakes for designers building with neural data. https://law.duke.edu/fac/farahany
- **Rafael Yuste (Columbia NeuroTechnology Center)** (New York, US) — Neurobiologist who studies cortical circuits with optical methods, helped launch the US BRAIN Initiative, and campaigns for 'neurorights' to protect mental privacy and identity. Curator note: Read 'Four ethical priorities for neurotechnologies and AI' (Nature 2017), then follow the Neurorights Foundation he chairs. https://ntc.columbia.edu/
- **Tuukka Ruotsalo (LUT University; earlier University of Helsinki and University of Copenhagen)** (Lahti, FI) — Leads work on brain-computer interfaces that use EEG as feedback to steer generative models, from images matching a perceptual category to faces matching personal taste. Curator note: Watch the two lab videos on kangassalo-2020-neuroadaptive-generative-modelling and spape-2021-personally-attractive-images. https://www.lut.fi/en/profiles/tuukka-ruotsalo

### Labs & groups

- **Bonner Lab (Johns Hopkins) · Michael Bonner** (Baltimore, US) — Cognitive neuroscience and deep learning: asks which dimensions of visual representation are shared across many neural networks and whether those universal dimensions are the ones that predict visual cortex. Curator note: Read Chen & Bonner, 'Universal dimensions of visual representation' (arXiv 2024): it finds that the dimensions shared across networks are the ones that align with the brain, an empirical counterpart to the Platonic Representation Hypothesis. https://www.bonnerlab.org/
- **Bridging AI and Neuroscience group (MPI-SWS) · Mariya Toneva** (Saarbrücken, DE) — Uses brain recordings of people reading and listening to interpret language models, and fine-tunes models on brain data ('brain-tuning') to make them more brain-like and better at semantics. Curator note: Read Toneva & Wehbe (NeurIPS 2019) for the idea of using the brain to interpret NLP models, then the brain-tuning paper (Moussa, Klakow & Toneva, arXiv 2410.09230). https://mtoneva.com/
- **Chang Lab (UCSF) · Edward Chang** (San Francisco, US) — Studies the neural code for speech with high-density ECoG and builds speech neuroprostheses that turn attempted speech into text, synthesized voice and a talking avatar. Curator note: Invasive (ECoG on the cortical surface). Read Moses et al. 2021 (NEJM) for the first decoded words in a person with anarthria, then Metzger et al. 2023 (Nature) for text, voice and avatar. https://changlab.ucsf.edu/
- **Courtine Lab (EPFL) / .NeuroRestore** (Lausanne, CH) — Targeted epidural spinal-cord stimulation and a wireless brain–spine interface that let people with spinal cord injury stand and walk again; .NeuroRestore is the EPFL–CHUV–UNIL centre that runs the clinical work. Curator note: Invasive (cortical implant plus spinal stimulator). Read Lorach et al. 2023 (Nature), the brain–spine interface; it reads intention from cortex and writes it back to the spinal cord. https://www.neurorestore.swiss/
- **Cyborg Psychology (MIT Media Lab) · Pat Pataranutaporn** (Cambridge, US) — Studies how people and AI shape each other's minds; in this area, builds interfaces that show users a chatbot's internal activations (personality-trait vectors) so they can anticipate its behaviour. Curator note: Amber asked how Pat's group is doing here. Candidly: the work is about artificial neural representations, not brains. Neural Transparency (IUI 2026; 80-person study) derives trait vectors from activation differences between contrasting system prompts and shows them before the model replies; a follow-up preprint (arXiv 2605.15455, 246 participants) tracks drift over a conversation; and 'Neural Representations as New Modes of Interactivity' (arXiv 2611.17058, Nov 2026) is their position piece on activations as an interaction material. It is early, small-scale HCI work built on standard steering-vector methods, and the most direct HCI bridge to this site. Groups doing similar work: Harvard Insight + Interaction Lab (TalkTuner), Transluce, the Bau lab / NDIF, Goodfire and Neuronpedia. https://www.media.mit.edu/groups/cyborg-psychology/overview/
- **Fluid Interfaces (MIT Media Lab) · Pattie Maes & Adam Haar Horowitz** (Cambridge, US) — Designs wearable and AI systems that augment cognition; Adam Haar Horowitz's Dormio work engineers sleep-onset dreams with a sensing glove and timed audio cues (targeted dream incubation). Curator note: Closest to Amber's HCI angle on dreams. Read 'Dormio: A targeted dream incubation device' (Consciousness and Cognition 2020). Non-invasive and low-tech; the effect is on dream content, not decoded brain signals. https://www.media.mit.edu/groups/fluid-interfaces/overview/
- **Hasson Lab (Princeton) with Ariel Goldstein (Hebrew University)** (Princeton, US / Jerusalem, IL) — Studies language in natural conversation and story listening with intracranial (ECoG) recordings, and compares the brain's processing with the contextual embeddings of large language models. Curator note: Invasive recordings from epilepsy patients. Read Goldstein et al. 2022 (Nature Neuroscience), which shows that the brain, like GPT-2, predicts the next word and registers surprise. https://hassonlab.princeton.edu/
- **Huth Lab (UC Berkeley; UT Austin until 2025)** (Berkeley, US) — Models how the brain represents the meaning of natural language from many hours of fMRI per person listening to stories, and decodes continuous language from non-invasive recordings. Curator note: One of Amber's top five lines to follow (Kamitani, Horikawa, Huth, Jean-Rémi King, Phillip Isola). Start with Tang et al. 2023 (Nature Neuroscience), the semantic decoder that recovers the gist of heard and imagined stories, then the 2016 semantic maps paper. Huth moved the lab from UT Austin to UC Berkeley in 2025. https://huthlab.github.io/
- **Kamitani Lab (Kyoto University / ATR)** (Kyoto, JP) — Decodes what people see, imagine and dream from fMRI, and reconstructs images from brain activity using deep-network features. Curator note: One of Amber's top five lines to follow (Kamitani, Horikawa, Huth, Jean-Rémi King, Phillip Isola). Kamitani's group set the template for modern visual decoding: start with the sleep-dream decoding paper (Science 2013), then Deep image reconstruction (PLOS Comp Bio 2019). https://kamitani-lab.ist.i.kyoto-u.ac.jp/
- **Neural Prosthetics Translational Laboratory (Stanford) · Frank Willett** (Stanford, US) — Intracortical brain–computer interfaces for people with paralysis, part of the BrainGate trials: handwriting, attempted speech and inner speech decoded from motor-cortex microelectrode arrays. Curator note: Invasive, small numbers of participants. Read in order: handwriting (Nature 2021), speech neuroprosthesis (Nature 2023), inner speech (Cell 2025), which also tests safeguards against decoding thoughts the user did not mean to share. https://nptl.stanford.edu/
- **Nishimoto Lab (Osaka University / NICT CiNet) with Yu Takagi** (Osaka, JP) — Builds encoding and decoding models of natural vision and cognition from fMRI; with Yu Takagi, reconstructed seen images using latent diffusion models. Curator note: Takagi & Nishimoto's diffusion reconstruction (bioRxiv 2022, CVPR 2023) started the wave of Stable-Diffusion-based decoding; Nishimoto's 2011 movie reconstruction with the Gallant lab is the classic predecessor. https://nishimotolab.org/
- **UC Davis Neuroprosthetics Lab · Sergey Stavisky & David Brandman** (Sacramento, US) — Speech neuroprostheses from intracortical arrays in a BrainGate2 participant with ALS: fast-calibrating speech-to-text used daily, and instantaneous voice synthesis. Curator note: Invasive; results are from single participants. Read Card et al. 2024 (NEJM) for long-term daily use, then Wairagkar et al. 2025 (Nature) for real-time voice. https://neuroprosthetics.science/
- **ACIDS (IRCAM)** (Paris, FR) — The Artificial Creative Intelligence and Data Science group in IRCAM's RepMus team, modelling musical creativity with deep generative models. Its open-source tools include RAVE, FlowSynth and Neurorack. Curator note: RAVE made latent spaces playable in Max/MSP and Pure Data and underlies much of the NIME latent-instrument work listed here. https://acids-ircam.github.io/
- **Adaptive & Intelligent Robotics Lab (Imperial College London)** (London, UK) — Antoine Cully's lab works on quality-diversity algorithms, including unsupervised behaviour descriptors, and applies them to robotics, artificial life and generative models. Curator note: Read faldor-2024-leniabreeder and janmohamed-2026-spectral-qd-diffusion, which runs QD inside a diffusion model's activations. https://www.imperial.ac.uk/adaptive-intelligent-robotics/
- **AIML Lab, University of St. Gallen · Damian Borth** (St. Gallen, CH) — The Artificial Intelligence and Machine Learning chair at the University of St. Gallen's Institute of Computer Science, working on representation learning, remote sensing and, since about 2019, learning from populations of trained networks (weight space learning). Curator note: The academic home of the weight-space line behind Weight Space Labs. Read Hyper-Representations, the Model Zoos dataset, then SANE. https://hsg-aiml.github.io/
- **ATR Brain Information Communication Research Laboratory · Mitsuo Kawato** (Kyoto, JP) — Computational neuroscience lab that developed decoded neurofeedback (DecNef): fMRI decoders feed back reward so that people learn to produce a target brain pattern without knowing what it is. Curator note: The clearest non-invasive example of 'writing' into representations. Read Shibata et al. 2011 (Science): perceptual learning without the stimulus ever being shown. https://bicr.atr.jp/
- **Bau Lab (Northeastern University) · David Bau** (Boston, US) — Locates and edits knowledge inside neural networks and runs NDIF, the US National Deep Inference Fabric, which gives researchers remote access to the internals of large open-weight models. Curator note: Read ROME, 'Locating and Editing Factual Associations in GPT' (NeurIPS 2022), then the NNsight/NDIF paper if you want to run experiments on large models without your own GPUs. https://baulab.info/
- **Critical Matter Group (MIT Media Lab, Behnaz Farahi)** (Cambridge, MA, US) — MIT Media Lab group directed by Behnaz Farahi, making responsive materials and installations driven by bodies and brains. https://www.media.mit.edu/groups/critical-matter/overview/
- **DiCarlo Lab (MIT) · James DiCarlo** (Cambridge, US) — Reverse-engineers primate object recognition: records from monkey ventral visual cortex, tests deep networks as models of it, and uses those models to synthesize images that drive chosen neurons. Curator note: Read Yamins et al. 2014 (PNAS), which showed that task-optimized networks predict IT responses, then Bashivan, Kar & DiCarlo 2019 (Science) on controlling neurons with synthesized images. The lab co-founded Brain-Score. https://dicarlolab.mit.edu/
- **E11 Bio** (Alameda, US) — Non-profit focused research organization working to make whole-brain connectomics cheap enough for a mouse brain, using protein barcodes, expansion microscopy and machine learning (PRISM). Curator note: Read the PRISM technology page and its 2025 preprint; it traces neurons with light microscopes instead of electron microscopes. Its 2024 roadmap is a sober estimate of what a mouse connectome would cost. https://e11.bio/
- **Eleos AI Research** (US (nonprofit)) — A nonprofit working to understand and address the potential moral status of AI systems: it researches AI consciousness and welfare, assesses frontier models and advises AI companies and policymakers. Curator note: The model-welfare side of this field. Start with 'Taking AI Welfare Seriously' (Long et al. 2024) and 'Consciousness in Artificial Intelligence' (Butlin et al. 2023), both on this site. https://eleosai.org/
- **EvLab (MIT) · Evelina Fedorenko** (Cambridge, US) — Studies the human language network with fMRI and intracranial data, and tests which language models best predict its responses. Curator note: Read Schrimpf et al. 2021 (PNAS): next-word-prediction models predict language-network responses best, a founding result for LLM–brain alignment. https://evlab.mit.edu/
- **Flowers Lab (Inria)** (Bordeaux, FR) — Inria team on curiosity-driven learning and intrinsically motivated goal exploration, applied to the automated discovery of patterns and agents in self-organising systems such as Lenia. Curator note: Pioneered searching Lenia with learned representations. Read reinke-2019-imgep-lenia, etcheverry-2020-holmes and hamon-2024-sensorimotor-lenia. https://flowers.inria.fr/
- **Gallant Lab (UC Berkeley) · Jack Gallant** (Berkeley, US) — Pioneered voxelwise encoding models of natural vision and language from fMRI, and the first reconstructions of movies from brain activity. Curator note: Many groups on this page trained here (Nishimoto, Huth). Read Nishimoto et al. 2011 (Current Biology) and Huth et al. 2016 (Nature). https://gallantlab.org/
- **GEM Lab (Generative Modeling Lab, Virginia Tech) · Pinar Yanardag** (Blacksburg, US) — Studies how generative image models represent concepts and how to find and use their latent directions without prompts or labels. Curator note: Read NoiseCLR (CVPR 2024) for unsupervised direction discovery, then ConceptAttention (ICML 2025) for where concepts sit inside diffusion transformers. https://gemlab-vt.github.io/
- **GLADIA (Sapienza University of Rome) · Emanuele Rodolà** (Rome, IT) — Studies latent-space communication between models: relative representations, latent-space translation, model stitching and merging. Curator note: The main academic home of 'transfer between representations'. Read 'Relative representations enable zero-shot latent space communication' (ICLR 2023). Co-organizes UniReps. https://gladia.di.uniroma1.it/
- **Hebart Lab (Justus Liebig University Giessen / MPI CBS) · Martin Hebart** (Giessen / Leipzig, DE) — Studies object representations in mind and brain at scale, and leads the THINGS initiative: a shared set of object concepts and images with fMRI, MEG and millions of behavioural judgements. Curator note: Read THINGS-data (eLife 2023). The same stimuli are used by many brain–model comparison papers, which makes results comparable. https://hebartlab.com/
- **Iigaya Lab (Columbia University) · Kiyohito Iigaya** (New York, US) — Computational psychiatry lab that models how people construct value, including the aesthetic value of art, with feature models, deep networks and fMRI. Curator note: Start with Iigaya et al. 2021 (Nature Human Behaviour) and the fMRI follow-up Iigaya et al. 2023 (Nature Communications), done with John O'Doherty at Caltech. https://www.iigayalab.com/
- **Insight + Interaction Lab (Harvard) · Fernanda Viégas & Martin Wattenberg** (Cambridge, US) — Visualization and HCI for AI internals: probes for world models in sequence models (Othello-GPT) and a dashboard that shows and lets users steer a chatbot's internal model of them (TalkTuner). Curator note: The closest precedent to Pat's Neural Transparency. Read 'Designing a Dashboard for Transparency and Control of Conversational AI' (arXiv 2406.07882). The lab site now says it is no longer active and stays up as an archive. https://insight.seas.harvard.edu/
- **Intelligent Biomedical Systems Lab (Indiana University) · Feng Guo** (Bloomington, US) — Bioengineering lab that built Brainoware, a brain organoid on a multielectrode array used as an adaptive reservoir computer for speech recognition and time-series prediction. Curator note: Read Cai et al. 2023 (Nature Electronics), on Amber's list. The tasks are small and the organoid acts as a reservoir; it is not trained like a network. https://luddy.iu.edu/people/guo-feng.html
- **Intelligent Instruments Lab (University of Iceland)** (Reykjavík, IS) — An ERC-funded lab at the University of Iceland designing musical instruments with embedded creative AI and studying how people play them. Curator note: A hub for RAVE-based instruments at NIME (Stacco 2024, TECHNO-UTOPIA 2026). https://iil.is/
- **Interdisciplinary Centre for Computer Music Research (ICCMR), University of Plymouth** (Plymouth, UK) — Eduardo Miranda's centre for computer music, where brain–computer music interfacing (BCMI) was developed for people with severe disability, leading to the Paramusical Ensemble. Curator note: Read the 2011 Music and Medicine paper, then watch the Activating Memory excerpt; Miranda's Guide to Brain-Computer Music Interfacing (2014) is the field's handbook. https://www.plymouth.ac.uk/research/iccmr
- **Jeff Clune's Lab (University of British Columbia)** (Vancouver, CA) — Jeff Clune's group works on open-endedness, quality-diversity and AI-generating algorithms, including foundation models used as judges of what is interesting. Curator note: The line from the Innovation Engine (2015/2016) through QDHF, OMNI and OMNI-EPIC runs through this group. Start with nguyen-2016-innovation-engines, then zhang-2023-omni. https://www.jeffclune.com/
- **Kanwisher Lab (MIT) · Nancy Kanwisher** (Cambridge, US) — Maps the functional organization of the human brain with fMRI, from the fusiform face area onward, and now uses deep networks to ask why the brain has specialized regions. Curator note: The FFA paper (J Neurosci 1997) is the classic; her recent work trains networks on faces and objects to see whether specialization emerges on its own. https://web.mit.edu/bcs/nklab/
- **Kübler group, Interventionspsychologie, University of Würzburg** (Würzburg, DE) — Andrea Kübler's chair, which develops brain–computer interfaces for people with ALS and locked-in syndrome, including P300 Brain Painting used at home by artists with ALS. https://www.psychologie.uni-wuerzburg.de/int/projekte/brain-painting/
- **Lichtman Lab (Harvard) · Jeff Lichtman** (Cambridge, US) — Electron-microscopy connectomics; with Google reconstructed a cubic millimetre of human temporal cortex at synaptic resolution (H01, about 1.4 petabytes). Curator note: Read Shapson-Coe et al. 2024 (Science), 'A petavoxel fragment of human cerebral cortex reconstructed at nanoscale resolution'. The lab site blocks scripts, so the link goes to his Harvard MCB profile. https://www.mcb.harvard.edu/directory/jeff-lichtman/
- **MedARC · Paul Scotti** (Online / open collaboration) — Open, community-run research group behind MindEye and MindEye2, which reconstruct seen images from fMRI with contrastive learning and diffusion priors; MindEye2 needs about 1 hour of data from a new subject. Curator note: Read MindEye2 (arXiv 2403.11207; ICML 2024). The work is done in public on Discord, a model for how outsiders can join brain decoding. https://www.medarc.ai/
- **NerDS Lab (University of Pennsylvania) · Eva Dyer** (Philadelphia, US) — Machine learning for neural data; built POYO, a transformer that tokenizes individual spikes so one model can be trained across many animals, sessions and recording setups. Curator note: Read 'A Unified, Scalable Framework for Neural Population Decoding' (NeurIPS 2023), a founding paper for spike-level foundation models. https://nerdslab.github.io/
- **Neural Dynamics of Visual Cognition (Freie Universität Berlin) · Radoslaw Cichy** (Berlin, DE) — Studies how visual cortex represents the world with fMRI, EEG and deep-network encoding models, and uses in silico experiments to choose images that control brain responses. Curator note: Read gifford-2025-relational-neural-control (Nature Human Behaviour 2025). Cichy also co-founded the Algonauts Project (algonauts). https://www.ewi-psy.fu-berlin.de/psychologie/arbeitsbereiche/neural_dyn_of_vis_cog/index.html
- **NEUROLIVE** (London, UK) — ERC-funded project (Goldsmiths, UCL, Max Planck Institute for Empirical Aesthetics, Siobhan Davies Studios) that records audiences' brains and bodies during live dance. https://neurolive.info/
- **Organoid Intelligence group (Johns Hopkins) · Thomas Hartung & Lena Smirnova** (Baltimore, US) — Coined 'organoid intelligence' (OI) and set out a research programme for biocomputing with brain organoids, with ethicists and the public involved from the start (the Baltimore Declaration). Curator note: Read the Frontiers in Science lead article (2023). Hartung himself estimates that a mouse-level OI system is likely decades away. https://www.frontiersin.org/journals/science/article-hubs/organoid-intelligence-a-new-biocomputing-frontier
- **Pașca Lab (Stanford) · Sergiu Pașca** (Stanford, US) — Builds human brain organoids and assembloids to study development and disease, and transplanted human cortical organoids into rat brains, where they integrated into circuits. Curator note: Read Revah et al. 2022 (Nature) on transplanted organoids, the reference point for grafts and for the ethics debate around them. https://med.stanford.edu/pascalab.html
- **RITMO Centre for Interdisciplinary Studies in Rhythm, Time and Motion (University of Oslo)** (Oslo, NO) — University of Oslo centre where Kyrre Glette's group applies quality-diversity and novelty search to sound synthesis and neural audio models. Curator note: The main group doing open-ended search for sounds. Read jonsson-2026-sound-innovation-engines first. https://www.uio.no/ritmo/english/
- **Sinz Lab (University of Göttingen) · Fabian Sinz** (Göttingen, DE) — Builds predictive 'digital twin' models of visual neurons and uses them to synthesise most exciting inputs, now with diffusion models. Curator note: Read pierzchlewicz-2023-energy-guided-diffusion; the lab's work grew out of the inception-loop collaboration with Andreas Tolias (walker-2019-inception-loops). https://sinzlab.org/
- **Stanford NeuroAI Lab · Daniel Yamins** (Stanford, US) — Builds task-optimized and self-supervised neural networks as models of the sensory cortex and of how children and animals learn. Curator note: The 'goal-driven' modelling approach starts here: Yamins et al. 2014 (PNAS), then Zhuang et al. 2021 (PNAS), which shows self-supervised models match the ventral stream about as well as supervised ones. https://neuroailab.stanford.edu/
- **Steve M. Potter Lab (Georgia Tech)** (Atlanta, US) — Neuroengineering lab that grew neural cultures on multi-electrode arrays and embodied them in 'animats' and robots; it hosted the living 'brain' of MEART and Silent Barrage. https://potterlab.org/
- **SymbioticA (University of Western Australia)** (Perth, AU) — An artistic laboratory at the University of Western Australia dedicated to research, learning and hands-on engagement with the life sciences; home of MEART, cellF and Revivification. https://www.symbiotica.uwa.edu.au/
- **Tarr Lab (Carnegie Mellon University) · Michael Tarr** (Pittsburgh, US) — Visual cognition lab whose collaboration with Leila Wehbe produced BrainDiVE and BrainSCUBA, diffusion- and language-based methods that generate images and captions for what regions of visual cortex prefer. Curator note: Read luo-2023-braindive, then luo-2024-brainscuba. https://sites.google.com/andrew.cmu.edu/tarrlab/
- **Tolias Lab (Stanford) · Andreas Tolias** (Stanford, US) — Large-scale recordings of mouse visual cortex and 'digital twin' foundation models of neural activity; a lead group in MICrONS and the Enigma Project. Curator note: Read Wang et al. 2025 (Nature), a foundation model of mouse visual cortex that generalizes to new stimulus types, then follow the Enigma Project for the scaled-up version. The lab moved from Baylor to Stanford. https://toliaslab.org/
- **Transluce** (San Francisco, US) — Non-profit research lab building open tools for understanding AI systems, including automatic descriptions of every neuron in an LLM and Monitor, an observability interface for exploring model internals. Curator note: Another group, besides Pat's, that treats interpretability as an interface problem. Try the Monitor interface, then read 'Scaling Automatic Neuron Description'. https://transluce.org/
- **Tsao Lab (UC Berkeley) · Doris Tsao** (Berkeley, US) — Studies how primate brains represent faces, objects and 3D scenes; showed that face cells encode axes of a low-dimensional face space, so faces can be reconstructed from about 200 neurons. Curator note: Read Chang & Tsao 2017 (Cell), 'The Code for Facial Identity in the Primate Brain', a clear example of a neural code that looks like a deep network's latent space. https://tsaolab.berkeley.edu/
- **van Dijk Lab (Yale) · David van Dijk** (New Haven, US) — AI for biology and medicine; built BrainLM, a foundation model pretrained on large amounts of fMRI recordings with masked prediction. Curator note: Read 'BrainLM: A foundation model for brain activity recordings' (bioRxiv 2023), the reference point for fMRI foundation models. https://www.vandijklab.org/
- **Visual Inference Lab (Columbia) · Nikolaus Kriegeskorte** (New York, US) — Builds neural network models of vision and tests them against human and primate brain activity; invented representational similarity analysis (RSA), the standard tool for comparing brains and models. Curator note: Read the RSA paper (2008) before any brain–model comparison, then Khaligh-Razavi & Kriegeskorte 2014 (PLOS Comp Bio), an early demonstration that deep supervised networks explain IT cortex. The lab site blocks scripts, so the link goes to his Columbia profile. https://www.vagelos.columbia.edu/profile/nikolaus-kriegeskorte-phd
- **Visual Neuroaesthetics Lab (VisNA, City College of New York) · Edward Vessel** (New York, US) — Studies the neural and computational basis of aesthetic experience, including how far machine-vision features explain human feelings of beauty. Curator note: Read conwell-2025-perceptual-primacy-of-feeling (PNAS 2025): 180 vision models with no affect training explain most of the explainable variance in beauty ratings. https://visnalab.ccny.cuny.edu/

### Industry labs & companies

- **Weight Space Labs (St. Gallen)** (St. Gallen, CH) — A St. Gallen company (Weight Space Labs AG) building a foundation model of neural networks: a model trained not on text, images or code but on the weights of other networks. In December 2026 it released Theta, trained on 50,000 curated Hugging Face models. Curator note: This is the 'whole weight lab' Amber named (she confirmed weightspacelabs.ai). Its research line runs from Borth's St. Gallen group: hyper-representations (NeurIPS 2021), model zoos (NeurIPS 2022), SANE (ICML 2024), NiNo (ICLR 2025), GeoSANE (CVPR 2026), WeightCLIP (ICML 2026), then Theta. Its founders also organised or steered the three weight-space workshops listed here. People listed are those with a Weight Space Labs affiliation on the Theta paper; Borth is President of the Board per the company's legal notice. https://weightspacelabs.ai/
- **Anthropic Interpretability team** (San Francisco, US) — Mechanistic interpretability of Claude models: dictionary learning of millions of features with sparse autoencoders, and attribution graphs that trace the circuits behind a model's answers. Curator note: Read in order: Towards Monosemanticity (2023), Scaling Monosemanticity (2024), On the Biology of a Large Language Model (2025). The last one reads like a neuroscience paper about a model, which is why it belongs on this site. https://www.anthropic.com/research
- **Blackrock Neurotech** (Salt Lake City, US) — Maker of the Utah array and NeuroPort recording system, the hardware behind most academic intracortical BCI studies including BrainGate. Curator note: Invasive. Its importance is infrastructural: when you read Willett, Stavisky or Hochberg, the electrodes are usually Utah arrays. https://blackrockneurotech.com/
- **Cortical Labs** (Melbourne, AU) — Grows human neurons on multielectrode arrays and sells CL1, a biological computer; their DishBrain neurons learned to play Pong in a closed loop. Curator note: Read Kagan et al. 2022 (Neuron). The word 'sentience' in its title drew strong criticism; read it alongside the ethics entries. https://corticallabs.com/
- **Eon Systems** (San Francisco, US) — Public-benefit company aiming at whole-brain emulation; in March 2026 it showed a FlyWire-based fly brain model driving a physics-simulated fly body with several behaviours. Curator note: Company-reported and not peer-reviewed; the brain model itself is Shiu et al. 2024 (Nature), and the body coupling had not been released when announced. Follow it as the most visible whole-brain-emulation start-up, with caution. https://eon.systems/
- **FinalSpark** (Vevey, CH) — Runs the Neuroplatform, a remotely accessible lab where researchers can stimulate and record human brain organoids over the internet. Curator note: Read 'Open and remotely accessible Neuroplatform for research in wetware computing' (Frontiers in AI 2024). Interesting as infrastructure; computing claims are still modest. https://finalspark.com/
- **Goodfire** (San Francisco, US) — Interpretability company building tools to understand and steer neural networks, including feature-level interfaces and interpretability of scientific models such as Arc Institute's Evo 2. Curator note: Relevant to Amber's HCI angle because it turns features into product interfaces, and to science because it applies interpretability to biological foundation models. Read 'Interpreting Evo 2'. https://www.goodfire.com/
- **Google Research Connectomics · Viren Jain** (Mountain View, US) — Google team that develops machine-learning segmentation (flood-filling networks) for electron-microscopy connectomics and co-produced the fly hemibrain, the H01 human cortex fragment and FlyWire. Curator note: The AI side of connectomics. Start from the 'Neural mapping' site and the H01 paper (Science 2024). https://sites.research.google/gr/neural-mapping/
- **Kernel** (Los Angeles, US) — Wearable brain measurement: Kernel Flow is a helmet-style time-domain fNIRS system with high channel counts, plus EEG. Curator note: Non-invasive and the most HCI-friendly hardware here, but fNIRS is slow and shallow. Read the Kernel Flow system paper (J Biomedical Optics 2022). https://www.kernel.com/
- **Magenta (Google)** (Mountain View, US) — Google's research project on machine learning for music and art. It built NSynth, NSynth Super, MusicVAE, GANSynth and, with Google DeepMind's Lyria team, the open-weights Magenta RealTime. Curator note: The single richest source of latent-space music tools, from 2017 interpolation demos to 2025 live music models. Start with NSynth, MusicVAE and Magenta RealTime. https://magenta.withgoogle.com/
- **Meta FAIR Brain & AI** (Paris, FR) — Meta's fundamental-research team on brain and AI: non-invasive decoding of speech, images and typing, and TRIBE, a brain encoding foundation model; TRIBE v2 (2026) was trained on fMRI from more than 700 volunteers. Curator note: Industry-scale data and compute on brain modelling, released mostly as arXiv papers and open code under non-commercial licences. Read TRIBE (Algonauts 2025 winner) and the TRIBE v2 announcement. https://ai.meta.com/blog/tribe-v2-brain-predictive-foundation-model/
- **Neuralink** (Fremont, US) — Develops a fully implanted wireless brain–computer interface (the N1 implant, placed by a surgical robot) for cursor and device control, and Blindsight, a visual-cortex stimulator. Curator note: Invasive. Most results are company-reported (blog posts, livestreams) rather than peer-reviewed papers; compare their claims against the BrainGate literature. https://neuralink.com/
- **Paradromics** (Austin, US) — Builds Connexus, a high-channel-count intracortical BCI aimed at restoring speech and communication. Curator note: Invasive. Follow it as the main high-bandwidth competitor to Neuralink; public results so far are mostly company-reported. https://www.paradromics.com/
- **Precision Neuroscience** (New York, US) — Thin-film cortical surface electrode arrays (Layer 7, 1,024 electrodes) slid through a narrow slit in the skull; the array received FDA 510(k) clearance in 2025 for implantation of up to 30 days. Curator note: Minimally invasive surface recording. Clearance covers the electrode array (e.g. for intraoperative mapping), not a full wireless BCI, which the company reports is still in development. https://precisionneuro.io/
- **Qosmo** (Tokyo, JP) — A Tokyo 'AI Creativity & Music Lab' founded in 2009 by Nao Tokui, making AI music performances, tools and installations; it started the Neutone AI audio plugin platform. Curator note: Tokui's AI DJ Project, culminating in Emergent Rhythm, is one of the clearest cases of performing live by moving through a model's latent space. https://qosmo.jp/en
- **Sakana AI** (Tokyo, JP) — Tokyo AI company whose research includes evolutionary model merging and hypernetworks that generate LoRA adapters from text. Curator note: Read Evolutionary Optimization of Model Merging Recipes (Nature Machine Intelligence 2025) and Text-to-LoRA (ICML 2025). People listed are authors of those two papers. https://sakana.ai/
- **Synchron** (New York, US) — Endovascular BCI: the Stentrode is delivered through a blood vessel to lie next to motor cortex, avoiding open-brain surgery, and lets people with paralysis control digital devices. Curator note: Minimally invasive (no craniotomy) but lower bandwidth than intracortical arrays. Read the first-in-human report (Oxley et al., J NeuroInterventional Surgery 2021). https://synchron.com/

### Institutes & consortia

- **MICrONS Consortium (Allen Institute, Baylor/Stanford, Princeton)** (Seattle / Houston / Princeton, US) — IARPA-funded project that recorded the activity of tens of thousands of neurons in a cubic millimetre of mouse visual cortex and then reconstructed the same tissue by electron microscopy, linking function to wiring. Curator note: Amber's list names 'Michal Maimon and MICrONS-related computational teams'; no researcher of that name could be found in the MICrONS papers or elsewhere, so this record stands for the consortium. Start with the April 2025 Nature package, beginning with 'Functional connectomics spanning multiple areas of mouse visual cortex', and browse the data in MICrONS Explorer. https://www.microns-explorer.org/
- **Allen Institute (Allen Institute for Brain Science)** (Seattle, US) — Non-profit institute producing open, standardized brain atlases, cell-type censuses, the Allen Brain Observatory and, with partners, the MICrONS functional connectome. Curator note: A source of open data more than of single papers. Read the whole-mouse-brain cell-type atlas (Yao et al., Nature 2023) and use the MICrONS data. https://alleninstitute.org/
- **BrainGate consortium** (Providence / Boston / Stanford, US) — Multi-site clinical trial (Brown, Massachusetts General Hospital, Stanford, UC Davis and others) testing intracortical BCIs in people with paralysis since the 2000s. Curator note: Invasive. The academic backbone of the field: Hochberg et al. 2012 (Nature, robotic arm reach and grasp), and later the Stanford and UC Davis speech results all come from BrainGate participants. https://www.braingate.org/
- **FlyWire Consortium (Princeton) · Mala Murthy & Sebastian Seung** (Princeton, US) — Community proofreading of the first complete wiring diagram of an adult fly brain (about 140,000 neurons), with open tools to browse it; the basis for whole-brain fly simulations. Curator note: Read Dorkenwald et al. 2024 (Nature), then Shiu et al. 2024 (Nature), which simulates the whole connectome as a leaky integrate-and-fire network; Eon Systems' fly emulation builds on that model. https://flywire.ai/
- **HHMI Janelia Research Campus (FlyEM)** (Ashburn, US) — HHMI research campus whose FlyEM team produced the Drosophila hemibrain and male nerve-cord connectomes; its connectomes underpin connectome-constrained models of the fly visual system. Curator note: Read the hemibrain paper (eLife 2020), then Lappalainen et al. 2024 (Nature), which predicts neural activity from the connectome alone. https://www.janelia.org/project-team/flyem
- **International Brain Laboratory (IBL)** (International) — Collaboration of neuroscience labs across several countries that run the same decision-making task in mice and record across the whole brain with Neuropixels under shared standards. Curator note: Read 'A brain-wide map of neural activity during complex behaviour' (Nature 2025). The standardized data is a common training set for spike-level foundation models. https://www.internationalbrainlab.com/
- **International Neuroethics Society** (International) — An association of students, scholars and professionals interested in neuroethics, holding an annual meeting (Neuroethics 2027 in Madrid, 7–9 April 2027). Curator note: The field's main society; Marcello Ienca is its President from 2026. https://www.neuroethicssociety.org/
- **Kavli Institute for Systems Neuroscience (NTNU) · May-Britt & Edvard Moser** (Trondheim, NO) — Discovered grid cells in the entorhinal cortex and studies the brain's spatial and temporal maps with large-scale recordings. Curator note: Grid cells are the textbook case of a neural code that also emerges in trained networks. Read Hafting et al. 2005 (Nature). https://www.ntnu.edu/kavli
- **Neurorights Foundation** (New York, US) — Advocacy group pushing for human-rights protections against misuse of neurotechnology and neural data, and auditing consumer neurotech privacy policies. Curator note: Follow it for the policy side: it was involved in Chile's constitutional neurorights amendment and in US state neural-data laws. https://neurorightsfoundation.org/
- **The Enigma Project (Stanford)** (Stanford, US) — Stanford initiative to record and decode the brain at the highest coverage and resolution feasible and to build brain foundation models, with IMEC as a partner on recording hardware. Curator note: Worth following because it explicitly borrows mechanistic-interpretability tools to read brain foundation models. Its site lists 'OmniMouse: Scaling properties of multi-modal brain models' (2026) and 'Neurons to Tokens' (NeurIPS 2026 oral). https://enigmaproject.com/
- **UNESCO Ethics of Neurotechnology** (Paris, FR) — UNESCO's programme on neurotechnology ethics; its Member States adopted the Recommendation on the Ethics of Neurotechnology in November 2025, the first global standard in the field. Curator note: Non-binding, but it is now the shared reference for national laws on neural data. Read the Recommendation text. https://www.unesco.org/en/ethics-neurotech

### Datasets & resources

- **Brain-Score** (Cambridge, US / Lausanne, CH) — Open benchmark platform that scores AI models on how well they predict neural and behavioural data from vision and language experiments. Curator note: The leaderboard is the quickest way to see which models are currently most 'brain-like'; read the 2018 bioRxiv paper for what the scores mean and their limits. https://www.brain-score.org/
- **DANDI Archive** (US) — BRAIN Initiative archive for publishing and sharing neurophysiology data (electrophysiology, optophysiology, behaviour) in the Neurodata Without Borders format. Curator note: Where most open spike and calcium-imaging datasets used to train neural foundation models live. https://dandiarchive.org/
- **Natural Scenes Dataset (NSD)** (Minneapolis, US) — 7T fMRI of 8 people each viewing thousands of natural images over a year; the dataset behind most recent image-reconstruction and brain–model alignment papers. Curator note: Read Allen et al. 2022 (Nature Neuroscience). If a decoding paper reports results on 'subjects 1, 2, 5 and 7', it is NSD. https://naturalscenesdataset.org/
- **NDIF (National Deep Inference Fabric) and NNsight** (Boston, US) — NSF-funded infrastructure and the open-source NNsight library for reading and intervening on the activations of large open-weight models remotely. Curator note: Useful if you want to try activation-level interfaces (like Pat's) on big models. Read the NNsight and NDIF paper (arXiv 2407.14561). https://ndif.us/
- **Neuronpedia** (Online) — Open platform for exploring features and circuits in open-weight models: browse sparse-autoencoder features, steer models and share circuit graphs. Curator note: The easiest hands-on entry to mechanistic interpretability for designers: open a feature, see its top activations, steer with it. Hosts Gemma Scope. https://www.neuronpedia.org/
- **Neuropixels** (International) — Open-standard silicon probes that record hundreds to thousands of neurons at once across brain regions; the hardware behind the IBL brain-wide map and most large spike datasets. Curator note: Read Jun et al. 2017 (Nature) and Steinmetz et al. 2021 (Science, Neuropixels 2.0). Spike foundation models exist largely because of this probe. https://www.neuropixels.org/
- **OpenNeuro** (Stanford, US) — Free, open platform for sharing BIDS-formatted MRI, MEG, EEG, iEEG and PET datasets. Curator note: The main source of public human neuroimaging data for EEG/fMRI foundation models. Read Markiewicz et al. 2021 (eLife). https://openneuro.org/
- **The Algonauts Project** (International) — Open challenges in which teams build models that predict brain responses to images, videos and movies; recent editions use NSD and naturalistic movie fMRI. Curator note: Read the 2023 challenge paper (arXiv 2301.03198). Meta's TRIBE won the 2025 edition. https://algonautsproject.com/
- **THINGS initiative** (International) — A shared set of 1,854 object concepts and their images, with fMRI, MEG, EEG, monkey recordings and behavioural similarity judgements collected on the same stimuli. Curator note: Use it when you want one stimulus set across species, methods and models. Read THINGS-data (eLife 2023). https://things-initiative.org/

### Artists & studios

- **Adi Hösle** (Germany) — Artist and former intensive-care nurse (born 1959) who co-developed Brain Painting from BCI software for locked-in patients and showed it at Ars Electronica in 2012. https://ars.electronica.art/mediaservice/en/2012/04/03/exhibition-opening-pingo-ergo-sum/
- **Alexander Mordvintsev** — Google researcher who created DeepDream in May 2015 and co-authored the Distill articles on feature visualisation and differentiable image parameterisations; his site now presents his artificial-life research. https://znah.net/
- **Alvin Lucier** (US) — American composer whose Music for Solo Performer (1965) was the first piece played with amplified brainwaves; much of his later work explores the physical behaviour of sound. Curator note: Start with Music for Solo Performer, the founding work of the whole 'brainwave music' line. https://brahms.ircam.fr/en/composer/alvin-lucier
- **Ani Liu** (New York, US) — Research-based artist working between art, science and gender; several works use EEG, including Mind in the Machine (2017). https://ani-liu.com/
- **Anna Ridler** — Artist who builds her own datasets and trains GANs on them; in Mosaic Virus (2018–2019) the price of Bitcoin steers a GAN's tulips. Curator note: Read Mosaic Virus with Myriad (Tulips), the hand-labelled dataset behind it. https://annaridler.com/
- **Audrey Crews (NeuraArt Studio)** (US) — Neuralink trial participant who makes abstract digital art by controlling a cursor with her implant and sells prints through her NeuraArt Studio. https://neuraartstudio.com/
- **Collective Act (Dreamachine)** (London, UK) — Production company led by Jennifer Crook that created Dreamachine with Assemble, Jon Hopkins and Sussex consciousness scientists. https://dreamachine.world/
- **Daito Manabe (Rhizomatiks / Studio Daito Manabe)** (Tokyo, JP) — Tokyo-born (1976) artist, programmer and DJ who founded Rhizomatiks in 2006; he has worked on brain decoding with Yukiyasu Kamitani since 2014 and on cerebral organoids with SoftBank and the University of Tokyo since 2022. Curator note: Bridges both decoded images (dissonant imaginary) and living tissue (Brain Processing Unit). https://www.daito.ws
- **David Rosenboom** (US) — Composer and performer who has made brainwave music since the early 1970s, from Portable Gold and Philosophers' Stones and On Being Invisible to the four-person hyperscanning piece Ringing Minds (2014); editor of Biofeedback and the Arts. Curator note: The most sustained body of EEG music; listen to the 2019 Black Truffle reissue Brainwave Music. https://davidrosenboom.com
- **Dikker + Oostrik (Suzanne Dikker & Matthias Oostrik)** (New York, US / Amsterdam, NL) — Cognitive neuroscientist Suzanne Dikker and interactive media artist Matthias Oostrik make installations and performances on brain-to-brain synchrony that double as crowd-sourced EEG experiments. Curator note: Start with Measuring the Magic of Mutual Gaze (with Marina Abramović, 2011), then Mutual Wave Machine; Dikker's classroom hyperscanning paper sits in the decoding field. https://www.suzannedikker.net/
- **Gene Kogan** — Artist and engineer who made machine learning accessible to artists (ml4a) and made early feature-synthesis videos and layer-viewing apps. https://genekogan.com/
- **Greg Dunn (Greg A. Dunn Design)** (Philadelphia, US / Sofia, BG) — Neuroscientist-turned-artist whose ink paintings, gold-leaf works and reflective microetchings (invented with physicist Brian Edwards) depict neurons and brain circuits with scientific accuracy. https://www.gregadunn.com
- **Guy Ben-Ary** (Perth, AU) — Perth-based artist and researcher at SymbioticA (University of Western Australia) who has made semi-living artworks from cultured neurons and organoids for over two decades, from MEART to Revivification. Curator note: The central figure of the 'living neurons as artists' line; his site documents every project with video. https://guybenary.com
- **Jake Elwes** — Artist whose early works reverse-engineer classifiers and travel through latent spaces; later known for the Zizi project. https://www.jakeelwes.com/
- **Joel Simon** — Artist and toolmaker working with evolutionary algorithms and generative models: created Ganbreeder (2018), which grew into Artbreeder, and Lluminate, an open-source recipe for novelty search with language models. Curator note: Bridges Picbreeder-style interactive evolution and GAN latent spaces; Latent Lineages (2025) visualises what the Artbreeder crowd found. https://www.joelsimon.net/
- **Laura Jade** (Sydney, AU) — Australian light artist whose Brainlight sculptures turn live EEG into light. https://laurajade.com.au/
- **Lia Chavez** (New York, US) — Artist working with light, meditation and EEG; made The Octave of Visible Light: A Meditation Nightclub (2015). https://www.liachavez.com/
- **Lisa Park** (US) — Artist who works with biofeedback sensors (EEG, heart rate) to turn her own and participants' inner states into sound, water and light. https://www.thelisapark.com
- **Mario Klingemann (Quasimondo)** — Artist working with neural networks since the DeepDream era; known for altering trained networks' weights (Neural Glitch) and for autonomous GAN installations. https://quasimondo.com/
- **Masaki Batoh** (JP) — Leader of the Japanese psychedelic band Ghost, who built the BPM (Brain Pulse Music) machine and used it on the 2012 album Brain Pulse Music. https://www.dragcity.com/artists/masaki-batoh
- **Maurice Benayoun** (Paris, FR / Hong Kong) — New-media artist and theorist; his Brain Factory series turns visitors' EEG into 3D-printed objects. https://benayoun.com/
- **Memo Akten** — Artist and researcher working with machine learning, perception and meaning; his works range from a DeepDream print of GCHQ (2015) to real-time 'Learning to See' and latent-space films. https://memo.tv/
- **Nathan Copeland** (US) — Long-term participant in the University of Pittsburgh intracortical BCI study (implanted 2014) who draws with his implants, sold BCI-drawn NFTs and showed work in the 2023 BCI Exhibit. https://blackrockneurotech.com/insights/nathan-copeland-bci-pioneer/
- **Nina Sobell** (New York, US) — Video and internet artist who began EEG-based BrainWave Drawings in 1973, one of the earliest interactive two-person brainwave artworks. http://www.ninasobell.com/
- **Obvious** (Paris, FR) — French art collective working with AI, known for the AI-generated work it sold at Christie's in 2018; its IMAGINE series (2024) reconstructs the artists' imagined paintings from fMRI with a Mind-to-Image model. https://www.obvious-art.com
- **Pierre Huyghe** (Paris / New York) — Artist who builds porous, contingent environments of living and non-living agents; since UUmwelt (2018) he has worked with the Kamitani Lab's deep image reconstruction of mental images from fMRI. Curator note: Start with UUmwelt (Serpentine 2018), then Of Ideal and Annlee – UUmwelt from Liminal (2024). https://www.estherschipper.com/artists/41-pierre-huyghe/
- **Refik Anadol Studio** — Media-art studio that turns large datasets and the latent spaces of generative models into immersive installations. https://refikanadol.com/
- **Richard Teitelbaum** (US) — Composer and synthesist (1939–2020), co-founder of Musica Elettronica Viva in Rome, who wired performers' brainwaves, heartbeat and breath into the Moog synthesizer from the late 1960s. Curator note: In Tune (1968) is the key brainwave work; its schematic is in Rosenboom's Biofeedback and the Arts. https://brahms.ircam.fr/en/composer/richard-teitelbaum
- **socius labs (Nick Oh, Alex Park)** — An experimental intelligence lab whose 'artefact(s)' series rebuilds historical neural networks as physical objects. https://socius.org/
- **Sofia Crespo** (Lisbon, PT) — Argentine artist who uses neural networks to imagine speculative forms of life; also works as part of the duo Entangled Others. https://sofiacrespo.com/
- **Thomas Deuel (DXARTS Art + Brain Lab)** (Seattle, US) — Neurologist, neuroscientist and sound artist at the University of Washington's DXARTS and the Swedish Neuroscience Institute who built the Encephalophone, an EEG instrument for people with motor disability. https://dxarts.washington.edu/people/thomas-deuel
- **Tom White (dribnet)** — Artist who makes abstract prints drawn by image classifiers so that machines recognise them as specific objects. https://drib.net/
- **Trevor Paglen** — Artist investigating surveillance and machine vision, including how training sets shape what networks 'see'. https://paglen.studio/
- **Varvara & Mar (Varvara Guljajeva & Mar Canet)** (Tallinn, EE / Barcelona, ES) — Artist duo working with machines, data and textiles, including the open-source Knitic knitting machine and EEG-driven NeuroKnitting. https://var-mar.info/

### Where it is published

- **arXiv (cs.LG, q-bio.NC)** (Preprint server) — Preprint server where AI-side work appears first; q-bio.NC (neurons and cognition) and cs.LG carry most NeuroAI, brain-decoding and representation papers. Curator note: Answers Amber's question 'where is this work usually published?'. Not peer-reviewed. Many arXiv papers carry a CC BY licence, which lets this site show their figures. https://arxiv.org/
- **BCI Society and the International BCI Meeting** (International) — Professional society for brain–computer interface research; runs the International BCI Meeting where academic and industry BCI groups meet. Curator note: Answers Amber's question 'where is this work usually published?'. The community meeting for BCI researchers, clinicians and companies. https://bcisociety.org/
- **bioRxiv** (Preprint server) — Preprint server for biology run by Cold Spring Harbor Laboratory; most neuroscience results, including BrainLM and Takagi & Nishimoto, appear here first. Curator note: Answers Amber's question 'where is this work usually published?'. Not peer-reviewed; check whether a journal version followed. https://www.biorxiv.org/
- **CCN (Cognitive Computational Neuroscience)** (Annual) — Conference built for exactly the brain–AI–cognition intersection, with short peer-reviewed papers, tutorials and the Generative Adversarial Collaborations format. Curator note: Answers Amber's question 'where is this work usually published?'. The best single meeting for NeuroAI people; papers are short, so the full version usually appears later in a journal or at NeurIPS. https://www.ccneuro.org/
- **Cosyne (Computational and Systems Neuroscience)** (Annual, March) — Main meeting for computational and systems neuroscience, with abstract-based posters and talks; neural-population models and spike foundation models are often first shown here. Curator note: Answers Amber's question 'where is this work usually published?'. Abstracts, not full papers: use it to see what is coming a year before publication. https://www.cosyne.org/
- **eLife** (Continuous publication) — Open-access life-science journal with public peer review; publishes datasets and methods such as THINGS-data, OpenNeuro and the fly hemibrain. Curator note: Answers Amber's question 'where is this work usually published?'. Figures are CC BY, so they can be reused with credit. https://elifesciences.org/
- **Gray Area Foundation for the Arts** (San Francisco, US) — San Francisco non-profit for art and technology that hosted the first DeepDream exhibition and auction with Research at Google in 2016. https://grayarea.org/
- **ICLR (International Conference on Learning Representations)** (Annual, spring) — Machine-learning conference focused on representation learning, with open reviews; a common home for representation-similarity, latent-space transfer and interpretability papers, and for the Re-Align workshop. Curator note: Answers Amber's question 'where is this work usually published?'. Reviews are public on OpenReview, which helps when judging a paper's reception. https://iclr.cc/
- **ICLR 2025 Workshop on Weight Space Learning** (Singapore, 27 April 2025) — The first workshop to frame neural network weights as a new data modality: weight-space symmetries, model zoos, inferring model properties from weights, generating weights, merging and pruning. Curator note: Organised with Weight Space Labs' founders. Its second edition is the NeurIPS 2026 Neural Artifacts workshop. https://weight-space-learning.github.io/
- **ICML (International Conference on Machine Learning)** (Annual, summer) — One of the three main machine-learning conferences; publishes position papers such as the Platonic Representation Hypothesis and fMRI-to-image work such as MindEye2. Curator note: Answers Amber's question 'where is this work usually published?'. Peer-reviewed; treat it like NeurIPS for AI-side contributions. https://icml.cc/
- **ICML 2026 Workshop on Weight-Space Symmetries: from Foundations to Practical Applications** (Seoul, 10 July 2026) — A workshop on the geometry of weight spaces shaped by architectural symmetries (neuron permutations, attention rotations, scaling, heads and experts) and their role in loss landscapes, model analysis, merging and learning from weights. Curator note: Listed by Weight Space Labs among the workshops it organised or steered. https://weightsymmetry.com/
- **Journal of Neural Engineering** (Bimonthly) — IOP journal for neural engineering: BCI methods, electrodes, stimulation and decoding algorithms. Curator note: Answers Amber's question 'where is this work usually published?'. Where BCI engineering details (rather than headline results) are published. https://iopscience.iop.org/journal/1741-2552
- **Nature** (London, UK (weekly)) — Multidisciplinary weekly journal where the headline results of this field appear: speech neuroprostheses, the FlyWire and MICrONS connectomes, the brain–spine interface. Curator note: Answers Amber's question 'where is this work usually published?'. Most papers are not open access, so figures cannot be reused on this site; look for the arXiv/bioRxiv version or the lab's own page. https://www.nature.com/nature/
- **Nature Human Behaviour** (Monthly) — Journal for human cognition and behaviour across disciplines; carries brain–language-model comparisons and studies of human versus machine representations. Curator note: Answers Amber's question 'where is this work usually published?'. Check here for work that compares human and model representations at the behavioural level. https://www.nature.com/nathumbehav/
- **Nature Machine Intelligence** (Monthly) — Nature-family journal for AI; publishes brain decoding with deep learning and NeuroAI perspectives. Curator note: Answers Amber's question 'where is this work usually published?'. Défossez et al. 2023 (non-invasive speech decoding) is a typical example. https://www.nature.com/natmachintell/
- **Nature Neuroscience** (Monthly) — Leading neuroscience journal; publishes the major non-invasive decoding and brain–model results. Curator note: Answers Amber's question 'where is this work usually published?'. Tang et al. 2023 (semantic decoder), Goldstein et al. 2022 (LLMs and the brain) and the NSD paper all appeared here. https://www.nature.com/neuro/
- **NeurIPS (Conference on Neural Information Processing Systems)** (Annual, December) — The largest machine-learning conference, historically founded at the meeting point of neuroscience and AI; brain-encoding, neural-data foundation model and interpretability papers appear in its main track and datasets track. Curator note: Answers Amber's question 'where is this work usually published?'. Peer-reviewed via OpenReview; for AI-side work it counts as a top publication. Many brain–AI workshops (UniReps and others) run alongside it. https://neurips.cc/
- **NeurIPS 2026 Workshop on Neural Network Artifacts as a New Data Modality** (Paris, 13 December 2026) — Second edition of the weight-space workshop, widened from weights to all 'neural artifacts' (gradients, intermediate representations, optimisation trajectories) and to datasets, benchmarks, model lineages and AI supply chains. Curator note: Held four days before this update. Weight Oracles was a spotlight here. https://artifactsasdata.org/
- **Neuron (Cell Press)** (Biweekly) — Cell Press neuroscience journal; publishes NeuroAI perspectives, circuit studies and work such as DishBrain. Curator note: Answers Amber's question 'where is this work usually published?'. Not open access by default and its site blocks scripts, so this record has no image. https://www.cell.com/neuron/home
- **PLOS Computational Biology** (Monthly, online) — Open-access journal for computational biology and neuroscience; home of Deep image reconstruction and early deep-net-versus-IT comparisons. Curator note: Answers Amber's question 'where is this work usually published?'. CC BY, so figures can be reused. https://journals.plos.org/ploscompbiol/
- **Re-Align workshop (Representational Alignment)** (Annual workshop at ICLR) — Workshop on representational alignment between brains, models and behaviour, with a shared challenge track; grew out of the 'Getting aligned on representational alignment' position paper. Curator note: Answers Amber's question 'where is this work usually published?'. Read the position paper (Sucholutsky et al., arXiv 2310.13018) for the shared vocabulary. https://representational-alignment.github.io/
- **Science Advances** (Weekly, online) — Open-access journal of the AAAS (Science family); publishes decoding work such as Horikawa's Mind captioning. Curator note: Answers Amber's question 'where is this work usually published?'. Open access, so readers can reach the full text; its site blocks scripts, so this record has no image. https://www.science.org/journal/sciadv
- **SfN Annual Meeting (Society for Neuroscience)** (Annual, autumn) — The largest neuroscience meeting, with tens of thousands of posters across all of neuroscience, including BCI, connectomics and organoid work. Curator note: Answers Amber's question 'where is this work usually published?'. Abstracts only; good for spotting groups, not for citing results. https://www.sfn.org/meetings
- **Transformer Circuits Thread · Chris Olah** (Online) — Anthropic's long-form online publication for interpretability research, continuing the Circuits thread Chris Olah started on Distill; most key mechanistic-interpretability results appear here first, outside journals. Curator note: Answers part of Amber's 'where is this published' question: in interpretability the main venue is not a journal. Start with 'Zoom In: An Introduction to Circuits' (Distill 2020), the manifesto for treating networks like brains to be dissected. https://transformer-circuits.pub/
- **UniReps workshop (Unifying Representations in Neural Models)** (Annual workshop) — Workshop and community on when and why different neural models, artificial and biological, learn similar representations, and how to reuse them (stitching, merging, alignment). Curator note: Answers Amber's question 'where is this work usually published?'. The natural venue for the 'convergence' and 'transfer' fields of this site. https://unireps.org/
